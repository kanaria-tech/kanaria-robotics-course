// Lecture A6 "Will it settle down?", one deck.   node A6/A6_deck.js   ->  decks/A6_Will_It_Settle_Down.pptx
// Order: opening, A6.1 to A6.6, exercise, wrap-up, Go deeper (A6.G1 to A6.G9).
// Numbers: A6/A6_numbers.py, A6_go_deeper_numbers.py, A6_more_numbers.py, A6_slide_data.py; exercise: A6_webots_experiments.py. Pictures: README.md in this folder.
const fs = require('fs'),
  path = require('path');
const NAME = 'Will it settle down?';
const H = require('../lib/head.js')('A6', NAME, 0, 'A6_title_picture.jpg');
const { D, pres, X, A, G, S, W, src, cap, lines, cites } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = rd('A6_slide_data.json'),
  J1 = rd('A6_chart_data.json'),
  J2 = rd('A6_go_deeper_data.json'),
  J3 = rd('A6_more_data.json');
const AMBER = 'B9770E',
  GRN = '1E7A44',
  RED = 'B5301A'; // text colours that are dark enough on white
const E = 'A6_eq_';
const L3 = ['Empty hand', '0.5 kg', '1 kg'],
  C3 = ['s', 't', 'a'];
// chart in the right column; one key sentence in a card below
const chart = (s, x, series, o) => lines(s, x, series, 5.7, 1.3, 7.03, o.h || 4.2, o);
const key = (s, t, y, h, o = {}) => {
  D.card(s, o.x ?? 5.7, y, o.w || 7.03, h);
  D.txt(s, t, { x: (o.x ?? 5.7) + 0.25, y, w: (o.w || 7.03) - 0.5, h, fontSize: o.fs || 18, valign: 'middle' });
};
const more = (s, t) => src(s, 'More in ' + t + '.', 0.6, 6.75, 7); // link to another lecture: a grey line, because buttons only work inside one file
const wide = (s, t, y = 5.85, h = 0.8, fs_ = 18) => key(s, t, y, h, { x: 0.6, w: 12.13, fs: fs_ });
const gain = (s, t, o = {}) => D.txt(s, `//${t}//`, { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G, ...o }); // first line of a Go deeper item
const bars = (s, labels, values, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, [{ name: o.name || 'value', labels, values }], {
    x, y, w, h, barDir: o.dir || 'col', chartColors: o.colors || ['0B8A8F'], barGapWidthPct: o.gap ?? 55, ...D.chartFonts,
    showValue: true, dataLabelFontSize: 15, dataLabelColor: X.INK, dataLabelFormatCode: o.fmt || 'General', dataLabelPosition: 'outEnd',
    catAxisLabelFontSize: 14, valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: o.hi, showLegend: false,
    showTitle: true, title: o.title, titleFontSize: 15, titleColor: X.INK, altText: o.alt || o.title, objectName: o.title,
    ...(o.xt ? { showCatAxisTitle: true, catAxisTitle: o.xt, catAxisTitleFontSize: 13, catAxisTitleColor: X.G } : {}),
  });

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
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A6', 'Feedback and stability', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
In A2, part 2, a small arm learned to lift itself and to hold a position. Its controller had good numbers from the start. Today we ask where good numbers come from, and how long they stay good.

HOW A6 IS DIVIDED
Six topics, A6.1 to A6.6. Each starts with a question. Then the exercise, and the pages for reading.

TWO LAYERS
The slides up to "Sources" are for everybody. The violet slides after "Go deeper" (A6.G1 to A6.G9) are for readers who want the matrices, poles, margins and proofs. A violet button at the bottom of a slide jumps there, another one brings you back.

WHAT THEY NEED: P, I and D from A2.5 (repeated on slide 5), torque, and the idea of a filter from A3.3. No calculus on the main slides.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  // FIGURE A6_opening_three_arms.gif | A6/A6_animations.py opening
  s = D.slide(
    'Text left',
    'One program, three hands, and one of them trembles',
    [
      'Hold your arm out. A friend puts something in your hand. Later somebody bumps against it. Your arm gives way, and comes back.',
      'These three arms do the same. All have **the same program**. Only the load is different: nothing, 0.5 kg, 1 kg.',
      'Now the program gets the angle **60 milliseconds** late.',
      'The two loaded arms still come back. The empty one, with the easiest job, starts to swing and does not stop.',
    ],
    `ONE PROGRAM, THREE HANDS (3 min)
Show it on yourself first: hold the arm out, let a student put a bottle of water in your hand, then let them push it down shortly.
Then start the animation. It is slower than real time. The green dashed line is the target.
Ask: "Why the empty one?" Collect guesses, write them on the board, and do not solve it. The answer comes in A6.3.
All curves are calculated with the arm of A2, part 2 (A6/A6_model.py). The Webots exercise shows the same: with data 60 ms old the empty hand fails, the other two work.
The word "push" stands in the picture only while the force acts: one tenth of a second.
A millisecond is a thousandth of a second.`,
  );
  await H.fig(s, G + 'A6_opening_three_arms.gif', 'Animation: three identical arms get the same push. The arms with 0.5 kg and 1 kg come back to the target, the empty one swings on and on', {
    key: 'Why does a machine start to swing, and how do you find a setting that **still works tomorrow**?',
  });

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (2 min)
Read the six questions aloud.
MINUTES: opening 12, then 22 + 29 + 47 + 21 + 25 + 42 for the topics, exercise and end 26, together 224 minutes. The minutes in the notes are for speaking. Plan about 240 with questions.
Suggested split: two sessions of two hours, the first up to the end of A6.3.
THE EXERCISE: if you can, let the students do experiments 1 to 3 before A6.3. Then their guesses are real guesses, because the lecture explains the results.
SHORT VERSION (2 hours): slides 2, 5, 6; from A6.1 the three kinds of rest and the bowl; from A6.2 speed and push, and the four numbers; A6.3 without the energy slide and the slow loop; from A6.4 the shaking arm and the curve; from A6.5 two pushes and the point of no return; from A6.6 one test, two margins and the thousand arms.
WHERE IT GOES ON: C7 asks for the best motion and plans ahead under limits.`,
  );
  H.roadmap(
    s,
    [
      ['A6.1', 'Why does it come back?', 'Bowls and hills, and how a motor builds a bowl', '22 min', X.INK],
      ['A6.2', 'Why does it swing past the target?', 'Speed, brakes, and the four numbers of a curve', '29 min', X.T],
      ['A6.3', 'When does correcting make things worse?', 'Old data and strong corrections: a map of what works', '47 min', X.A],
      ['A6.4', 'Which disturbances can it reject?', 'Slow, fast, and in its own rhythm', '21 min', X.S],
      ['A6.5', 'Can the motor save it?', 'Strong enough to hold, strong enough to recover', '25 min', AMBER],
      ['A6.6', 'How do you know that it still works tomorrow?', 'Margins, random tests, and a check that you repeat', '42 min', X.INK],
    ],
    12.13,
    0.8,
    0.89,
    1.35,
  );

  D.courseMap(
    'A6',
    `COURSE MAP (1 min)
A6 closes the part about the body. It needs A2 (the arm and its controller), A3 (sensors and their delay) and A4 (motors and their limits).
Its results are used wherever a loop is closed: driving along a path, walking and flying (B1), touching things (B2), steering over a network (E2).`,
  );

  s = D.slide(
    'Text top',
    'From A2: three helpers that correct the arm',
    ['The program measures the angle, compares it with the target and corrects, 500 times per second. Three parts add up to one torque.'],
    `WHAT WE BRING FROM A2.5 (3 min)
P, I and D as in lecture A2, part 2, with the same letters, the same colours and the same numbers.
P: 20 Nm for each radian of error. One radian is about 57 degrees, so this is 0.35 Nm for each degree.
D: 3 Nm for each radian per second.
I: 40 Nm for each radian that is missing for one second.
STRENGTH is new. It multiplies all three together. Turning up only one of the three changes the character of the arm; turning up all three makes the same character stronger. In the exercise it is a slider.
The program also knows the weight of the arm itself and carries it from the start (A2.6). It does NOT know what is in the hand. This is the whole difficulty of today.`,
  );
  [
    ['P', 'pulls back', 'The further away from the target, the stronger. Like a spring.', '20 Nm per radian', X.A],
    ['D', 'brakes', 'The faster the arm moves, the stronger. Like honey around the joint.', '3 Nm per radian per second', X.T],
    ['I', 'adds up', 'It grows as long as something is missing. It finds the weight of the load.', '40 Nm per radian and second', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 2.35, 3.91, 2.75);
    D.dot(s, x + 0.25, 2.58, 0.8, r[4], r[0], { fs: 28 });
    D.txt(s, r[1], { x: x + 1.25, y: 2.58, w: 2.5, h: 0.8, fontSize: 24, bold: true, color: r[4], valign: 'middle' });
    D.txt(s, r[2], { x: x + 0.25, y: 3.5, w: 3.45, h: 1.0, fontSize: 17 });
    D.txt(s, r[3], { x: x + 0.25, y: 4.55, w: 3.45, h: 0.4, fontSize: 15, color: X.G });
  });
  wide(s, 'New today is the **strength**. It multiplies all three. Strength 1 is the arm of A2, strength 2 corrects twice as hard.', 5.35, 0.95, 19);

  // FIGURE A6_exercise_world.jpg | A6/A6_webots_pictures.py
  s = D.slide(
    'Text left',
    'The three arms of today',
    [
      'Each arm weighs 1.2 kg and holds its hand 0.42 m from the joint. The motor gives at most **12 Nm** (newton metres, the turning force of A2).',
      'After half a second each hand gets its load. After four seconds each gets the same push: 10 N, as heavy as 1 kg, for a tenth of a second.',
      'The program sees the angle 0.02 seconds late, as from a normal sensor.',
      'An arm **works** if it is calm before the push and at the end. **Calm** means: for one second it stays within 2° of the target and moves by less than half a degree.',
    ],
    `THE THREE ARMS (2 min)
This is the world of the exercise A6_three_loads in Webots. The picture shows the moment just after the push. The green lines are the targets.
All loads sit 0.42 m from the joint. The heaviest needs 7.65 Nm in total when the arm is horizontal: 3.53 for the arm, 4.12 for the kilogram.
Why does "works" need two conditions? An arm that trembles by one degree is near its target all the time, but nobody would call it settled. We noticed this in our own first version of the exercise: a trembling arm was counted as good.
THE PUSH acts on the hand at a right angle to the arm, so its torque is always 10 N x 0.42 m = 4.2 Nm. When the arm is horizontal, it points straight down.
EXACTLY: calm is checked from 3 to 4 s and from 7 to 8 s. The angle stays within 2 degrees, and from its lowest to its highest point it moves by less than 0.5 degrees. Later slides also give a time: from when on, counted from the push, the arm STAYS WITHIN 2 DEGREES. This is not yet "calm": inside the 2 degrees it may still move. The empty hand stays within 2 degrees after 0.24 s, but in the next second it still moves by 3.5 degrees.
From now on "works" always means this.`,
  );
  await H.fig(s, A + 'A6_exercise_world.jpg', 'The simulated world of the exercise: three identical arms on posts, with an empty hand, 0.5 kg and 1 kg, a moment after the push', {
    key: 'Same arm, same program, same numbers. **The program does not know the loads.**',
  });

  // ═════════════════════════════ A6.1
  D.section('A6.1  Why does it come back?', 'A6.1');
  s = H.opener(
    'A6.1',
    'Why does it come back?',
    ['Some places pull you in.', 'Some places push you away.', 'A controller can turn one into the other.'],
    'About 22 minutes',
    `A6.1 WHY DOES IT COME BACK? (22 min with this slide)
Goal: they can say of a resting place whether a small push is forgotten or grows, and they see the P part as a spring that builds a bowl.`,
  );
  await D.fit(s, A + 'A6_topic1_opener.png', 7.15, 0.9, 5.5, 5.7, 'A ball rolls to the bottom of a bowl; another one stands on a hill');

  // FIGURE A6_topic1_three_rests.gif | A6/A6_animations.py rests
  s = D.slide(
    'Text left',
    'Three kinds of rest: bowl, hill and table',
    [
      'A ball can rest in three places. A small push shows the difference.',
      '**In a bowl** it comes back. The resting place is **stable**: small pushes are forgotten.',
      '**On a hill** it runs away, slowly at first and then faster. The resting place is **unstable**: small pushes grow.',
      '**On a table** it stays where it was pushed.',
      'An arm that hangs down sits in a bowl. An arm that points straight up stands on a hill.',
    ],
    `THREE KINDS OF REST (4 min)
Do it live with a marble and a soup plate: right side up, then upside down, then on the table.
Ask for examples from robots: a hanging gripper (bowl), a two-legged robot or a rocket (hill), a mobile robot on a flat floor (table: nobody brings it back to its place unless the program does).
"Stable" speaks about a small push. A bowl has a rim: a strong push throws the ball out. We come back to this in A6.5.
The hill does not need wind. The smallest push, or a small error of the starting place, is enough.
SPECIALISTS: with friction the bowl is asymptotically stable, the table is stable in the sense of Lyapunov but not asymptotically. A6.G5 has the energy argument.`,
  );
  await H.fig(s, G + 'A6_topic1_three_rests.gif', 'Animation: a ball in a bowl comes back after a push, a ball on a hill rolls away, a ball on a table stays where it is', {
    key: '**Stable** does not mean “stands still”. It means: **a small push is forgotten.**',
  });
  D.deeper(s, 'A6.G5', 'Energy that only falls');

  // FIGURE A6_topic1_motor_bowl.gif | A6/A6_animations.py bowl
  s = D.slide(
    'Text left',
    'A motor can build a bowl on top of a hill',
    [
      'We want the empty arm to stand straight up. Without the motor it falls. In this example the program **does not know** the weight of the arm.',
      'P pulls like a spring. It must be **stronger than the weight**, which pushes away from the top.',
      'With P = 2 the weight wins. The arm falls until the spring is stretched enough. It ends 100° beside the top.',
      'With P = 5 the spring wins. The top is now the bottom of a bowl, and the arm comes back.',
    ],
    `A MOTOR BUILDS A BOWL (5 min)
Left and right the same arm starts 5 degrees beside the top. The landscape next to each arm is the energy of weight and spring together. The ball in it shows where the arm is.
How strongly does the weight push away? Near the top each degree of tilt adds 1.2 x 9.81 x 0.30 x sin(1 degree) = 0.062 Nm. For small angles this is 3.53 Nm per radian. The spring P must give more for each degree of tilt.
This is the first job of feedback: it makes a stable place where nature has none. A quadrotor in the air (B1.4), a walking robot (B1.3) and a rocket live on this trick, and they fall when the loop stops.
Calculated with P and D = 0.4 alone and a little friction. The program does not carry the weight of the arm here, because we want to see what P has to do. In the exercise it carries this weight from the start; then P only has to be stronger than the load. Both arms are in the script.`,
  );
  await H.fig(s, G + 'A6_topic1_motor_bowl.gif', 'Animation: an arm starts near the top. With P = 2 the weight wins and it falls to 100 degrees beside the top; with P = 5 it returns to the top. Next to each arm its energy landscape with a hill or a bowl at the top', {
    key: 'The loop **makes** the bowl. If the loop stops, the bowl is gone.',
  });

  s = D.slide(
    'Text left',
    'How strong must P be?',
    [
      'The three curves start 5° beside the top.',
      'P = 2 and P = 3 are weaker than the weight. The arm finds a resting place, but in the wrong place: 100° and 56° beside the top.',
      'P = 5 is stronger. The arm comes back.',
      'P must be more than the weight torque of the arm, 3.53 Nm: we take at least **3.6**.',
      'With 1 kg in the hand it must be at least **7.7**. The same P can be enough today and too weak tomorrow.',
    ],
    `HOW STRONG MUST P BE? (4 min)
The formula says: the spring must be stiffer than the weight is "negatively stiff". m = 1.2 kg is the mass, g = 9.81 m/s² gravity, c = 0.30 m the distance from the joint to the centre of mass.
A radian is an angle of about 57 degrees. "Per radian" says how much torque one radian of error would give.
Why the wrong place is still calm: at 100 degrees the spring is stretched so far that it carries the weight. It is a bowl, but not the one we wanted.
Only P (with a brake and friction) in this calculation, and the program does not know the weight. With I the wrong resting place would creep, see the next slide.
Ask: "And with 0.5 kg?" 3.53 + 0.5 x 9.81 x 0.42 = 5.59 Nm per radian. A value that is NEEDED is rounded up: 5.6.
SPECIALISTS: exactly at the limit the linear calculation says nothing. The real curve of the weight (a sine) bends a little below the straight line of the spring, so there is still a bowl, but a very flat one (its energy grows with the fourth power of the angle). With friction the arm comes back, very slowly. Do not build a machine on such a bowl: ask for more.`,
  );
  chart(s, J1.upright_2.map((_, i) => Math.round(i * 5) / 100), [['P = 2', J1.upright_2, 'a'], ['P = 3', J1.upright_3, 'p'], ['P = 5', J1.upright_5, 'k']], {
    h: 4.0, title: 'Angle beside the top in degrees', lo: -20, hi: 120, unit: 20, xu: 1, xf: '0', x1: 6, xt: 'Time (s)', alt: 'Three curves of the arm that starts 5 degrees beside the top: with P = 2 it goes to 100 degrees, with P = 3 to 56 degrees, with P = 5 back to 0',
  });
  H.formula(s, E + 'stiff', '', 5.7, 5.45, 7.03, 0.95, { fs: 20 });

  s = D.slide(
    'Text left',
    'A load moves the bottom of the bowl',
    [
      'Back to the arm that holds its hand out. At half a second it gets 1 kg.',
      '**Without I** it sinks and stays 12° too low. There, and only there, the stretched spring carries the load.',
      '**With I** it sinks, too. Then the sum grows until it carries the load. The spring can relax, and the arm returns to the target.',
      'I moves the bottom of the bowl back to the target. It needs about one second for it.',
    ],
    `A LOAD MOVES THE BOTTOM (4 min)
1 kg at 0.42 m is 4.12 Nm at the horizontal. P gives 20 Nm per radian, so 4.12 / 20 = 0.206 rad = 11.8 degrees. The exact answer is 11.6, because the lever gets a little shorter when the arm sinks.
In the simulation the arm first sinks to 12.7 degrees without I and to 11.1 with I.
With I it is within 2 degrees after about one second.
This is the "constant error" of A2.5, now seen as a bowl that has moved.
What I can spoil comes at the end of A6.2.`,
  );
  chart(s, J.sum_t, [['P and D only', J.sum[0], 'a'], ['P, I and D', J.sum[1], 's']], {
    h: 4.2, title: 'Angle of the arm that gets 1 kg, in degrees', lo: -14, hi: 2, unit: 2, xu: 1, xf: '0', x1: 4, xt: 'Time (s)', alt: 'After the load of 1 kg the arm without I stays about 12 degrees too low; with I it returns to 0 within about a second',
  });
  key(s, 'Stable is not the same as **right**. Ask both: does it come to rest, and **where**?', 5.65, 0.95);
  more(s, 'A2.G15 (how far a constant load moves the arm)');

  // FIGURE A6_topic1_sticks.gif | A6/A6_animations.py sticks
  s = D.slide(
    'Text left',
    'How fast does it run away?',
    [
      'Both sticks start one degree beside the top. Nobody holds them.',
      'After a short start the tilt **doubles** again and again: 2°, 4°, 8° … Each doubling takes the same time.',
      'For the pencil one doubling takes 0.08 s, for the broom 0.21 s. A short stick falls faster.',
      'Experts who balance a stick react after about **0.23 s**. The broom leaves them that time. The pencil does not.',
    ],
    `HOW FAST DOES IT RUN AWAY? (4 min)
Let volunteers try: first a broom, then a ruler, then a pencil on a fingertip. The pencil always wins.
CALCULATION: a thin uniform stick of length l runs away with the rate r = sqrt(1.5 g / l) per second, and doubles every 0.69 / r seconds. Pencil 18 cm: 0.077 s; ruler 30 cm: 0.099 s; broom 1.4 m as a uniform stick: 0.214 s. The doubling holds for small tilts, and after the start: a stick that begins at rest needs almost twice as long for its first doubling (pencil 0.15 s, broom 0.41 s). A real broom has a heavy head; held with the head up it falls even slower.
THE 0.23 s: measured with experts who sat on a chair and balanced sticks on the fingertip (Milton et al., 2016). The shortest stick they could hold for four minutes was 32 cm long.
The doubling time is the clock of every unstable machine: whatever you do must be done within a small number of doublings.
Our arm straight up without a motor doubles every 0.14 s, with and without a load.`,
  );
  await H.fig(s, G + 'A6_topic1_sticks.gif', 'Animation, four times slower: a pencil and a broom fall from one degree beside the top. The pencil lies on the table when the broom has tilted by only a few degrees', {
    key: 'The **doubling time** tells you how quick the sensor, the program and the motor must be.',
    src: 'Tilt: own calculation for uniform sticks. Delay of experts: ' + D.cite('milton2016'),
  });
  D.deeper(s, 'A6.G7', 'The shortest stick');

  // ═════════════════════════════ A6.2
  D.section('A6.2  Why does it swing past the target?', 'A6.2');
  s = H.opener(
    'A6.2',
    'Why does it swing past the target?',
    ['A push moves the arm.', 'At the target the push is zero.', 'The speed is not.'],
    'About 29 minutes',
    `A6.2 WHY DOES IT SWING PAST THE TARGET? (29 min with this slide)
Goal: they see the swing as an exchange between stretched spring and speed, and they can read four numbers from a curve.`,
  );
  await D.fit(s, A + 'A6_topic2_opener.png', 7.15, 0.9, 5.5, 5.7, 'A swing that becomes smaller and dies out');

  // FIGURE A6_topic2_speed_and_push.gif | A6/A6_animations.py speed
  s = D.slide(
    'Text left',
    'At the target the push is zero, but the arm is fast',
    [
      'The arm starts 22° above the target. P pulls it down, and it gets faster and faster.',
      'At the target the pull is gone. But the arm is **fast** there, almost at its highest speed.',
      'So it moves on, to the other side. Now P pulls the other way and first has to stop it.',
      'Nothing here is a mistake of the program. **P looks at the place and not at the speed.**',
    ],
    `SPEED AND PUSH (4 min)
Slower than real time. Orange arrow: the push of P. Teal arrow: the speed. Look at the moment when the arm crosses the dashed line: no orange arrow, the longest teal one.
Calculated with 1 kg, P = 20, almost no brake (D = 0.25), no I, and a motor without a limit, so that the swing is easy to see.
The program carries arm and load here, so only the spring is left.
Compare with a child on a swing: at the lowest point nothing pulls it along, and there it is fastest.
Largest speed: 2.8 radians per second, 160 degrees per second.`,
  );
  await H.fig(s, G + 'A6_topic2_speed_and_push.gif', 'Animation: the arm swings around the target. Arrows show push and speed, two bars show the energy in the spring and in the motion', {
    key: 'It passes the target **because** it is on its way there.',
  });

  s = D.slide(
    'Text left',
    'Energy goes to and fro until something takes it out',
    [
      'The two bars show where the **energy** is. At the far ends it is all in the stretched spring. At the target it is almost all in the motion.',
      'P only moves the energy from one bar to the other.',
      'To calm down, somebody has to take it out. Friction takes a little. **D takes a lot:** it always pushes against the motion.',
      'So each swing is smaller than the one before.',
    ],
    `ENERGY TO AND FRO (3 min)
The same animation again, now look at the right half. The spring is not a real one: it is what P does with the motor. In a sum of torques it behaves like a spring.
At the start 1.47 joules are in the spring: half of 20 Nm per radian, times 0.384 radians squared.
In this run with almost no brake the energy leaves slowly: after 1.6 s about a sixth is left.
Keep the picture in mind. In A6.3 we will see that P can also put energy INTO the swing, when its data are old. This is the whole story of trembling machines.`,
  );
  await H.fig(s, G + 'A6_topic2_speed_and_push.gif', 'The same animation: the bars for the energy in the spring and in the motion go up and down against each other and become smaller', {
    key: '**P moves energy to and fro. D takes it out.** A machine that calms down is one that loses energy in every swing.',
  });
  D.deeper(s, 'A6.G5', 'Energy that only falls');

  s = D.slide(
    'Text left',
    'Too little brake, about right, too much',
    [
      'The same arm with three different values of D. It starts 20° too high.',
      '**D = 0.5:** it passes the target by 14° and swings for three seconds.',
      '**D = 3:** it passes by less than 2° and is there after 0.6 s.',
      '**D = 15:** it does not pass at all, but it crawls. It needs 2.2 s.',
      'Taking out swing by a brake is called **damping**.',
    ],
    `THREE DAMPINGS (4 min)
All with 1 kg, P = 20, no I, and the weight known. "There" means here: from now on within 1 degree. The times are 2.83, 0.63 and 2.22 s.
Past the target: 13.7, 1.6 and 0 degrees.
Ask before you explain: "Which one would you take for a tray with full glasses? Which one for a robot that catches a ball?"
The damping ratio of the books (zeta) is 0.12, 0.63 and 3.06. With D = 4.84 it would be 1: just no swing any more (A2.G15).
Too much D has a second disadvantage that this chart does not show: D reacts to the noise of the sensor (A6.4).`,
  );
  chart(s, J.damp_t, [['D = 0.5', J.damp[0], 'a'], ['D = 3', J.damp[1], 'k'], ['D = 15', J.damp[2], 't']], {
    h: 4.2, title: 'Angle above the target in degrees', lo: -15, hi: 20, unit: 5, xu: 0.5, xf: '0.0', x1: 2.5, xt: 'Time (s)', alt: 'Three curves from 20 degrees: with D = 0.5 it swings for a long time, with D = 3 it passes by less than 2 degrees and then stays at the target, with D = 15 it crawls to the target',
  });
  key(s, 'The fastest way to rest is **not** the one with the strongest brake.', 5.65, 0.95, { fs: 19 });
  more(s, 'A2.G15 (damping, and how to calculate D)');

  // FIGURE A6_topic2_read_curve.png | A6/A6_pictures.py read
  s = D.slide(
    'Text left',
    'Four numbers tell you what a curve is worth',
    [
      'This is the arm with 1 kg from our exercise.',
      '**1. How far does it sink?** Under the load, and after the push.',
      '**2. How far does it swing past?** This is called **overshoot**.',
      '**3. How long until it stays near the target?** The **settling time**: from the push until it stays within 2°.',
      '**4. How hard did the motor work?** Here it used 11.6 of 12 Nm. There is almost nothing left.',
    ],
    `FOUR NUMBERS (4 min)
Read them from the picture together. These four numbers stand in the table of the exercise, and in many data sheets.
Settling time needs a band. We take 2 degrees. Another band gives another time, so always say which one.
0.75 s is the time after the push at which the arm comes into the band for the last time. It may still move inside the band. So the settling time is not the time until it is "calm" in the sense of slide 6.
The fourth number does not stand in the curve. Many reports forget it. Two controllers can have the same curve while one of them works at the limit of its motor.
The curve is our own calculation with data 20 ms old; Webots gives the same within 0.01 s and 0.1 degrees.`,
  );
  await H.fig(s, A + 'A6_topic2_read_curve.png', 'Curve of the arm with 1 kg: it sinks 11.1 degrees under the load and 5.2 degrees after the push, swings 2.7 degrees past the target, stays within 2 degrees after 0.75 seconds; the largest torque is 11.6 of 12 newton metres', {
    key: 'If you say only “it works”, you hide these four numbers.',
  });

  s = D.slide(
    'Title only',
    'Which of the four matters? Ask the job',
    null,
    `WHICH NUMBER MATTERS? (3 min)
Cover the right column and ask for each job.
The point: "good control" is no property of a controller alone. The job decides, and it must be written down before you turn a knob.
In A1 we wrote requirements that can be tested. This is the same for a loop: "after a push of 10 N it is within 2 degrees after at most 1 second, with 0 to 1 kg, and the motor stays below 12 Nm".
The jobs are examples of our own.`,
  );
  D.table(
    s,
    [
      ['Job of the arm', 'What must not happen', 'So look first at'],
      ['Carry a full cup', 'It swings, and the coffee is on the floor', '[[t|Overshoot]]'],
      ['Catch a ball', 'It arrives too late', '[[a|Settling time]]'],
      ['Place a chip on a board', 'It stops beside the place', '**Where** it comes to rest'],
      ['Hold a tool while people push it', 'It gives way too far', '**How far** it sinks'],
      ['Work all day on a battery', 'The motor gets hot, the battery empty', { t: '**Torque**', color: AMBER }],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.2, 4.7, 3.23], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  wide(s, 'Write the requirement with numbers **before** you turn a knob: which push, which load, how far, how long, how much torque.', 5.75, 0.9, 19);
  D.deeper(s, 'A6.G6', 'Gains from a price list');

  s = D.slide(
    'Text left',
    'One setting, three loads, three different arms',
    [
      'All three get the same push at time 0. The program is the same.',
      'The **empty** arm is light. It gives way most, 6.5°, but it is back within 2° first: after 0.24 s.',
      'The arm with **1 kg** is heavy. It gives way less, 5.2°, but it swings further past the target and needs 0.75 s.',
      'A heavy arm swings slowly and long. A light arm swings quickly. For the program these are three different machines.',
    ],
    `ONE SETTING, THREE LOADS (4 min)
Own calculation, data 20 ms old; Webots gives 6.4, 5.7 and 5.2 degrees.
Past the target: 1.6, 2.1 and 2.7 degrees. Within 2 degrees after 0.24, 0.62 and 0.75 s.
Why: the inertia (how hard it is to turn, A2.4) is 0.128 kg m² with an empty hand, 0.216 with 0.5 kg and 0.304 with 1 kg.
Without a brake and without delay one swing would take 0.50, 0.65 and 0.78 s: the heavier, the slower.
With the same D the heavy arm is less damped: 0.97, 0.75 and 0.63 of the value at which the swing would disappear.
Remember "light = quick". It is the key to the riddle of slide 2.`,
  );
  chart(s, J.push_t, [['Empty hand', J.push[0], 's'], ['0.5 kg', J.push[1], 't'], ['1 kg', J.push[2], 'a']], {
    h: 4.2, title: 'Angle after the push in degrees', lo: -8, hi: 4, unit: 2, xu: 0.2, xf: '0.0', x0: 0, x1: 1.6, xt: 'Time after the push (s)', alt: 'After the same push the empty arm gives way by 6.5 degrees and is back first; the arm with 1 kg gives way by 5.2 degrees, swings 2.7 degrees past the target and needs longest',
  });
  key(s, 'A good setting for one load is **not** automatically a good one for the next load.', 5.65, 0.95);

  // FIGURE A6_topic2_state.gif | A6/A6_animations.py state
  s = D.slide(
    'Text left',
    'Two numbers say where the arm is going',
    [
      'A photo shows the angle. It does not show whether the arm is just passing or standing still.',
      'Angle **and** speed together are the **state** of the arm. Whoever knows both, and the torque, can calculate what comes next.',
      'Draw the state as one point: angle to the side, speed upwards. Then a motion is a curve.',
      'An arm that calms down makes a **spiral into the target**.',
    ],
    `THE STATE (3 min)
Slower than real time. Follow one dot: it starts at the target, the push throws it down (negative speed), it moves to the left (too low), then up and back.
Right of the middle: the arm is above the target. That is the overshoot.
All three curves end in the green ring: angle 0, speed 0.
The state of a machine is the smallest set of numbers from which the future follows, if you also know what the motor will do. For the arm: angle and speed (and the sum of the controller, which is a number inside the program). For a robot with seven joints: seven angles and seven speeds.
We need this picture in A6.5, where we colour the plane: from which points does the arm still come back?`,
  );
  await H.fig(s, G + 'A6_topic2_state.gif', 'Animation: three arms after the push, and each arm as a point in a plane of angle and speed. All three points run on a loop back to the target', {
    key: '**State** = the numbers that you need today to calculate tomorrow.',
  });
  D.deeper(s, 'A6.G1', 'From an arm to matrices');

  s = D.slide(
    'Text left',
    'The sum helps, until it adds too eagerly',
    [
      'I finds the weight of the load. Why not make it five times as large, so that it finds it faster?',
      'The sum keeps growing as long as the arm is too low. When the arm reaches the target, the sum is too large. It has to shrink again, and it only shrinks **above** the target.',
      'So I pushes too long. With I = 200 the arm with 1 kg swings, and the swing grows.',
      'The heavy arm suffers first, because it is slow.',
    ],
    `THE SUM ADDS TOO EAGERLY (3 min)
1 kg, data 20 ms old. I = 40 is our setting. With I = 200 the swing after the push grows until the motor is at its limit.
In our calculation I = 100 still calms down but trembles a little with 1 kg, 150 swings for seconds, 200 grows. The empty hand still works with 200.
The rule behind it (A2.G15): I must stay below (D + friction) times P, divided by the inertia. Without delay that is 484 for the empty hand and 204 with 1 kg. Delay makes it smaller.
So D buys room for I. This is one reason why the three belong together.`,
  );
  chart(s, J.ki_t, [['I = 40', J.ki[0], 's'], ['I = 200', J.ki[1], 'a']], {
    h: 4.2, title: 'Angle of the arm with 1 kg after the push, in degrees', lo: -25, hi: 25, unit: 5, xu: 1, xf: '0', x0: 0, x1: 4, xt: 'Time after the push (s)', alt: 'With I = 40 the arm with 1 kg stays near the target after less than a second; with I = 200 it swings, and the swing grows',
  });
  key(s, 'P overshoots because of the **speed**. I overshoots because of its **memory**.', 5.65, 0.95);
  more(s, 'A2.G15 (the limit of I) and A2.G16 (the sum in a program)');

  // ═════════════════════════════ A6.3
  D.section('A6.3  When does correcting make things worse?', 'A6.3');
  s = H.opener(
    'A6.3',
    'When does correcting make things worse?',
    ['The program always looks into the past.', 'If the past is too old, it pushes in the wrong direction.'],
    'About 47 minutes',
    `A6.3 WHEN DOES CORRECTING MAKE THINGS WORSE? (47 min with this slide)
The heart of the lecture. Goal: they can explain with the word "late" why a loop swings, and they can read the map of strength and age of the data.`,
  );
  await D.fit(s, A + 'A6_topic3_opener.png', 7.15, 0.9, 5.5, 5.7, 'An arm, and three grey pictures of where it was before');

  // FIGURE A6_topic3_shower.gif | A6/A6_animations.py shower
  s = D.slide(
    'Text left',
    'You know this from the shower',
    [
      'You turn the tap. The water needs 3 seconds through the pipe.',
      '**The patient person** turns a little and waits. The water gets warmer and stays at 38°.',
      '**The hasty person** feels cold water and turns, and turns again. The hot water is already on its way. It arrives, and it is far too hot. So they turn back, too far.',
      'Both want the same. Both have the same tap. Only one of them swings.',
    ],
    `THE SHOWER (4 min)
Let the animation run once without a word. Then ask: "What does the hasty person do wrong?" Usual answer: "too much". Better: "too much for water that old".
Follow the colours in the pipe: they show the water that is on its way. The person cannot see it.
MODEL: the tap turns with a speed that is proportional to the difference between 38 degrees and the water that is felt. Patient: 0.12 per second. Hasty: 0.6 per second, five times as much. Water between 10 and 60 degrees. In the last 15 seconds the patient one feels 38 degrees all the time, the hasty one everything between 10 and 60.
In the bathroom: please try this only in the simulation. Water of 60 degrees burns the skin.`,
  );
  await H.fig(s, G + 'A6_topic3_shower.gif', 'Animation: two people under a shower with a long pipe. The patient one gets water of 38 degrees, the hasty one swings between hot and cold', {
    key: 'The hasty person corrects **a shower of three seconds ago.**',
  });

  s = D.slide(
    'Text left',
    'Two ways to a calm shower',
    [
      'The swing has two ingredients: **old data** and **strong corrections**. Take one of them away.',
      '**Fresher data:** a shorter pipe. Then even the hasty person gets warm water.',
      '**Weaker corrections:** turn less. The longer the pipe, the more patient you must be.',
      'Strength times delay decides. A reaction twice as strong is only possible with half the delay.',
    ],
    `TWO WAYS (3 min)
The same animation. The rule "strength times delay" is exact for this simple case, where the tap turns and nothing swings by itself: the loop calms down as long as the product stays below 1.57 (pi divided by 2). A1.G7 derives it. Patient: 0.12 x 3 = 0.36. Hasty: 0.6 x 3 = 1.8.
For the arm the rule holds only roughly, because the arm has inertia and a brake. The map on slide 31 shows the true border.
Ask for more examples: steering a ship, heating a house, the price of a product and the farmers who react to it one year later.`,
  );
  await H.fig(s, G + 'A6_topic3_shower.gif', 'The same animation of the two showers', {
    key: '**Delay sets a speed limit.** Who gets old data must correct gently.',
  });
  more(s, 'A1.G7 (the limit for this simple loop, with its derivation)');

  s = D.slide(
    'Title only',
    'Where do the milliseconds go?',
    null,
    `WHERE DO THE MILLISECONDS GO? (3 min)
The five values are an example of our own. They add up to 20 ms, the delay of our exercise. In a real robot each of them must be measured.
1 the sensor needs time to measure. 2 a filter makes a noisy signal smooth, and it is always late (A3.3). 3 the message waits for its turn on the cable (A3.4). 4 the program looks only at fixed times; on average a value has waited for half a step. 5 the current in the motor and the torque need a moment to grow (A4.1).
Then come cameras and radio links: they easily need more time than all the others together (A3, C4, E2).
Task for a group: "Your robot trembles since yesterday. Which of the five has changed?"
How to measure the whole chain: give the motor a small step and look at when the sensor first notices it. The step is started from outside the reach of the arm, and nobody is inside this reach: an arm that has just got a new delay can swing.`,
  );
  {
    const list = [['Sensor measures', 2, X.S], ['Filter makes it smooth', 8, X.S], ['Cable', 3, X.G], ['Program waits for its turn', 3, X.T], ['Motor builds its torque', 4, X.A]];
    let x = 0.6;
    const k = 12.13 / 20;
    list.forEach(([n, ms, c], i) => {
      const w = ms * k;
      H.box(s, `${ms} ms`, '', x, 1.75, w - 0.06, 1.0, c, { fs: 20 });
      const tw = [1.5, 3.4, 1.7, 1.8, 2.3][i],
        tx = Math.max(0.6, x + w / 2 - 0.03 - tw / 2);
      D.txt(s, n, { x: tx, y: 3.2, w: tw, h: 0.7, fontSize: 17, bold: true, color: c === X.G ? X.INK : c, align: 'center' });
      D.line(s, x + w / 2 - 0.03, 2.8, x + w / 2 - 0.03, 3.18, { color: X.G, w: 1.25 });
      x += w;
    });
    D.txt(s, 'Example: 20 ms between a motion and the answer to it', { x: 0.6, y: 1.28, w: 12, h: 0.4, fontSize: 18, color: X.G });
  }
  H.rows(
    s,
    [
      ['A filter', 'takes noise away and adds delay. Nothing is free.', X.S],
      ['A camera or a radio link', 'can take longer than the whole chain above.', X.INK],
      ['The program', 'that you made faster may be the smallest part.', X.T],
    ],
    0.6, 4.2, 12.13, 0.62, 0.12, 3.6, { f1: 18, f2: 18 },
  );
  D.txt(s, 'The values are our own example. Measure them on your robot.', { x: 0.6, y: 6.5, w: 12, h: 0.35, fontSize: 15, color: X.G });

  // FIGURE A6_topic3_late_look.gif | A6/A6_animations.py late
  s = D.slide(
    'Text left',
    'A late push feeds the swing',
    [
      'The orange arm is where it is **now**. The grey one is what the program sees: the arm of 60 ms ago.',
      'P pulls the **grey** arm back to the target. This is the right push for the grey arm, and often the wrong one for the real arm.',
      'Look at the moment when the arm has just passed the target. The grey one has not. P still pushes on, in the direction of the motion.',
      'So in each swing P adds a little energy.',
    ],
    `A LATE PUSH (5 min)
Ten times slower than real time. Stop the animation just after the arm has crossed the line: grey is still on the other side, and the orange arrow points along the motion.
The orange area on the right is the power of P: torque times speed. Above the line it feeds the swing, below it slows it down. With fresh data the areas above and below are equal, and P only moves the energy to and fro (slide 15). With data 60 ms old almost everything is above the line.
In this half second P asks for torques that put 3.56 joules into the swing and take out 0.02. The motor cannot give all of it: it cuts the sum of P, I and D at 12 Nm, in this swing about a quarter of the time. This is why the swing does not grow for ever.
The same happens when you push a child on a swing a little too late: then you push when it is already moving away from you, and it goes higher.
Empty hand, strength 1, own calculation.`,
  );
  await H.fig(s, G + 'A6_topic3_late_look.gif', 'Animation, ten times slower: the real arm and the grey arm that the program sees 60 milliseconds later. On the right the power of P over time, almost always feeding the swing', {
    key: 'P with fresh data moves energy to and fro. **P with old data adds energy.**',
  });
  D.deeper(s, 'A6.G7', 'Delay, calculated');

  s = D.slide(
    'Text left',
    'The balance tips at 54 milliseconds',
    [
      'Per swing, [[a|P puts energy in]], more and more as the data get older.',
      'The [[t|brake D takes energy out]]. But D gets old data, too. It brakes at the wrong moment and gets weaker and weaker.',
      'As long as more goes out than in, the arm calms down.',
      'For the empty hand the two lines cross just before **54 ms**. With data 54 ms old every swing is larger than the one before, until the motor is at its limit.',
    ],
    `THE BALANCE (3 min)
Calculated for a steady swing of the empty hand in its own rhythm, 3.8 swings per second, per square of its size. "In" is P and a little of I, "out" is D and the friction of the joint.
At 0 ms: in 8, out 232. At 20 ms: 36 and 202. At 40 ms: 56 and 129. At 60 ms: 63 and 29.
Beyond 65 ms the violet line is below zero: then the brake pushes the swing on, too.
Why does the limit not depend on the size of the swing? Both grow with its square. So a small tremor and a large one start at the same age of the data. The size is only limited by the motor: the balance on this slide holds for small swings, before the motor reaches 12 Nm.
EXACTLY: the lines cross at 53.6 ms. The program works in steps of 2 ms. At 50 and 52 ms the swing still dies out, but too slowly for our test of 8 seconds. At 54 ms it does not die out any more: it grows until the motor is at its limit, and then goes on for ever.
These are results of our own calculation. In Webots the empty hand passes the test at 50 ms and fails at 60 ms (we did not try the steps between).
Good question from students: "Then why not only D?" Without P nothing brings the arm to the target.`,
  );
  chart(s, J.en_ms, [['in: P and I', J.en_in, 'a'], ['out: D and friction', J.en_out, 't']], {
    h: 4.2, title: 'Energy per swing of the empty hand (J per rad²)', lo: -100, hi: 250, unit: 50, xu: 20, xf: '0', x1: 80, xt: 'Age of the data (ms)', alt: 'The energy that P puts in grows with the age of the data, the energy that D and friction take out falls; the lines cross just before 54 milliseconds',
  });
  key(s, 'Delay does two things: it turns **P into a motor of the swing** and takes the **brake** away.', 5.65, 0.95);
  D.deeper(s, 'A6.G7', 'Delay, calculated');

  // FIGURE A6_topic3_ages.gif | A6/A6_animations.py ages
  s = D.slide(
    'Text left',
    'The same arm with data 20, 40 and 60 ms old',
    [
      'Three times the empty hand, three times the same program. Only the age of the measured angle is different.',
      '**20 ms:** it stays within 2° after 0.24 s.',
      '**40 ms:** it trembles a few times. It stays within 2° after 0.5 s.',
      '**60 ms:** it does not calm down any more. It swings by more than 10° to each side.',
      'Between “it trembles a little” and “it does not stop” there are only 20 milliseconds.',
    ],
    `20, 40, 60 MILLISECONDS (3 min)
Experiment 2 of the exercise. If the students have done it, let them tell what they saw.
Webots: 40 ms works for all three arms, 60 ms fails for the empty hand; it goes 12.1 degrees down and 10.0 up.
The important warning is the middle picture. "It trembles a few times" is what a machine shows shortly before it gets out of control. If a robot that was calm last month now trembles after a push, something in the loop has become slower or stronger. In A6.6 we make a test out of it.`,
  );
  await H.fig(s, G + 'A6_topic3_ages.gif', 'Animation: the empty arm after a push with data 20, 40 and 60 milliseconds old. The first two calm down, the third swings on and on', {
    key: '**Trembling after a push is a warning.** The border is near.',
  });

  // FIGURE A6_topic3_map_one.png | A6/A6_pictures.py maps
  s = D.slide(
    'Text left',
    'Strong or late: a map for the empty hand',
    [
      'Each point of this map is one arm: to the right the corrections are stronger, upwards the data are older.',
      'In the **green** part the arm is calm again after the push.',
      'The border falls to the right. At strength 1 the data may be 48 ms old. At strength 2 only 28 ms. At strength 4 only 14 ms.',
      'So a stronger controller needs **fresher** data. Whoever turns up the strength on a slow robot walks to the right, out of the green.',
    ],
    `A MAP FOR ONE ARM (4 min)
Let the students first sketch the border on paper: where do they expect it?
Own calculation: 161 strengths times 51 ages, 8,211 arms, each with the test of slide 6. The horizontal scale doubles with each step.
We ran 64 of the points in Webots, too, each with all three loads. In 60 of them both programs agree about all three arms. In the other four one arm next to the border fails in our calculation and passes in Webots: the empty hand at strength 0.25 with 60 ms and at strength 1 with 50 ms, the hand with 0.5 kg at strength 1 with 70 ms, the hand with 1 kg at strength 1.4 with 70 ms. So a border on this map is a calculated one, and it is not sharper than one step of 10 ms.
RED MEANS: it fails our test of 8 seconds. Close to the border some of these arms would still calm down, only too slowly.
At the very left the border bends down: there the corrections are so weak that the arm does not come back in time.
The map answers "Why not simply make everything stronger?": stronger is better only if the data are fresh.`,
  );
  await H.fig(s, A + 'A6_topic3_map_one.png', 'Map of the strength of the corrections and the age of the data for the empty hand: green where the arm is calm again. The border falls from strength 0.4 to the right, to 14 milliseconds at strength 4', {
    key: 'Twice as strong allows only about **half the delay**. The shower again.',
    src: 'Own simulation, 8,211 arms. Works = calm in the last second before the push and at the end.',
  });

  s = D.slide(
    'Title only',
    'Why the empty hand fails first',
    null,
    `WHY THE EMPTY HAND? (3 min)
Now we can solve the riddle of slide 2. Let a student try before you show the last line.
SWING: the rhythm at which each arm swings when its loop is at the limit without delay (crossover): 3.79, 2.30 and 1.70 times per second. One swing takes 0.26, 0.43 and 0.59 s.
60 ms is a share of 23%, 14% and 10% of a swing. One quarter of a swing late means: the push of P comes exactly with the speed. This is the worst moment.
OLDEST DATA at strength 1, in our own calculation: 48, 68 and 76 ms pass our test, one step of 2 ms more fails. In Webots we tried only steps of 10 ms: the empty hand passes at 50 and fails at 60 ms, the other two pass at 70 and fail at 80 ms.
The result surprises many people: the arm with the lightest job is the most delicate one. It has the smallest inertia, so the same torque throws it faster.`,
  );
  D.table(
    s,
    [
      ['', 'Empty hand', '0.5 kg', '1 kg'],
      ['How often it swings at its limit', '3.8 times per second', '2.3 times', '1.7 times'],
      ['One swing takes', '0.26 s', '0.43 s', '0.59 s'],
      ['60 ms are a part of', '[[a|23% of a swing]]', '14%', '10%'],
      ['It works with data up to (calculated)', '[[a|48 ms old]]', '68 ms old', '76 ms old'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.73, 3.2, 2.6, 2.6], fs: 20, rowH: [0.6, 0.72, 0.72, 0.72, 0.72] },
  );
  wide(s, 'The same torque moves a light arm faster. **A fast arm needs fresh data.** For the heavy arm the same data are still young.', 5.1, 1.0, 20);
  src(s, 'Own calculation, strength 1. The rhythm is the one at which the loop without delay is nearest to swinging (crossover, A6.G3).', 0.6, 6.3);

  // FIGURE A6_topic3_map_three.png | A6/A6_pictures.py maps
  s = D.slide(
    'Text left',
    'One map for all three loads',
    [
      'Now the same map with all three loads.',
      '**Too far right or too high:** the empty hand fails first. It is quick, and the data are too old for it.',
      '**Too far left:** the hand with 1 kg fails first. The corrections are so weak that it sinks deep and swings slowly.',
      'In between lies a **green wedge**. There one setting works for all three.',
      'Above 64 ms the wedge has ended. No common strength works for all three.',
    ],
    `ONE MAP FOR ALL THREE (4 min)
The most important picture of the lecture. Read it in this order: point "strength 1, 20 ms" (our setting), then walk to the right, then up, then to the left.
0.5 kg is not named because it never fails alone: in this map, wherever 0.5 kg fails, one of the other two fails as well.
Limits at 20 ms: from 0.56 to 2.8 times the strength. At 50 ms only from 0.64 to 0.98.
Two different failures need two different answers. If the empty hand trembles: weaker or fresher. If the heavy hand sags and swings slowly: stronger. The same answer for both makes one of them worse.
In the exercise the students draw this map themselves, point by point (experiment 7).`,
  );
  await H.fig(s, A + 'A6_topic3_map_three.png', 'The same map for three loads: a green wedge where all three work, left of it the arm with 1 kg fails, right of it and above the empty hand fails, at the top both fail', {
    key: 'Test the **two ends**, the empty hand and the heaviest load. In this map the middle never fails first.',
    src: 'Own simulation, 3 × 8,211 arms, loads 0, 0.5 and 1 kg.',
  });

  // FIGURE A6_topic3_slow_loop.png | A6/A6_pictures.py slow
  s = D.slide(
    'Text left',
    'A slow program is late, too',
    [
      'A program looks at the arm, decides, and then holds its torque until it looks again.',
      'This one looks only every 50 ms. Between two looks it knows only the last angle. This gives a staircase.',
      'On average the staircase is **half a step** late: 25 ms. That is as bad as an old measurement.',
      'In A2 the arm began to swing when the program ran only every 60 ms. This limit can be calculated: 59.6 ms.',
    ],
    `A SLOW PROGRAM (3 min)
In A2, part 2, there was a chart: how often must the program run? We promised the explanation for today.
The violet dots are the moments when the program looks. The staircase is what it knows in between. The grey line is the staircase, made smooth: the same curve, 25 ms later.
There is a second half step: D calculates the speed from two looks, so its speed is from the middle between them. That is why a loop time of 60 ms acts like a steady delay of about 55 ms.
RULE OF THUMB: count half a loop time as delay, a whole one if the speed is calculated from two measurements.
A6.G2 calculates the limit of A2 from eigenvalues.`,
  );
  await H.fig(s, A + 'A6_topic3_slow_loop.png', 'A smooth curve, the staircase that a program holds when it looks every 50 milliseconds, and the average of the staircase, 25 milliseconds late', {
    key: 'Halving the loop time buys delay. It is often the **cheapest** way.',
  });
  D.deeper(s, 'A6.G2', 'The limit, calculated');

  s = D.slide(
    'Title only',
    'Four ways out, and what each one costs',
    null,
    `FOUR WAYS OUT (4 min)
Ask for each: "What would this be in the shower?" Shorter pipe; turn less; a thermostat directly at the tap; remember what you already turned and wait for it.
FRESHER DATA: measure the chain of slide 25 and shorten the longest part.
WEAKER: always possible, but the arm gives way more. At strength 0.4 our heavy hand fails.
A FAST LOOP CLOSE TO THE MOTOR: this is why robots have loops inside loops (A2.6). The inner loop sees the angle of the motor within a millisecond, only the slow and rare decisions travel far.
PREDICT: the program knows what it has sent during the last 60 ms and calculates where the arm must be now. This needs a good model of the arm. If the model is wrong, for example the load, the prediction is wrong, too. People who balance a stick seem to do something like this (Milton et al., 2016).`,
  );
  D.table(
    s,
    [
      ['Way out', 'What you do', 'What it costs'],
      ['[[s|Fresher data]]', 'Shorten the longest part of the chain: a faster sensor, less filter, a shorter way', 'Money, or more noise'],
      ['[[a|Weaker corrections]]', 'Turn the strength down', 'It gives way more and sinks deeper'],
      ['[[t|A fast loop near the motor]]', 'The quick corrections are made on the spot, only the plan comes from far away', 'A second program and a second sensor'],
      ['**Predict**', 'Calculate from the old picture where the arm is now', 'You need a good model, also of the load'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 5.13, 3.6], fs: 18.5, rowH: [0.55, 0.95, 0.75, 0.95, 0.95] },
  );
  wide(s, 'Weaker corrections are the quick help. Fresher data remove the reason.', 5.85, 0.8, 20);
  src(s, `Prediction in people: ${D.cite('milton2016')}.`);

  s = D.slide(
    'Title only',
    'A true story: the landing of the Enterprise, 1977',
    null,
    `THE ENTERPRISE (4 min)
26 October 1977, Edwards Air Force Base, California. The Enterprise was the test vehicle of the Space Shuttle. A carrier aircraft brought it up, and two pilots glided it down, this time for the first time to a concrete runway.
ELEVONS are the flaps at the rear edge of the wing. They move the nose and roll the vehicle. The computer allowed them at most 26 degrees per second. The large, quick inputs asked for more. So the flaps ran behind the commands: a delay that grows with the size of the correction. The same flaps move the nose and roll the vehicle, and the computer gave the nose priority. So the commands against the roll got no answer for a while, and a swing to the side began. In addition the computers needed their time.
The report of NASA (Smith, 1981) names delay and the speed limit of the flaps as important factors. The pilots did not notice at first that they were part of the swing.
When the pilot let go for a moment, the motion calmed down. Six seconds after the first contact it touched down for the second time and rolled to a stop.
Later tests on another aircraft found that a lag of 200 ms already made it much harder to fly. The answer was a filter in the computer that weakens large, quick inputs. More training of the pilots helped, too.
Such a swing with a person in the loop is called a pilot-induced oscillation. No blame: the person did what P does, with data that were too old.`,
  );
  H.rows(
    s,
    [
      ['The pilot corrects', 'Seconds before the landing he moves the nose with large, quick inputs.', X.INK],
      ['The flaps are late', 'They already move as fast as the computer allows. The nose comes first, so commands against a roll to the side have to wait.', X.A],
      ['It swings', 'The vehicle touches the runway, jumps up again and rolls from side to side. Each correction comes too late.', RED],
      ['He lets go', 'For a moment there are no corrections. **The swing dies out by itself**, and the landing succeeds.', GRN],
    ],
    0.6, 1.4, 12.13, 0.86, 0.12, 3.1, { f1: 19, f2: 18.5 },
  );
  wide(s, 'What helped later: a filter that makes large, quick inputs **weaker**. This is the second line of the table before.', 5.45, 0.95, 19);
  src(s, `26 October 1977, Edwards, California. ${cites('smith1981', 'merlin2006', 'nasa_enterprise')}.`);

  s = D.slide(
    'Text left',
    'Let go a little, and it calms down',
    [
      'The empty hand with data 60 ms old. After the push it swings by 11° to each side.',
      'Two seconds after the push we turn the strength down to **0.4**, while it swings.',
      'After 0.7 s it stays within 1°. Nothing else was changed: the data are as old as before.',
      'So the energy for the swing came from the corrections themselves. An outside cause was only needed for the first moment.',
    ],
    `LET GO A LITTLE (3 min)
Own simulation. Before: 22.6 degrees from the lowest to the highest point. After the change it stays within 1 degree from 0.69 s on.
Strength 0.4 at 60 ms lies in the green part of the map for the empty hand. With 1 kg in the hand 0.4 would be too weak: look at the map.
In the shower: take your hand off the tap.
ON A REAL ROBOT: do not play with a swinging arm, and never reach for it. Stop it with the stop button from outside its reach. Before somebody touches the arm to look for the cause: arm down on a support, power disconnected, checked. An emergency stop is not enough. What protects people is in A4 and E3. The numbers here belong to our simulated arm.`,
  );
  chart(s, J.let_t, [['Empty hand, data 60 ms old', J.let, 's']], {
    h: 4.2, leg: false, title: 'Angle in degrees. From 2 s on: strength 0.4', lo: -15, hi: 15, unit: 5, xu: 1, xf: '0', x0: 0, x1: 3.5, xt: 'Time after the push (s)', alt: 'The empty hand swings between minus 12 and plus 10 degrees; when the strength is reduced to 0.4 at two seconds, it stays within 1 degree after 0.7 seconds',
  });
  key(s, 'When a machine swings, the first question is not “who pushes it?” but “**who corrects it?**”', 5.65, 0.95);

  // ═════════════════════════════ A6.4
  D.section('A6.4  Which disturbances can it reject?', 'A6.4');
  s = H.opener(
    'A6.4',
    'Which disturbances can it reject?',
    ['Slow ones, yes.', 'Fast ones, no.', 'And in between there is a rhythm where it makes them worse.'],
    'About 21 minutes',
    `A6.4 WHICH DISTURBANCES CAN IT REJECT? (21 min with this slide)
Goal: they sort a disturbance by its rhythm before they choose an answer, and they know that no controller is good at every rhythm.
REJECT means: keep it away from the arm, so that the hand hardly moves.`,
  );
  await D.fit(s, A + 'A6_topic4_opener.png', 7.15, 0.9, 5.5, 5.7, 'A slow, a middle and a fast wave run towards an arm');

  // FIGURE A6_topic4_four_kinds.png | A6/A6_pictures.py kinds
  s = D.slide(
    'Text left',
    'Four kinds of trouble',
    [
      'Everything that moves the arm away from its target without being asked is a **disturbance**.',
      '**It stays:** a load. The sum finds it (A6.1).',
      '**It is short:** a bump. The arm gives way and comes back (A6.2).',
      '**It shakes** again and again: an engine, a rough floor. This one is new.',
      '**It is not there:** the sensor reports a motion that never happened.',
    ],
    `FOUR KINDS (3 min)
Collect examples from the class and sort them into the four boxes: wind on a drone, a person leaning on a table, a mobile robot driving over tiles, a washing machine in the next room, a loose cable.
For each kind another part of the controller does the work: I for what stays, P and D for the bump, nothing or everything for the shaking, a filter for what is not there.`,
  );
  await H.fig(s, A + 'A6_topic4_four_kinds.png', 'Four small curves: a step that stays, a short bump, a regular shaking, and scattered points of a noisy sensor', {
    key: 'First ask **what kind** it is. Then choose the answer.',
  });

  // FIGURE A6_topic4_shaking.png | A6/A6_pictures.py shaking
  s = D.slide(
    'Text left',
    'Shake it slowly, faster, very fast',
    [
      'We shake the arm with 0.5 kg, always with the same torque. Only the rhythm changes. Grey: without control. Orange: with our controller.',
      '**0.3 times per second:** the controller has time. It takes away 97% of the motion.',
      '**4 times per second:** it answers too late. The arm moves **more** than without control.',
      '**20 times per second:** both hardly move. The mass of the arm alone keeps it still.',
    ],
    `SHAKE IT (4 min)
The torque that shakes is 0.5 Nm in each case, up and down like a wave. Look at the numbers under the curves: the three pictures have different scales.
0.3 per second: 36.2 degrees without control, 1.2 with control. 4 per second: 0.21 and 0.29. 20 per second: 0.008 and 0.009.
"Without control" means: only the weight of arm and load is carried, nothing brings the arm back.
The middle case is the shower again: at 4 times per second the answer comes at the wrong moment of the swing.
The number of shakes per second is called FREQUENCY, its unit is the hertz (Hz). 4 Hz = 4 times per second.`,
  );
  await H.fig(s, A + 'A6_topic4_shaking.png', 'Three pairs of curves: shaken 0.3 times per second the arm with control hardly moves, at 4 times per second it moves more than without control, at 20 times per second both are equal', {
    key: 'How often per second something repeats is its **frequency**, in hertz (Hz).',
  });

  // FIGURE A6_topic4_three_zones.png | A6/A6_pictures.py zones
  s = D.slide(
    'Text left',
    'All rhythms in one curve',
    [
      'For each rhythm we divide: angle with control by angle without control.',
      '**Below 1** the controller helps. Our arm is good up to 1.6 Hz.',
      '**Above 1** it makes things worse, most of all at 4.7 Hz: 1.4 times as much motion.',
      '**Near 1** at high frequencies the controller makes no difference. It is too slow to do anything, good or bad.',
      'This curve tells you which disturbances your robot can bear.',
    ],
    `ONE CURVE (4 min)
Each point of the curve is one experiment like on the slide before. The horizontal scale grows by factors: 0.1, 0.3, 1, 3, 10, 30.
Find our three experiments on the curve: 0.3 Hz: 0.03. 4 Hz: 1.39. 20 Hz: 1.03.
In the books this curve is called the sensitivity (A6.G3).
CAREFUL: the curve is a RATIO. It says where the controller does most harm, not where the arm moves most. At 4 Hz the arm moves by 0.29 degrees, at 4.7 Hz by 0.21, but without control it would move even less there.
QUESTION: "The arm stands on a vehicle whose engine shakes it 5 times per second. What do you do?" This controller does harm there. Rubber feet under the arm, another speed of the engine, or another place are the simple answers. Another strength must be calculated: twice as strong is a little worse at this rhythm (1.5 times), three times as strong is better (1.1 times) but has a high hill at 9 Hz and little room for old data.
With an empty hand the curve is different: good up to 2.9 Hz, worst at 7 Hz with 1.7. With 1 kg: up to 1.1 Hz, worst at 2 Hz with 1.4.
Linear model of the arm with 0.5 kg, data 20 ms old; the simulation gives the same values.`,
  );
  await H.fig(s, A + 'A6_topic4_three_zones.png', 'Curve over the number of shakes per second: below 1.6 per second the control holds the arm, between 1.6 and about 15 it makes the motion larger, at most 1.4 times, above that there is no difference', {
    key: 'Every loop has **its own rhythm**, in which correcting does most harm. Do not shake it there.',
  });
  D.deeper(s, 'A6.G3', 'Frequency response');

  // FIGURE A6_topic4_waterbed.png | A6/A6_pictures.py zones
  s = D.slide(
    'Text left',
    'Press it down here, and it comes up there',
    [
      'Can we have a curve that is low everywhere? Three times the strength looks good at first: now the arm holds against shaking up to 4.5 Hz.',
      'But at 9 Hz it answers with **3.1 times** the motion. Before it was 1.4 at the worst place.',
      'It is like a waterbed: you press on one side, and the other side rises.',
      'So choose where the hill may stand: at a rhythm that does not occur in your robot.',
    ],
    `THE WATERBED (3 min)
0.5 kg, data 20 ms old. Orange: strength 1. Violet: strength 3.
This is no weakness of our controller. For loops of this kind there is a law: the gain at the low frequencies is paid back at others (Bode's integral, A6.G3). Gunter Stein called it a conservation law of control in a famous lecture, printed in 2003.
What is really negotiable: fresher data and a faster motor allow the hill to be flat and wide, instead of high and narrow.
With the empty hand and strength 3 there is no curve any more: that loop is unstable at 20 ms.
Three times the strength does help at the old worst rhythm: at 4.7 Hz the ratio falls from 1.4 to 1.1. It has moved the hill to 9 Hz.`,
  );
  await H.fig(s, A + 'A6_topic4_waterbed.png', 'Two curves: with strength 3 the arm is better below 4.5 shakes per second, but at 9 per second the motion is 3.1 times as large as without control', {
    key: 'A controller **moves** the trouble to another rhythm. It does not make it disappear.',
    src: `The idea of the waterbed: ${cites('stein2003', 'astrom2021')}. Curves: own calculation.`,
  });
  D.deeper(s, 'A6.G3', 'The law of the waterbed');

  s = D.slide(
    'Text left',
    'False alarms: the sensor trembles, not the arm',
    [
      'Every sensor is a little noisy. Ours reports an angle that is wrong by about 0.05°, each time a bit differently.',
      'You would not see it. But D compares two angles 2 ms apart. For D this looks like a quick motion, and it brakes.',
      'The motor jumps by about **1.9 Nm** all the time, with strength 3 by 5 Nm.',
      'A filter calms it to 0.4 Nm, but it adds a little delay.',
    ],
    `FALSE ALARMS (3 min)
Noise: random, normally distributed, standard deviation 0.05 degrees, new in each step of 2 ms. The bars show the standard deviation of the torque: 1.88, 4.99 and 0.42 Nm. Weight of arm and 0.5 kg: about 5.6 Nm, so with strength 3 the jumps are almost as large as the weight.
With strength 1 the hand itself moves by about a hundredth of a degree. With strength 3 it already trembles by 0.13 degrees (standard deviation over 60 s), because this loop is close to its border. A torque that jumps all the time can also heat the motor, wear the gear and make a sound (A4); our simulation does not contain this.
The filter here smooths the speed over about 5 ms. In A3.3 you saw what a filter does, and A3.G13 how much delay it brings.
So there are two reasons not to choose the strength as high as possible: delay and noise.`,
  );
  bars(s, ['Strength 1', 'Strength 3', 'Strength 1 with filter'], J.noise, 5.7, 1.3, 7.03, 4.2, { title: 'How much the torque jumps, in Nm (standard deviation)', alt: 'Bars: with strength 1 the torque jumps by 1.88 newton metres, with strength 3 by 4.99, with strength 1 and a filter by 0.42', hi: 6, fmt: '0.0' });
  key(s, 'Strong corrections also correct **what is not there.**', 5.65, 0.95, { fs: 19 });
  more(s, 'A3.3 (filters) and A3.G13 (how late a filter is)');

  s = D.slide(
    'Text left',
    'Best of all: say it in advance',
    [
      'Feedback waits until something has gone wrong. Often we know before.',
      'If the camera or the shop order says “1 kg”, the program can add the torque that the load needs, at the moment when it arrives.',
      'Then the hand does not sink at all. Even a **rough guess** of 0.8 kg helps: 2° and not 11°.',
      'The rest, the part that we did not know, is the job of feedback. This is **feedforward** from A2.6.',
    ],
    `SAY IT IN ADVANCE (3 min)
Own simulation: 1 kg arrives after half a second. The program adds the torque for 0, 0.8 or 1 kg from this moment on.
11.1, 2.2 and 0.0 degrees.
A torque that is fixed in advance and does not look at the angle cannot start a swing: it changes where the arm rests, not how it swings (as long as the motor is not at its limit). OUR PROGRAM is a little different: it multiplies the torque of the load by the cosine of the MEASURED angle. This part does react to the motion, with old data. At the horizontal it hardly matters, because the cosine is flat there. At 45 degrees it changes by 2.9 Nm per radian for 1 kg, against P = 20: so there it must be part of the calculation.
But it does not correct anything. If the guess is wrong or the push comes from a person, only feedback helps.
Compare: 0.8 of 1 kg guessed takes away about 80% of the dip.`,
  );
  bars(s, ['It knows nothing', 'It guesses 0.8 kg', 'It knows 1 kg'], J.known.map((v) => Math.abs(v)), 5.7, 1.3, 7.03, 4.2, { title: 'How far the hand sinks when 1 kg arrives (degrees)', alt: 'Bars: without knowledge the hand sinks 11.1 degrees, with a guess of 0.8 kg 2.2 degrees, with the right weight 0 degrees', hi: 13, colors: ['5B51B8'], fmt: '0.0' });
  key(s, 'What you **know** goes in advance. What you **do not know** is left for feedback.', 5.65, 0.95);
  more(s, 'A2.6 (feedforward)');

  // ═════════════════════════════ A6.5
  D.section('A6.5  Can the motor save it?', 'A6.5');
  s = H.opener(
    'A6.5',
    'Can the motor save it?',
    ['A controller can only ask.', 'The motor must be able to give.'],
    'About 25 minutes',
    `A6.5 CAN THE MOTOR SAVE IT? (25 min with this slide)
Goal: they keep apart "strong enough to hold" and "strong enough to come back", and they can find the point of no return.
Up to now the motor was strong enough most of the time. Now it is not.`,
  );
  await D.fit(s, A + 'A6_topic5_opener.png', 7.15, 0.9, 5.5, 5.7, 'A stick on a hand tilts further and further, the hand has to run');

  s = D.slide(
    'Title only',
    'What holding costs, and what is left for correcting',
    null,
    `WHAT IS LEFT (3 min)
The motor of the arm gives at most 12 Nm (A4.1: more would overheat it or bend something). Whatever the program asks for, more does not come.
Holding with the arm horizontal: 3.53, 5.59 and 7.65 Nm, that is 29, 47 and 64% of 12 Nm.
What is left for correcting upwards: 8.5, 6.4 and 4.3 Nm (rounded: the two parts of each bar add up to 12).
The push of 10 N at 0.42 m is a torque of 4.2 Nm. With 1 kg the reserve is just as large.
Downwards there is always enough: there the weight helps.
Largest load that can be held at the horizontal: (12 - 3.53) / 4.12 = 2.05 kg (rounded down). In the exercise 2 kg works, but it takes 2.4 s; 2.5 kg would need 13.8 Nm and fails.`,
  );
  [
    ['Empty hand', 3.5, X.S],
    ['0.5 kg', 5.6, X.T],
    ['1 kg', 7.7, X.A],
  ].forEach(([n, hold, col], i) => {
    const y = 1.55 + i * 1.12,
      k = 9.6 / 12;
    D.txt(s, n, { x: 0.6, y, w: 1.9, h: 0.85, fontSize: 21, bold: true, color: col, valign: 'middle' });
    H.box(s, `holds: ${hold} Nm`, '', 2.6, y, hold * k - 0.04, 0.85, col, { fs: 18 });
    s.addText([{ text: `left: ${(12 - hold).toFixed(1)} Nm`, options: { bold: true, fontSize: 18 } }], { shape: S.roundRect, rectRadius: 0.08, x: 2.6 + hold * k, y, w: (12 - hold) * k, h: 0.85, fill: { color: 'EDF1F4' }, line: { color: 'AAB6C0', width: 1, dashType: 'dash' }, color: X.INK, align: 'center', valign: 'middle', margin: 4, objectName: 'reserve' });
  });
  D.txt(s, 'Motor: at most 12 Nm', { x: 8.05, y: 4.85, w: 4.0, h: 0.4, fontSize: 16, color: X.G, align: 'right' });
  D.line(s, 12.2, 1.45, 12.2, 5.1, { color: AMBER, w: 3 });
  wide(s, 'The heavier the load, the smaller the reserve. Everything that a correction needs after a push must come out of the grey part.', 5.4, 0.95, 20);
  src(s, 'Arm horizontal. Own calculation: 1.2 kg at 0.30 m and the load at 0.42 m from the joint.', 0.6, 6.5);

  // FIGURE A6_topic5_two_pushes.gif | A6/A6_animations.py pushes
  s = D.slide(
    'Text left',
    'Strong enough to hold, not strong enough to recover',
    [
      'Now the arm holds 1 kg at 45°, and we take a weaker motor of **7 Nm**. Holding needs 5.4 Nm. That works.',
      '**Push of 10 N,** at a right angle to the arm: it gives way by 15°. The motor works at its limit for a moment, and the arm comes back.',
      '**Push of 15 N:** it gives way further. The motor gives everything it has, and the arm falls anyway.',
      'The program is the same in both cases. It is **the motor** that has nothing left.',
    ],
    `TWO PUSHES (4 min)
Half of real speed. Watch the bar of the motor on the right side of each picture.
Experiment 5 of the exercise. Webots: the push of 10 N lets it sink to 15.1 degrees below the target, and it stays within 2 degrees after 1.59 s. After 15 N it falls to 95 degrees below the target, swings far below the horizontal, and fails the test.
Why at 45 degrees: there the lever is shorter, so 7 Nm are enough to hold: 7.65 times cos 45 degrees = 5.41 Nm.
When the arm sinks, the lever gets longer and the weight stronger. The motor does not. There is an angle at which the weight wins. The dashed orange line shows it; the next slide calculates it.
Ask: "Would a better controller help?" THIS controller loses the arm after 15 N. Another one can do more. It can use the motor earlier. And in the simulation it can even save the falling arm: we let the motor push DOWN with 7 Nm for 0.04 s, half a second after the push. Then the arm swings down to 70 degrees below the horizontal, comes up on this swing, and at 8 s it stands at 45 degrees again. A real arm seldom has the room for such a swing, and nobody may stand there. So we plan for the case without it.`,
  );
  await H.fig(s, G + 'A6_topic5_two_pushes.gif', 'Animation: an arm with 1 kg at 45 degrees and a motor of 7 newton metres. After a push of 10 newtons it comes back, after 15 newtons it falls while the motor is at its limit', {
    key: '**Holding** and **recovering** are two different requirements.',
  });

  // FIGURE A6_topic5_point_of_no_return.png | A6/A6_pictures.py edge
  s = D.slide(
    'Text left',
    'The point of no return',
    [
      'The black curve is the weight. It pulls hardest when the arm is horizontal, with 7.7 Nm.',
      'The amber line is the best that the motor can do: 7 Nm.',
      'At 45° the motor is stronger. At **24°** both are equal. Below that, down to −24°, the weight is stronger.',
      'An arm that rests a little above 24° can still be lifted. One that rests a little below first goes down, whatever the program does.',
    ],
    `THE POINT OF NO RETURN (4 min)
The angle: cos(q) = 7 / 7.65, q = 23.8 degrees; we round up to 24, the safe side.
This holds for an arm that stands still at this angle: can the motor lift it at once? An arm that is still moving down needs more room to stop, one that moves up needs less.
Could a clever program still save an arm that is below 24 degrees? Not directly. It could let the arm swing down and use the momentum, as a child does on a swing: in our calculation an arm that starts at 23 degrees comes back in this way after 2.5 seconds, after a swing down to -59 degrees. A real arm seldom has the room for it. The next slide shows it with angle and speed.
In the red band the weight is stronger than the motor; on the far side, below -23.8 degrees, the motor can hold it again, but there it hangs too low.
You know such points: a chair that tips backwards, a person who leans too far over the edge of a pool.
A two-legged robot has the same question with its foot (B1.3): how far may it lean before no torque in the ankle can bring it back? And a robot that pushes against a door or a box can bring itself to this point, by its own push (B4.3).`,
  );
  await H.fig(s, A + 'A6_topic5_point_of_no_return.png', 'Torque of the weight over the angle of the arm with 1 kg, and the limit of the motor at 7 newton metres. They cross at 24 degrees; between minus 24 and 24 degrees the weight is stronger', {
    key: 'A bowl has a **rim**. An arm that rests behind the rim **cannot be lifted at once**, whatever the program does.',
  });
  D.deeper(s, 'A6.G5', 'A bowl with a rim');

  // FIGURE A6_topic5_start_map.png | A6/A6_pictures.py starts
  s = D.slide(
    'Text left',
    'From where does it still come back?',
    [
      'Each point is one start: an angle and a speed, the **state** from A6.2.',
      'In the green part the arm is back at 45° after 5 seconds. In the red part it is not: it hangs down, or it turned over the top.',
      'The dashed curve is the push of 10 N. It stays in the green and closes at the target.',
      'The push of 15 N crosses the border. The arm ends far below.',
      'With this map you see how much room is left **before** you push.',
    ],
    `FROM WHERE DOES IT COME BACK? (4 min)
17,061 starts of our own simulation, each 5 seconds long, arm with 1 kg and a motor of 7 Nm. The sum already holds the load at the start, as it does before a push. Counted as back: within 3 degrees of the target in the last half second. Green: it comes back, and it does so directly; light green: it first swings through the bottom to the other side. Red: not back after 5 seconds.
RED IS NOT "FOR EVER": two of the 3,171 red starts come back a little later without turning over the top (40.5 degrees with 342 degrees per second, 58.5 degrees with 417). Others come back after more than half a turn; a real arm has cables and stops, so we count them as lost.
The horizontal line in the middle: the arm starts at rest. From rest it comes back from 24 degrees upwards: the point of no return. (Between about 64 and 77 degrees there is a gap: the arm comes down from there with so much speed that it falls through the target. An arm that hangs far down reaches the target with momentum.)
Large green area on the left: an arm that comes up from below with speed also reaches the target. Speed in the right direction is worth as much as torque.
The set of all starts that come back, however long it takes, is called the REGION OF ATTRACTION. Our map is a picture of it for one arm, one controller, one start of the sum, old angles that were all equal, and 5 seconds. The two dashed curves come from the full test, where the sum and the old angles have a history; so they show the idea, not an exact crossing of the border.
"Stable" at the target says only that a small green patch exists around it. How LARGE it is, is the question that matters for a robot.`,
  );
  await H.fig(s, A + 'A6_topic5_start_map.png', 'Map of angle and speed at the start for the arm with 1 kg and a motor of 7 newton metres. Green: it is back at 45 degrees after 5 seconds. Two curves: the push of 10 newtons stays in the green part, the push of 15 newtons leaves it', {
    key: '**Stable** is a yes or a no. The better question is: **how far may it be pushed?**',
    src: 'Own simulation, 17,061 starts of 5 seconds each. The sum already holds the load.',
  });
  D.deeper(s, 'A6.G4', 'Can it reach every state?');

  s = D.slide(
    'Title only',
    'One newton metre more makes a different machine',
    null,
    `ONE NEWTON METRE MORE (3 min)
1 kg, target 45 degrees, data 20 ms old. Pushes in steps of 0.5 N up to 40 N, each for 0.1 s, own simulation.
6.5 Nm: this motor could hold the kilogram (5.41 Nm). But when the load arrives, the arm sinks a little, passes 31.8 degrees and falls. No push is needed.
7 and 7.5 Nm: the point of no return lies at 23.8 and 11.4 degrees; the table rounds up, to the safe side.
The runs last 10 s. In our usual test of 8 s, pushes of 19 to 23 N count as lost with 8 Nm as well: the arm comes back, but it is not calm in time.
8 Nm is more than the largest weight, 7.65 Nm. So there is no point of no return any more: the motor can lift the arm from every angle. After a push of 40 N it goes down by 116 degrees and still comes back.
So the design rule is not "strong enough at the target" but "stronger than the weight at the worst angle".
Between 10.5 and 40 N there are a few pushes with 7 Nm after which the arm swings through the bottom and comes up on the other side. We do not count on such luck.`,
  );
  D.table(
    s,
    [
      ['Limit of the motor', 'Can it hold 1 kg at 45°?', 'Point of no return', 'First push that is lost'],
      ['6.5 Nm', 'Yes, it needs 5.4 Nm', '32°', '[[a|None needed.]] It falls when the load arrives'],
      ['7 Nm', 'Yes', '24°', '[[a|10.5 N]]'],
      ['7.5 Nm', 'Yes', '12°', '[[a|14.5 N]]'],
      ['8 Nm', 'Yes', '[[k|None]]', '[[k|None]] up to 40 N, the strongest we tried'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.6, 3.2, 2.6, 3.73], fs: 19, rowH: [0.6, 0.85, 0.65, 0.65, 0.85] },
  );
  wide(s, 'At the worst angle the arm needs almost **7.7 Nm**. A motor that gives more can lift it from everywhere. Ask for the worst angle, not for the target.', 5.3, 1.0, 19);
  src(s, 'Own simulation, pushes of 0.1 s in steps of 0.5 N, runs of 10 s.', 0.6, 6.45);

  s = D.slide(
    'Text left',
    'While the motor is at its limit, the sum must wait',
    [
      'The push of 10 N again. For a moment the motor gives all it has, and the arm is still too low.',
      'If I goes on adding in this time, it collects a large debt. Afterwards the arm shoots **26°** past the target.',
      'If I **stops adding** while the motor is at its limit, the arm goes only 3° past.',
      'It is one line in the program. You find it in the exercise: “if abs(torque) < MOTOR”.',
    ],
    `THE SUM MUST WAIT (3 min)
This is windup from A2.5, now with 1 kg at 45 degrees and a motor of 7 Nm.
Exactly: the sum grows as long as an error is left, also after the motor has left its limit. The line only takes away the part that is collected while the motor cannot follow. Past the target: 26.2 degrees and 2.8 degrees. Within 2 degrees after 2.02 s and 1.61 s.
Both arms come back here. With a larger debt or a target near the top the arm without this line can also turn over.
More careful methods are in A2.G16. A6.G8 shows why this is a question of stability and not only of comfort.
Check in any program that you take over: what happens to the sum while the output is cut off?`,
  );
  chart(s, J3.windup_t, [['stops adding', J3.windup[0].map((v) => v), 'k'], ['goes on adding', J3.windup[1], 'a']], {
    h: 4.2, title: 'Angle of the arm (target 45°)', lo: 20, hi: 80, unit: 10, xu: 0.5, xf: '0.0', x0: 0, x1: 3, xt: 'Time after the push (s)', alt: 'After the push the arm whose sum waits returns to 45 degrees; the arm whose sum goes on adding shoots up to 71 degrees and then comes back',
  });
  key(s, 'A controller must **know** when its motor cannot follow.', 5.65, 0.95, { fs: 19 });
  D.deeper(s, 'A6.G8', 'Limits and the sum');

  s = D.slide(
    'Title only',
    'What if the reserve is gone?',
    null,
    `WHAT IF THE RESERVE IS GONE? (3 min)
Discussion: "Our arm is at 26 degrees, moves down, and the motor is at its limit. What should the program do?"
A program can notice this: the torque has been at its limit for more than a short moment, and the error still grows. That is a clear sign, and it comes before the fall.
A planned way down is better than a fall, but it must begin EARLY. To let the arm sink slowly the motor needs torque to spare: it must carry the weight and also brake.
CAN A MOTOR AT ITS LIMIT STILL SLOW A FALL? Sometimes. What counts is the sum of all torques: motor and friction against weight and push. After the push of 10 N our motor gives 7 Nm all the time, and the arm still gets slower, from 1.08 to 0.12 radians per second, because above 24 degrees 7 Nm are more than the weight. But at its limit the motor has nothing to add. If the arm gets faster then, the program can do nothing against it.
Machines have this built in on many levels: brakes that close without current (A4), quadrotors that land when the battery is low, legged robots that sit down before they fall (B1).
The same question for a robot on wheels or legs that pushes something: B4.3. There the reserve is not the torque of a motor but the distance to the edge of the feet or wheels.
Who decides what a safe state is, and how it is tested for people nearby, belongs to E3. We give no limits for real machines here.`,
  );
  H.rows(
    s,
    [
      ['Notice it', 'The motor has been at its limit for a while, and the error still grows.', X.S],
      ['Go down early', 'Lower the arm while the motor still has torque to spare. At its limit it has nothing to add.', X.T],
      ['Say it', 'A message such as “load too heavy” helps the person who has to act now.', AMBER],
      ['Plan the reserve', 'Before you build: heaviest load, worst angle, largest push. Together, not one by one.', X.A],
    ],
    0.6, 1.4, 12.13, 0.92, 0.14, 3.2, { f1: 20, f2: 19 },
  );
  wide(s, 'A good machine has a **plan for the case that it loses**. What must protect people is the subject of A4 and E3.', 5.75, 0.85, 19);
  more(s, 'B4.3 (a robot that its own push could tip over)');

  // ═════════════════════════════ A6.6
  D.section('A6.6  How do you know that it still works tomorrow?', 'A6.6');
  s = H.opener(
    'A6.6',
    'How do you know that it still works tomorrow?',
    ['Today it works.', 'Tomorrow the load, the joint and the data are different.'],
    'About 42 minutes',
    `A6.6 HOW DO YOU KNOW THAT IT STILL WORKS TOMORROW? (42 min with this slide)
Goal: they do not trust a single successful test. They can name two margins, test the ends of a range, and set up a check that is repeated.`,
  );
  await D.fit(s, A + 'A6_topic6_opener.png', 7.15, 0.9, 5.5, 5.7, 'A map with a green region and one point in its middle');

  s = D.slide(
    'Title only',
    'What will be different tomorrow?',
    null,
    `WHAT WILL BE DIFFERENT? (3 min)
Collect first, then show the table. The right column is the direction in which each change pushes our point on the map.
LOAD: from A6.3 we know that both ends are dangerous.
FRICTION: grease is stiffer when it is cold, and joints wear (A5.7). In our arm more friction calms down a little, because it takes energy out; dry friction makes its own trouble (A6.G9).
AGE OF THE DATA: a second camera on the same cable, a new filter, a program that has grown.
BATTERY: with less voltage the motor cannot turn as fast and cannot give full torque at speed (A4, A5.3).
THE MODEL: our program assumes that the arm weighs 1.2 kg. Somebody screws a camera on it.
None of the changes looks like a mistake, so they are easy to miss.`,
  );
  D.table(
    s,
    [
      ['What changes', 'For example', 'What it does to our arm'],
      ['The load', 'An empty bottle, a full one', 'Empty: quicker. Full: sinks deeper, less reserve'],
      ['The joint', 'Cold grease, worn gears', 'More friction, or play between the teeth'],
      ['The age of the data', 'A second camera on the same cable', '[[a|Towards swinging]]'],
      ['The motor', 'A battery that is almost empty', { t: '**Less reserve**', color: AMBER }],
      ['What the program assumes', 'Somebody screwed a camera on the arm', 'It carries the wrong weight'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.4, 4.3, 4.43], fs: 19, rowH: [0.55, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  wide(s, 'None of these changes looks like a mistake. **The controller was tuned for a machine that no longer exists.**', 5.85, 0.85, 19);

  // FIGURE A6_topic6_one_test.png | A6/A6_pictures.py maps
  s = D.slide(
    'Text left',
    'One good test is one point on the map',
    [
      'We test our arm: it takes the load, gets the push, comes back. It works.',
      'What do we know now? One thing: **this** strength, with data of **this** age, worked **once**.',
      'All other points of the map are still white. We do not know whether the border is far away or very near.',
      'A test tells you more if you look for the border.',
    ],
    `ONE TEST IS ONE POINT (3 min)
Draw an empty map on the board and put one dot in it. Ask: "Would you sell this robot?"
The good question is not "does it work?" but "how far is it to the next failure?"
There are two ways to find out. Walk until it fails, in the simulation: the next slide. With a real arm students never do this. Or calculate it from a model: A6.G3.
In the exercise the students fill this map.`,
  );
  await H.fig(s, A + 'A6_topic6_one_test.png', 'The empty map with only one green point at strength 1 and 20 milliseconds; everywhere else question marks', {
    key: '“It works” is one point. **You need to know the distance to the border.**',
  });

  // FIGURE A6_topic6_margins.png | A6/A6_pictures.py margins
  s = D.slide(
    'Text left',
    'Two margins: how much later, how much stronger',
    [
      'We start at our setting and walk until one of the arms fails.',
      '**Upwards:** the data may be 28 ms older than today.',
      '**To the right:** all corrections may be 2.8 times as strong.',
      '**To the left:** they may drop to 0.56 of today.',
      'Such a distance is called a **margin**. A margin is what you can lose before it fails.',
    ],
    `TWO MARGINS (4 min)
Own simulation with loads of 0, 0.5 and 1 kg. In steps of 2 ms the last age at which all three work is 48 ms; 48 - 20 = 28. (Webots still passes at 50 ms. We take the smaller number.)
"All corrections stronger" also stands for changes that we did not order: a sensor that reports 10% too much, a motor that gives more torque for the same current, a lighter arm.
The first two margins belong to the empty hand, the third to the hand with 1 kg.
In control engineering they have names: the distance to the right is the GAIN MARGIN, the distance upwards the DELAY MARGIN. Often the delay is given as an angle, the PHASE MARGIN (A6.G3).
Walk diagonally: 12 ms later AND 1.75 times as strong. The empty hand fails, although each of the two changes alone would be harmless.
The limits are tested values: 2.8 works and 2.9 fails, 0.56 works and 0.55 fails.`,
  );
  await H.fig(s, A + 'A6_topic6_margins.png', 'The map with three arrows from our setting to the borders: 28 milliseconds later, 2.8 times as strong, and 0.56 times as strong', {
    key: 'Two changes together use up the margin **faster** than each one alone.',
  });
  D.deeper(s, 'A6.G3', 'Margins, calculated');

  s = D.slide(
    'Title only',
    'How large should a margin be?',
    null,
    `HOW LARGE? (3 min)
Calculated with the linear model for each load, strength 1, data 20 ms old. They answer "from when on does a small swing grow?" and therefore are a little larger than the distances on the map, where the arm must also be calm in time.
Everything in this table is rounded DOWN: a margin that is really 33.6 ms is written as 33. Phase margins: 45, 47 and 43 degrees. The book of Åström and Murray calls a phase margin of 30 to 60 degrees, a gain margin of 2 to 5 and a distance of 0.5 to 0.8 (A6.G3) typical. These are habits that have worked, no law of nature.
Look at the lowest line together: which arm is the weakest point? For delay and for strength it is the empty hand.
How large a margin you need depends on what may change. If you know that your data get at most 10 ms older, 33 ms are plenty. If you do not know, find out first.`,
  );
  D.table(
    s,
    [
      ['Until a small swing grows', 'Empty hand', '0.5 kg', '1 kg'],
      ['The data may become older by', '[[a|33 ms]]', '57 ms', '70 ms'],
      ['All corrections may be stronger by', '[[a|2.8 times]]', '4.8 times', '6.7 times'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.63, 2.7, 2.4, 2.4], fs: 20, rowH: [0.6, 0.8, 0.8] },
  );
  D.txt(s, 'Books call it usual when the corrections may become 2 to 5 times as strong. For the delay they count in parts of a swing: 30° to 60°, where a full swing is 360°. The empty hand has 45°.', { x: 0.75, y: 3.75, w: 11.8, h: 0.95, fontSize: 18 });
  wide(s, 'The weakest arm counts. First ask **what can change, and by how much**. Then you know how large the margin must be.', 4.95, 1.05, 20);
  src(s, `Calculated for small swings, rounded down; strength 1, data 20 ms old. Usual values: ${D.cite('astrom2021')}, chapter 10.`, 0.6, 6.2);
  D.deeper(s, 'A6.G3', 'Margins, calculated');

  s = D.slide(
    'Title only',
    'Which setting would you take?',
    null,
    `WHICH ONE? (3 min)
Let them vote before the next slide. Most people take the last line: it gives way least and is back first, for all three loads.
Own simulation with three loads, data 20 ms old, 12 Nm. "Gives way" and the time are the worst of the three arms. The time runs from the push until the arm stays within 2 degrees.
Strength 0.7: 8.5 degrees, 0.94 s. Strength 1: 6.5 degrees, 0.75 s. Strength 1.4: 4.9 degrees, 0.27 s. Strength 2: 3.4 degrees, 0.22 s.
All four pass the test. So the test cannot tell us which one will still work tomorrow.
Do not show the answer yet.`,
  );
  D.table(
    s,
    [
      ['Strength', 'Do all three arms work?', 'Gives way by at most', 'Stays within 2° after'],
      ['0.7', '[[k|yes]]', '8.5°', '0.94 s'],
      ['1', '[[k|yes]]', '6.5°', '0.75 s'],
      ['1.4', '[[k|yes]]', '4.9°', '0.27 s'],
      ['2', '[[k|yes]]', '[[k|3.4°]]', '[[k|0.22 s]]'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 3.6, 3.2, 3.13], fs: 22, rowH: 0.7 },
  );
  wide(s, 'Four settings, tested with three loads on one day. All pass. **Which one would you give to a customer?** Write down your choice before you go on.', 5.3, 1.05, 20);
  src(s, 'Own simulation, data 20 ms old, push of 10 N. The worst of the three arms counts.', 0.6, 6.5);

  // FIGURE A6_topic6_random_arms.png | A6/A6_pictures.py random
  s = D.slide(
    'Text left',
    'A thousand arms, each a little different',
    [
      'We let the computer build 1,000 arms. For each one it chooses at random: load, friction, age of the data, strength of the motor.',
      'Then all of them take the same test. A cross is an arm that failed.',
      '**Too gentle:** the heavy ones fail.',
      '**Too strong:** light arms with old data fail.',
      '**Strength 1:** all 1,000 work.',
    ],
    `A THOUSAND ARMS (4 min)
Drawn evenly at random: load 0 to 1.5 kg, friction 0.05 to 0.3 Nm per radian per second, age of the data 10 to 50 ms, motor 10.5 to 12 Nm. Same 1,000 arms for each strength.
Across: the load. Upwards: the age of the data. Friction and motor are not drawn; this is why green dots and crosses mix a little at the border.
With 0.35 only 272 work, with 1 all 1,000, with 3 only 680.
Such a test costs nothing in a simulation. It is called a MONTE CARLO test, after the casino.
Be careful: "all 1,000 work" does not mean "always". We looked for an arm in the same ranges that fails, and found one in a corner: empty hand, data 50 ms old, the least friction, the weakest motor. Such a corner is so rare that 1,000 random arms did not hit it. So test the corners as well. With the rule of three from A1: with 0 failures in 1,000 trials up to 0.3% of such arms can still fail. And it only speaks about arms from these ranges, and only about the simulation.`,
  );
  await H.fig(s, A + 'A6_topic6_random_arms.png', 'Three scatter plots of 1,000 random arms over load and age of the data: with strength 0.35 the heavy ones fail, with strength 1 all work, with strength 3 light arms with old data fail', {
    key: 'Change **everything at once**, at random. So you find what you did not think of.',
    src: 'Own simulation: load 0 to 1.5 kg, data 10 to 50 ms old, motor 10.5 to 12 Nm, friction 0.05 to 0.3 Nm s/rad.',
  });

  s = D.slide(
    'Text left',
    'The best in the test is not the best tomorrow',
    [
      'Strength 2 was the winner of our small test. Of the 1,000 arms it loses 106.',
      'Strength 1 was slower, and it loses none.',
      'The curve is flat near its top. There the setting can change a little to each side, and almost all arms still work.',
      'A controller that keeps working although the machine is different is called **robust**.',
    ],
    `ROBUST (3 min)
Compare with the votes from two slides ago. Who would now change?
Working arms of 1,000: strength 0.25: 90; 0.35: 272; 0.5: 556; 0.7: 926; 1: 1,000; 1.4: 981; 2: 894; 3: 680; 4: 476.
The same story in other lectures: a planner that hugs the obstacle, a network that is perfect on its training data (D2). "Best in the test" and "safe tomorrow" are different goals.
The choice depends on the range that you draw from. If the data are never older than 20 ms, strength 2 can be a good choice; test it with the ranges of the loads, the friction and the motor. So the work is not in the calculation, it is in knowing your ranges.`,
  );
  bars(s, ['0.25', '0.35', '0.5', '0.7', '1', '1.4', '2', '3', '4'], [90, 272, 556, 926, 1000, 981, 894, 680, 476], 5.7, 1.3, 7.03, 4.2, { title: 'How many of 1,000 different arms work', alt: 'Bars over the strength: 90, 272, 556, 926, 1,000, 981, 894, 680 and 476 of 1,000 arms work; the most at strength 1', hi: 1150, fmt: '#,##0', xt: 'Strength of all corrections', gap: 35, colors: ['2E9E5B'] });
  key(s, 'Do not choose the winner of one test. **Choose the middle of what works.**', 5.65, 0.95, { fs: 19 });

  s = D.slide(
    'Text left',
    'When no common strength works for all',
    [
      'With data 70 ms old the green wedge has ended. The empty hand needs a gentle program, the heavy one a strong one.',
      'But the program can **find out** what it carries. When the arm rests at its target, the torque of the sum is what the load needs.',
      'So we choose the strength from the sum: gentle at first, stronger when the hand is heavy.',
      'Now all three arms work. Such a controller **adapts**. New fixed numbers for P, I and D are the other way.',
    ],
    `A CONTROLLER THAT ADAPTS (4 min)
Own simulation at 70 ms, load after 0.5 s, push after 4 s. The rule works for all 41 loads that we tried from 0 to 1 kg, in steps of 25 g. The best common strength for our P, I and D works for 80% of them.
IS A RULE NEEDED? Not here. Only the common multiplier of P 20, I 40, D 3 fails. The fixed numbers P 8, I 15, D 2 also work for all 41 loads, and in Webots for the three loads. At 70 ms they are as good as the rule: the hand with 1 kg sinks by 27 and not by 30 degrees, and both are back within 2 degrees after 1.2 s. With data 20 ms old the rule is quicker: 0.9 and not 1.3 s after the push. So first try simple new numbers. A rule pays when the loads are very different.
Both start gently, because they do not know the load yet. So the hand with 1 kg sinks far when it gets the load. With fresh data the plain controller is better.
In Webots the rule works for the three loads up to 72 ms. At 74 ms the hand with 1 kg fails.
A controller that changes its own numbers is a new source of trouble: it can learn the wrong thing, for example when somebody leans on the arm. Its limits must be tested as well.`,
  );
  chart(s, J3.full_t, [['Empty hand', J3.full_rule[0], 's'], ['0.5 kg', J3.full_rule[1], 't'], ['1 kg', J3.full_rule[2], 'a']], {
    h: 4.2, title: 'The rule with data 70 ms old: angle in degrees', lo: -35, hi: 15, unit: 5, xu: 1, xf: '0', x1: 8, xt: 'Time (s)', alt: 'Three arms with the adapting rule and data 70 milliseconds old: they sink by 0, 16 and 30 degrees under the load, give way after the push, and all three calm down',
  });
  key(s, 'First **more margin**, then clever rules. Never the other way round.', 5.65, 0.95, { fs: 19 });

  s = D.slide(
    'Text left',
    'The rule in three steps',
    [
      'In the exercise this rule replaces the function **correct**.',
      '**1:** the sum gives the torque that the load needs.',
      '**2:** from this we choose the strength, between 0.45 and 0.77.',
      '**3:** P and D get this strength.',
      'Try to find your own rule before you copy this one.',
    ],
    `THE RULE (3 min)
total is the error added up over time, in radian seconds. In the program as delivered the sum gives the torque STRENGTH * KI * total. In this rule it has a fixed factor of 20 (half of KI = 40, found by trying): "20 * total" is a torque in Nm and does not change when the strength changes. If the strength also multiplied the sum, each change of the strength would push the arm. With 40 instead of 20 the two loaded arms are not calm in time at 70 ms.
WHEN IS IT THE TORQUE OF THE LOAD? Only when the arm rests at its target, the weight of the arm itself is known, and nobody leans on it. While the arm moves it is only a guess. At the horizontal 1 kg needs 4.12 Nm, at 45 degrees 2.91 Nm.
0.45 for an empty hand; with 1 kg the sum holds about 4 Nm: 0.45 + 0.08 x 4 = 0.77.
min and max limit the value from which the strength is chosen, so the strength stays between 0.45 and 0.77. The torque for the load itself is not limited here (1 kg needs 4.12 Nm). A program that changes its own numbers needs such limits.
If the class is to find its own rule first (slide 68), skip this slide and come back to it.
STRENGTH and KI from the top of the file are not used any more, so their sliders do nothing. KP and KD are used.
Good homework: what happens if the person takes the load away again?`,
  );
  D.code(
    s,
    `def correct(error, speed, total):
    # 1. the torque from the sum, in Nm
    load_torque = 20 * total

    # 2. gentle when empty, stronger when heavy
    strength = 0.45 + 0.08 * max(0, min(4, load_torque))

    # 3. P and D with this strength, load carried
    pd = KP * error - KD * speed
    return strength * pd + load_torque`,
    5.7, 1.35, 7.03, 3.6, 14,
  );
  key(s, 'It works for all three arms with data up to **72 ms** old. At 74 ms the full hand fails. **Every rule has a border.**', 5.15, 1.0, { fs: 19 });
  src(s, 'Measured in Webots with the exercise A6_three_loads.', 5.7, 6.3, 7);

  s = D.slide(
    'Text left',
    'A check that you can repeat every month',
    [
      'A machine changes slowly. Measure it with the same push again and again, and write the numbers down.',
      'Here, in the simulation, the data of the empty hand get older, from 20 to 48 ms. It still “works” in each test.',
      'But the **overshoot** grows: 1.6°, 2.2°, 3.2°, 4.6°. It warns us before the arm fails, at 50 ms in this calculation.',
      'Look at the empty hand first. With 1 kg the numbers hardly change.',
    ],
    `A CHECK THAT YOU REPEAT (4 min)
Own simulation, push of 10 N. Past the target, empty hand: 20 ms 1.6 degrees; 24: 1.6; 28: 1.5; 32: 1.5; 36: 1.7; 40: 2.2; 44: 3.2; 48: 4.6. With 1 kg: 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.5.
Note that nothing happens until 36 ms. Then it goes fast. So a limit such as "stop and look for the cause when the overshoot is more than twice the value of the first day" makes sense here.
The border is calculated. In Webots the empty hand still passes at 50 ms, with an overshoot of 5.2 degrees, and fails at 60 ms. The warning is the same.
A good check: the same push, the same load, the same place, a log with date. Then you compare with the machine of the first day and not with your memory.
STUDENTS DO THIS CHECK ONLY IN THE SIMULATION. A push can make an arm swing or fall, as this lecture shows. With a real arm it is work for trained people: with a risk assessment, a device that gives the push behind a guard, and nobody in the reach of the arm (A4, E3).`,
  );
  chart(s, J.age, [['Empty hand', J.age_past.map((v) => v[0]), 's'], ['0.5 kg', J.age_past.map((v) => v[1]), 't'], ['1 kg', J.age_past.map((v) => v[2]), 'a']], {
    h: 4.2, title: 'Past the target after the push, in degrees', lo: 0, hi: 5, unit: 1, x0: 20, x1: 50, xu: 5, xf: '0', xt: 'Age of the data (ms)', alt: 'The overshoot of the empty hand stays near 1.6 degrees up to 35 milliseconds and then rises to 4.6 at 48; the other two arms change little',
  });
  key(s, 'Same push, same load, with date. **A number that grows is a message.**', 5.65, 0.95, { fs: 19 });

  s = D.slide(
    'Title only',
    'What our simulation does not know',
    null,
    `WHAT IS MISSING (3 min)
Everything we calculated today belongs to a simulated arm. The left column is missing in the exercise AND in our own calculations, unless a slide says something else.
DRY FRICTION: a joint that sticks. With I in the loop it can lead to a slow, endless hunt around the target (A6.G9).
GEAR PLAY: the motor turns a little before the arm follows. At strength 2 our arm goes on trembling when it stands straight up, and is calm when it holds its hand out (A6.G9).
BENDING: a long thin arm is a spring of its own, with its own rhythm. Strong corrections can make it swing in this rhythm.
HEAT: the motor gives less when it is hot (A4.1).
So a simulation can show that something does NOT work. That it works must be shown on the real machine, in small steps. C2.3 is about this gap.`,
  );
  D.table(
    s,
    [
      ['Not in the simulation', 'What a real arm may do because of it'],
      ['**Dry friction:** the joint sticks a little', 'It stops beside the target, or hunts slowly around it'],
      ['**Play** between the teeth of the gear', 'It trembles where no weight presses the teeth together'],
      ['**Bending** of the arm', 'It vibrates in a rhythm of its own when the corrections are strong'],
      ['**Heat** in the motor', 'Less torque after an hour of work'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.4, 6.73], fs: 20, rowH: [0.55, 0.75, 0.75, 0.75, 0.75] },
  );
  wide(s, 'A simulation can show you that a setting is **bad**. That it is **good** you learn only on the real machine, in small and safe steps.', 5.3, 1.0, 20);
  D.deeper(s, 'A6.G9', 'Gear play, dry friction');

  s = D.slide(
    'Title only',
    '“It is stable.” How do you know?',
    null,
    `HOW DO YOU KNOW? (4 min)
Four levels of evidence. Each one is better than the one above, and costs more.
Read the third column aloud. It says what is still open.
Which evidence is needed depends on what happens when it fails, and for many machines rules and laws decide it (E3). We give no list here.
LEVEL 4: a calculation that covers all cases of a kind at once, without trying them one by one: all pushes for one arm, or all loads in a range. A6.G5 shows the first kind for our arm: all starts below the rim, for one load and with fresh data. It holds for the model, and it is only as good as the model.
Useful sentence for a report: "Loads from 0 to 1.5 kg, data 10 to 50 ms old, a push of 10 N: all 1,000 simulated arms returned to within 2 degrees and stayed there within 1.2 seconds of the push. All passed both one-second tests." (Not "were calm within 1.2 seconds": in the second after that, 66 of them still moved by half a degree or more.)`,
  );
  D.table(
    s,
    [
      ['How we know', 'What we did', 'What is still open'],
      ['**1. Tried**', 'It worked once', 'Everything else'],
      ['**2. Ends tested**', 'Lightest and heaviest load, oldest data, weakest motor', 'The combinations'],
      ['**3. Drawn at random**', 'Many arms, everything different at once', 'Rare cases, and what the simulation does not know'],
      ['**4. Calculated**', 'A proof for all pushes, or for all loads in a range', 'Whether the real arm is like the model'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 4.93, 4.0], fs: 20, rowH: [0.6, 0.65, 0.9, 0.9, 0.7] },
  );
  wide(s, 'Do not say “it is stable”. Say **for which loads, which data, which pushes**, and how you know.', 5.6, 0.95, 20);
  D.deeper(s, 'A6.G5', 'A proof for our arm');

  // ═════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', 'A6');

  // FIGURE A6_exercise_panel_predict.png | A6/A6_panel_pictures.py
  s = D.slide(
    'Text left',
    'This week: one program, three loads',
    [
      '**1. Guess first,** because the first run starts by itself. The hands get nothing, 0.5 kg and 1 kg, then all get the same push. Which hand sinks most, both times?',
      '**2.** Open **worlds/three_loads.wbt** in Webots. Put the control panel beside it.',
      '**3.** Open the next experiment and choose what you expect. Only then press **Run**.',
      '**4.** Look at the three curves and at the line that you get for each arm.',
      '**5.** Your runs draw a **map**, point by point.',
    ],
    `THE EXERCISE (3 min)
Open the world once on your own computer before the lecture: unzip A6_three_loads.zip. Nothing is downloaded from inside Webots.
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1. So everybody writes down two guesses before that: which hand sinks most when it gets its load, and which one after the push. Do not tell the result.
The line for each arm says how far it sinks, how long it needs, and how much torque it takes.
The program is one line long: correct(error, speed, total). The panel changes only numbers. The last task asks for a program.
If experiments 1 to 3 are done BEFORE A6.3, the guesses are worth more.
Without the panel: change the values at the top of controllers/hold/hold.py, save, and reload the world.
Not collected, not graded.`,
  );
  await D.fit(s, A + 'A6_exercise_panel_predict.png', 5.7, 1.3, 7.03, 4.45, 'The control panel of the exercise with the question of experiment 2 and three possible answers, before one is chosen');
  key(s, 'First the guess, then the run. A guess that was wrong shows you **where to look**.', 5.85, 0.9);

  s = D.slide(
    'Title only',
    'Six experiments: what do you expect?',
    null,
    `WHAT DO YOU EXPECT? (3 min)
Give them two minutes to write down a guess for each line, alone. Then compare with the neighbour.
The guesses of the panel are saved with the results, so nobody has to remember them.
Do not show the next two slides before they have run the experiments or at least made their guesses.`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Your guess'],
      ['1', 'Nothing', 'Which hand sinks most under its load? Which one after the push?'],
      ['2', 'The data are 40 ms old, then 60 ms', 'At 60 ms the empty hand swings on (slide 2). And at 40 ms?'],
      ['3', 'Corrections 3 times as strong: fresh data, then 40 ms', 'Better or worse?'],
      ['4', 'Corrections only 0.4 times as strong', 'Which arm fails now?'],
      ['5', '45°, a motor of 7 Nm, push of 10 N, then 15 N', 'Does the arm with 1 kg come back?'],
      ['6', 'Other loads: 0.25 to 2.5 kg', 'Up to which load does it work?'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [0.8, 6.0, 5.33], fs: 19, rowH: [0.55, 0.72, 0.68, 0.72, 0.68, 0.72, 0.68] },
  );
  D.txt(s, 'Write your guesses down before you run anything.', { x: 0.6, y: 6.4, w: 12.1, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Title only',
    'What we measured: experiments 1 to 3',
    null,
    `WHAT WE MEASURED, 1 TO 3 (3 min)
Our own runs in Webots R2027a. "s" is the time after the push from which on the arm stays within 2 degrees. Small differences on another computer are normal.
Go line by line and ask: "Whose guess was different, and why?"
Experiment 1: the heavy hand sinks most under the load. After the push the empty hand gives way most, although it carries least.
Experiment 3: with fresh data three times the strength is much better, all three stay less than 2 degrees below the target after the push. With data 40 ms old two arms fail.
In no line does the hand with 0.5 kg fail alone.`,
  );
  D.table(
    s,
    [
      ['What we changed', 'Empty hand', '0.5 kg', '1 kg'],
      ['1. Nothing: below the target under the load, then after the push', '0°, then 6.4°', '5.3°, then 5.7°', '11.1°, then 5.2°'],
      ['1. Nothing: stays within 2° after', '0.24 s', '0.62 s', '0.76 s'],
      ['2. Data 40 ms old', '0.50 s', '0.56 s', '0.71 s'],
      ['2. Data 60 ms old', '[[a|fails]], it swings', '0.49 s', '0.66 s'],
      ['3. Three times as strong, fresh data', 'always within 2°', 'always within 2°', 'always within 2°'],
      ['3. Three times as strong, data 40 ms old', '[[a|fails]]', '[[a|fails]]', '0.23 s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.33, 2.2, 2.1, 2.5], fs: 17, rowH: [0.5, 0.72, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  wide(s, 'Too strong or too late: **the empty hand** fails first.', 5.65, 0.75, 20);
  src(s, 'Own runs in Webots R2027a. Seconds and “within 2°”: after the push.', 0.6, 6.5);

  s = D.slide(
    'Title only',
    'What we measured: experiments 4 to 6',
    null,
    `WHAT WE MEASURED, 4 TO 6 (3 min)
The same kind of runs in Webots.
Experiment 5: after the push of 15 N the hand with 1 kg falls to 95 degrees below its target. The program is the same as after 10 N.
Experiment 6, stays within 2 degrees after: 0.25 kg 0.26 s; 0.75 kg 0.70 s; 1 kg 0.76 s; 1.5 kg 0.86 s; 2 kg 2.43 s; 2.5 kg fails. When they get their load, they sink by 2.5, 8.1, 11.1, 17.3, 35.6 and 58.7 degrees.
Why does 2 kg need so long? Holding alone takes 11.8 of 12 Nm. 2.5 kg would need 13.8 Nm.
"Works" is not "safe": the hand with 2 kg sinks by 36 degrees before it comes back.`,
  );
  D.table(
    s,
    [
      ['What we changed', 'Empty hand', '0.5 kg', '1 kg'],
      ['4. Strength 0.4', '0.95 s', '1.49 s', '[[a|fails]], swings slowly'],
      ['5. 45°, motor of 7 Nm, push of 10 N', '0.27 s', '0.71 s', '1.59 s'],
      ['5. 45°, motor of 7 Nm, push of 15 N', '0.87 s', '1.04 s', '[[a|fails]], it falls'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [5.33, 2.2, 2.1, 2.5], fs: 18, rowH: [0.55, 0.62, 0.62, 0.62] },
  );
  D.txt(s, '**6. Other loads.** 0.25, 0.75 and 1.5 kg are back within a second. The hand with 2 kg sinks by 36° and needs 2.4 s. 2.5 kg fails: the motor is too weak.', { x: 0.75, y: 4.15, w: 11.8, h: 0.95, fontSize: 19 });
  wide(s, 'Too weak, or a weak motor: **the full hand** fails first. So test both ends of the range.', 5.4, 0.85, 20);
  src(s, 'Own runs in Webots R2027a. Seconds: from when on the arm stays within 2° after the push.', 0.6, 6.5);

  // FIGURE A6_exercise_panel_map.png | A6/A6_panel_pictures.py
  s = D.slide(
    'Text left',
    'Draw your own map, then beat it',
    [
      '**Experiment 7:** change only the strength and the age of the data. Sketch first where you expect the border.',
      'First press **Start here**: it brings back the loads, the motor and the target.',
      'Each run gives a row of three marks. A green dot works, a red cross fails.',
      '**Experiment 8:** at 70 ms no common strength works for all three. Write a better function **correct**.',
      'Our rule passes at 72 ms and fails at 74 ms. Does yours go further?',
    ],
    `YOUR OWN MAP (3 min)
The picture shows the map of the panel after three runs. The marks of one run belong to the left, the middle and the right arm; the middle mark stands at the exact place. 36 of our own 64 pairs of values are in the README of the exercise.
WHY "START HERE": experiment 6 leaves loads of up to 2.5 kg in the hands. The motor cannot hold this load, whatever the strength is.
A good way to work: a group of four divides the strengths among them and puts the results together.
Look for the border with as few runs as possible: always try the middle between a run that works and one that fails. This is a small lesson in searching.
Experiment 8 is open. The README gives two steps as a hint: a fixed number smaller than 40 for the sum, then the strength from the torque of the sum. Other fixed numbers for P, I and D are allowed, too; let the groups compare both ways: how deep do the hands sink, which loads work, which age of the data (in steps of 2 ms) fails first? The map starts empty when the function changes, because a map shows one program only. A predictor that calculates where the arm is now could go further.`,
  );
  await D.fit(s, A + 'A6_exercise_panel_map.png', 5.7, 1.3, 7.03, 4.45, 'The map of the control panel: green dots and red crosses for three loads over strength and age of the data');
  key(s, 'Which strength works for all three arms with the **oldest** data?', 5.85, 0.9);

  H.takeaway(s = D.slide(
    'Title only',
    'What to take home',
    null,
    `TAKE HOME (2 min)
One sentence for each topic. Let the students say them first, with the six questions of slide 3.
THE QUESTION OF THE START: a machine starts to swing when we correct it more strongly, because its data are old. The push comes at the wrong moment and feeds the swing. A setting that works tomorrow lies in the middle of the map, far from every border, and it was tested with the ends of the range and with many random arms.
NEXT: B1_2 looks at machines that fall without feedback.`,
  ), [
    ['A6.1', 'Stable means: a small push is forgotten. A motor can build a bowl where nature has a hill.', X.INK],
    ['A6.2', 'It passes the target because it is fast there. The brake D takes the energy out.', X.T],
    ['A6.3', 'Old data turn a correction into a push for the swing. Strong needs fresh.', X.A],
    ['A6.4', 'Slow disturbances yes, fast ones no. In its own rhythm the loop makes them worse.', X.S],
    ['A6.5', 'A motor that can hold may still be too weak to recover. Look for the point of no return.', AMBER],
    ['A6.6', 'One good test is one point. Know the distance to the border, and test the ends of the range.', X.INK],
  ], 0.78, 0.9);

  H.quiz(
    [
      {
        name: 'coming to rest',
        ask: [
          'An arm stands straight up. Its weight pushes away with 5 Nm per radian. P is 4. What happens?',
          'The tilt of a stick doubles every 0.2 s. It starts at 1°. How far has it tilted after 0.6 s?',
          'An arm passes its target by 14° and swings for seconds. Which of P, I and D do you raise first?',
          'An arm swings 5 times per second. Its data are 50 ms old. Which part of a swing is that?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on the slide after the next one.',
      },
      {
        name: 'tomorrow',
        ask: [
          'Since yesterday an arm trembles, but only when its hand is empty. What may have changed?',
          'The weight pulls with at most 8 Nm. The motor gives 9 Nm. Is there a point of no return?',
          'An engine shakes an arm in the rhythm in which its loop is worst. Do you make the loop stronger?',
          'A setting works with 0.5 kg, tested once. What do you test next?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nThese four need no calculation. Ask for the reason, not only for the answer. The answers are on the next slide.',
      },
    ],
    [
      'It **falls to the side** until the stretched spring holds it. With P more than 5 it comes back.',
      'Three times doubled: 2°, 4°, **8°**.',
      '**D.** It takes the energy out of the swing.',
      'One swing takes 200 ms, so it is **a quarter**. The worst moment.',
      '**Older data** or **stronger corrections**. Both hit the light arm first.',
      '**No.** The motor is stronger than the weight at every angle.',
      '**Not blindly.** It moves the hill, so calculate first. Safer: a soft mount or another speed of the engine.',
      '**The ends:** empty and heaviest, with older data and a weaker motor. Then many at random.',
    ],
    `ANSWERS (3 min)
1. The spring of P is weaker than the weight. The arm falls until the weight, which grows more slowly than the angle, and the spring are equal. It is a stable place, but not the one we want. (With P exactly 5 the simple calculation says nothing. We do not build on that.)
2. 0.6 s are three doublings: 8 degrees. Real sticks fall a little more slowly at large angles.
3. D. More P would make it quicker and swing more. I does not help against a swing.
4. 1/5 s = 200 ms; 50 of 200 = one quarter. Then the push of P comes together with the speed and feeds the swing most.
5. Look for a new filter, a second camera on the cable, a slower program; or for a changed gain. If the joint got more play it can also tremble (A6.G9).
6. No. With 9 Nm it can lift the arm from every angle, if there is no other load and the arm may turn that far. This answer holds for the calculation; a hot motor gives less.
7. Not blindly. A stronger loop moves the hill upwards and makes it higher (waterbed). At the old rhythm it may even help: with three times the strength our arm is better there, 1.1 instead of 1.4, but it has a hill of 3.1 at 9 Hz and little room for old data. So calculate first. The simple ways come first: a soft mount, another speed of the engine.
8. One good test with the middle load says little. The middle is never the first to fail.`,
  );

  D.terms(
    [
      ['Stable', 'A small push is forgotten: the machine comes back to its resting place.', 'A6.1'],
      ['Unstable', 'A small push grows. The machine runs away from its resting place.', 'A6.1'],
      ['Doubling time', 'The time in which a tilt becomes twice as large when there is no correction.', 'A6.1'],
      ['Overshoot', 'How far a motion goes past the target.', 'A6.2'],
      ['Damping', 'Taking energy out of a swing, by friction or by a brake in the program.', 'A6.2'],
      ['Settling time', 'The time until a value comes into a small band around the target and stays there. Ours: 2°.', 'A6.2'],
      ['State', 'The numbers that you need today to calculate what comes next, here angle and speed.', 'A6.2'],
      ['Age of the data (delay)', 'The time between a motion and the answer to it: sensor, filter, cable, program, motor.', 'A6.3'],
      ['Strength (gain)', 'How large a correction is for a given error. Here one number that multiplies P, I and D.', 'A6.3'],
      ['Disturbance', 'Everything that moves the machine away from its target without being asked.', 'A6.4'],
      ['Frequency', 'How often per second something repeats. Unit: hertz (Hz).', 'A6.4'],
      ['Waterbed', 'If a loop gets better at one frequency, it gets worse at another one.', 'A6.4'],
      ['Point of no return', 'The angle where the weight becomes stronger than the motor. An arm that rests behind it cannot be lifted at once.', 'A6.5'],
      ['Region of attraction', 'All starts from which the machine comes back to its target.', 'A6.5'],
      ['Windup', 'The sum goes on growing while the motor is at its limit. A large overshoot follows.', 'A6.5'],
      ['Margin', 'How much may change before it fails: so much later, so many times stronger.', 'A6.6'],
      ['Robust', 'It keeps working although the machine is different from the one that was tested.', 'A6.6'],
      ['Monte Carlo test', 'A test with many machines or situations that are drawn at random.', 'A6.6'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word is explained.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Facts on the main slides', ids: ['milton2016', 'stein2003', 'astrom2021', 'smith1981', 'merlin2006', 'nasa_enterprise'] },
      {
        head: 'Go deeper',
        ids: ['maxwell1868', 'nyquist1932', 'kalman1960control', 'kalman1963', 'lyapunov1992', 'lasalle1960', 'takegaki1981', 'safonov1977', 'doyle1978', 'insperger2017', 'armstrong1994', 'olsson2001', 'nordin2002', 'dai2021'],
      },
      { head: 'To read next', ids: [['astrom2021', 'Free PDF from the authors. Chapters 1, 10 and 12'], ['tedrake_underactuated', 'Free online, with programs']] },
      {
        head: 'Robots in the pictures, and tools',
        lines: ['Arm, cart and poles: own models of this course. Exercise world: Webots R2027a, Cyberbotics', 'All pictures, animations, maps and charts were made for this course. The programs are in the folder source/A6'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at NASA or in the book itself.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A6.G1', 'From an arm to matrices', 'State space, a straight line instead of a cosine, cart and pole'],
      ['A6.G2', 'Poles', 'What they say, three loads, and the loop time of A2 calculated'],
      ['A6.G3', 'Frequency response and margins', 'Bode, the distance from −1, the law of the waterbed'],
      ['A6.G4', 'What can be steered, what can be seen', 'Two poles on one cart; which sensor is enough'],
      ['A6.G5', 'Energy that only falls', 'Lyapunov for our arm, with the limit of its motor'],
      ['A6.G6', 'Gains from a price list', 'LQR, which starts are caught, and what it guarantees'],
      ['A6.G7', 'Delay and doubt, calculated', 'Oldest data, the shortest stick, unknown parts of the arm'],
      ['A6.G8', 'Samples, limits and the sum', 'Loop time against delay; windup as a question of stability'],
      ['A6.G9', 'Gear play and dry friction', 'Small swings that never stop, and how to stop them'],
    ],
    `GO DEEPER
Nine items for readers who want the matrices, the proofs and the limits. They need derivatives, complex numbers and matrices (A0).
All numbers come from A6/A6_go_deeper_numbers.py and A6/A6_more_numbers.py, for the arm of the lecture (inertia 0.128, 0.216 and 0.304 kg m² with 0, 0.5 and 1 kg; friction 0.1 Nm s/rad; P 20, I 40, D 3).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G1
  s = D.deep(
    'A6.G1',
    'Title only',
    'One matrix says how the state changes',
    null,
    `STATE SPACE
q angle, J inertia with the load, b friction, tau torque, m g c weight torque at the horizontal (with a load it is W = 3.53 + 4.12 m_load, so 7.65 Nm with 1 kg).
q* is the target. u is the torque ABOVE the one that holds the arm at q*.
Second row of A: the weight changes with the angle, d/dq (−m g c cos q) = m g c sin q. At the horizontal target it is zero, at 45 degrees 17.8 per s², straight up 25.1 per s² (1 kg). A positive entry pushes away from the target.
B says how strongly the torque acts: 1/J = 7.8, 4.6 and 3.3 rad/s² per Nm.
With I the state gets a third number, the sum S, with dS/dt = q* − q.
The word "state space" and the habit of writing it like this go back to R. E. Kalman around 1960.`,
  );
  gain(s, 'Here you get the arm as a matrix equation. All other items build on it.');
  H.formula(s, E + 'motion', 'speed up = motor − friction − weight', 0.6, 1.75, 12.13, 0.95, { fs: 24, split: 6.6, size: 18 });
  H.formula(s, E + 'ss', '', 0.6, 2.9, 12.13, 1.75, { fs: 22 });
  H.rows(
    s,
    [
      ['A', 'what the arm does by itself. The green entry is the weight: positive means “it pushes away”.', X.INK],
      ['B', 'what the motor can do. With 1 kg the same torque moves the arm less: 3.3 and not 7.8 rad/s² per Nm.', X.A],
      ['u', 'the torque of the controller above the one that holds the target. P and D together: u = −K x.', X.T],
    ],
    0.6, 4.9, 12.13, 0.56, 0.1, 1.2, { f1: 20, f2: 17 },
  );

  // FIGURE A6_G1_line.png | A6/A6_deeper_pictures.py line
  s = D.deep(
    'A6.G1',
    'Text left',
    'A straight line instead of a cosine',
    [
      'The weight follows a cosine. Matrices can only do straight lines.',
      'So we put a line through the target: the **linear model**. It is the slope of the curve at this one point.',
      'At 45° with 1 kg the line is wrong by 4% of the change after 5° and by 21% after 45°.',
      'Everything we calculate with poles and margins is true **near the target**. A large push needs a simulation, or the energy of A6.G5.',
    ],
    `LINEARISATION
Change of the weight torque from 45 degrees upwards, true value and line: 5 deg −0.49 and −0.47 Nm, 10 deg −1.02 and −0.94, 20 deg −2.18 and −1.89, 30 deg −3.43 and −2.83, 45 deg −5.41 and −4.25 Nm.
The green band is 10 degrees to each side, where the error of the line is below 10%.
A theorem of Lyapunov makes this useful: if the linear model calms down exponentially, the true arm does so too, in some neighbourhood of the target. It does not say how large the neighbourhood is.
The limit of the motor and dry friction have no useful line at all: A6.G8, A6.G9.`,
  );
  await H.fig(s, A + 'A6_G1_line.png', 'The torque of the weight over the angle, a cosine, and its tangent at 45 degrees. They agree within a band of 10 degrees to each side', {
    key: 'A linear model answers questions about **small** pushes.',
  });

  // FIGURE A6_G1_cart.png | A6/A6_deeper_pictures.py cart
  s = D.deep(
    'A6.G1',
    'Text left',
    'Cart and pole: four numbers for one motor',
    [
      'The pole from A2.9 stands on a cart. One motor pushes the cart. Its state has four numbers: place, tilt and both speeds.',
      'The entry 23.5 says: a tilt makes the tilt grow. Alone, the pole doubles its tilt every **0.14 s**.',
      '−2 in the last column: a push to the right tilts the pole to the left.',
      'One force has to look after four numbers. Which starts it can save is shown in A6.G6.',
    ],
    `CART AND POLE
x place of the cart, theta tilt of the pole to the right, M = 1 kg, m = 0.2 kg at l = 0.5 m, no friction, linear at the top.
23.54 = (M + m) g / (M l); −1.96 = −m g / M; 1/M = 1; −1/(M l) = −2.
Eigenvalues: 0, 0, +4.85 and −4.85 per second. ln 2 / 4.85 = 0.143 s.
In one second without control a tilt grows by a factor of 64 (e^4.85 / 2) from rest.
By chance the arm with 1 kg straight up has the same rate, 4.85 per second.`,
  );
  await D.fit(s, A + 'A6_G1_cart.png', 5.7, 1.3, 7.03, 2.95, 'A cart of 1 kg with a pole: a mass of 0.2 kg on a light rod of 0.5 m. x is the place of the cart, theta the tilt, u the force');
  H.formula(s, E + 'cart', '', 5.7, 4.4, 7.03, 1.95, { fs: 19 });

  // ──────────────── G2
  // FIGURE A6_G2_pole_map.png | A6/A6_deeper_pictures.py poles
  s = D.deep(
    'A6.G2',
    'Text left',
    'Poles: one point tells how a motion ends',
    [
      'Here you get the numbers that decide between “calms down” and “grows”.',
      'A linear machine moves as a sum of simple motions. Each belongs to one or two **poles**: here the eigenvalues of its closed-loop matrix.',
      'The **real part** says how fast it fades. Left of zero it dies out, right of zero it grows.',
      'The **imaginary part** says how fast it swings.',
      'All poles left: stable. One pole right is enough to fall.',
    ],
    `POLES
s = sigma + i omega. The motion of such a pair is e^(sigma t) (a cos(omega t) + b sin(omega t)); a and b come from the start. This is the case in which all poles are different. If a pole is there twice, factors such as t can appear as well: x'' + 2 x' + x = 0 from x = 1 at rest gives (1 + t) e^(−t). Left of zero this also dies out, because e^(sigma t) wins against every power of t. A pole that is there twice ON the axis can grow.
Halving time (single pole)  0.69/|sigma|, swings per second omega / (2 pi).
Example with 1 kg, strength 1, fresh data: −3.61 ± 5.59 i and −2.97. So it swings 0.89 times per second, and each second the swing shrinks to e^−3.61 = 2.7%.
James Clerk Maxwell asked in 1868 for the condition that all these real parts are negative, for the governors of machines. It is one of the first texts about feedback.
"Poles" here are all eigenvalues of the closed loop, arm plus controller. A transfer function from one input to one output shows only those that this input moves and this output sees (A6.G4). For our three arms these are all three. In general a hidden one can still grow, so look at the eigenvalues.`,
  );
  await H.fig(s, A + 'A6_G2_pole_map.png', 'A plane with small curves: left of the vertical axis motions die out, the faster the further left; right of it they grow; further up they swing faster', {
    key: 'Left calms down, right grows, up swings.',
    src: `The question about the real parts: ${D.cite('maxwell1868')}.`,
  });

  // FIGURE A6_G2_poles_arm.png | A6/A6_deeper_pictures.py poles
  s = D.deep(
    'A6.G2',
    'Text left',
    'The poles of our three arms',
    [
      'Each arm has three poles. Turning the strength up moves them along the dotted curves.',
      'With **strength 1** the empty hand has a fast pole at −15 and two slow ones that hardly swing.',
      'With 1 kg the pair stands at −3.6 ± 5.6i: it swings.',
      'With **strength 0.1** the heavy arm has crossed the line: the sum alone makes it swing.',
      'Here the data are fresh. Then no strength is too large. Only **delay** brings the poles back to the right.',
    ],
    `THREE ARMS
Roots of J s³ + (k Kd + b) s² + k Kp s + k Ki = 0.
Strength 1: empty −15.4, −4.42 ± 0.89 i; 0.5 kg −5.52 ± 5.06 i, −3.30; 1 kg −3.61 ± 5.59 i, −2.97.
Strength 0.1 with 1 kg: +0.23 ± 2.71 i, grows. The condition of Routh for this polynomial: (k Kd + b) Kp > J Ki. So a weak strength needs a smaller Ki. With 1 kg the smallest strength is 0.17.
The slowest pole decides about the end: about −3 to −4.4 per second for all three. This slow creep belongs to the sum.
"No strength is too large" holds for this model: no delay, no limit of the motor, a stiff arm. With delay the equation has infinitely many poles (A6.G7).`,
  );
  await H.fig(s, A + 'A6_G2_poles_arm.png', 'Poles of the three arms for strengths from 0.05 to 3. At strength 1 all are left of the axis; for small strengths a pair moves into the right half', { keyH: 0 });
  H.formula(s, E + 'char', '', 5.7, 5.2, 7.03, 0.85, { fs: 20 });
  D.txt(s, 'J: inertia with the load. k: strength of all corrections. b: friction.', { x: 5.75, y: 6.15, w: 6.9, h: 0.4, fontSize: 15, color: X.G });

  s = D.deep(
    'A6.G2',
    'Text left',
    'The loop time of A2, calculated',
    [
      'A program with loop time T changes its torque only at certain moments. Between them the arm moves alone.',
      'So we calculate how one look leads to the next: a matrix Φ. Its state is angle, speed **and the angle of the last look**.',
      'The size of all its eigenvalues λ must be **below 1**. Then every motion dies out in the end.',
      'The curve crosses 1 at **59.6 ms**. This is the limit that A2.5 found by trying.',
      'It is lowest at 38 ms. That is no advice: little margin is left there.',
    ],
    `THE LIMIT OF A2
Arm of A2 without a load, P 20, D 3, weight known, no sum. The speed is calculated from two neighbouring measurements, so the last angle belongs to the state: three numbers, three eigenvalues. A and B are the 2 x 2 matrix and the column of A6.G1 for angle and speed. e^(AT) says what the arm does in one step, Gamma what a torque does that is held for one step. The last row (1 0 0) copies the angle of now into "angle of the last look". The torque does not touch this row, so there is a zero under Gamma. The controller is u = −(Kp + Kd/T, 0, −Kd/T) x; its minus sign gives the minus in Phi.
Below 1 does not mean that the error gets smaller in EVERY step: it may grow for some steps first. Above 1 at least one part grows from step to step.
Largest |lambda|: 2 ms 0.975, 20 ms 0.845, 38 ms 0.759, 50 ms 0.896, 60 ms 1.004, 80 ms 1.206.
Small T: lambda is close to 1 because each step is short, not because it is slow. Compare |lambda|^(1/T) for the speed.
Our simulation of the same arm: at 56 ms a swing of 0.25 degrees is left after 6 s, at 58 ms 1.7, at 60 ms 12.
A steady delay of 55 ms has about the same limit as this loop time of 60 ms (A6.G8).`,
  );
  chart(s, J2.loop_time.map((v) => v[0]), [['largest eigenvalue', J2.loop_time.map((v) => v[1]), 't'], ['limit', J2.loop_time.map(() => 1), 'a']], {
    h: 3.9, title: 'Largest |λ| of the arm of A2', lo: 0.6, hi: 1.6, unit: 0.2, x0: 0, x1: 120, xu: 20, xf: '0', fmt: '0.0', xt: 'Loop time (ms)', alt: 'The largest eigenvalue falls from 0.98 at 2 milliseconds to 0.76 at 38 and then grows; it crosses 1 just below 60 milliseconds',
  });
  H.formula(s, E + 'zoh', '', 5.7, 5.4, 7.03, 0.95, { fs: 17 });

  // ──────────────── G3
  // FIGURE A6_G3_open_loop.png | A6/A6_deeper_pictures.py bode
  s = D.deep(
    'A6.G3',
    'Text left',
    'Margins from two curves',
    [
      'Here you get gain margin and phase margin, and what they miss.',
      'Shake the loop at one frequency and cut it open: how **large** is the answer, and how **late** as an angle? These two curves are the **Bode diagram**.',
      'Danger: an answer of size 1 that is 180° late. Then the correction feeds the swing.',
      'Where the size is 1, **45°** are missing to 180°. Where the angle is 180°, the strength may grow **2.8 times**.',
    ],
    `BODE DIAGRAM OF THE EMPTY HAND
L(s) = k (Kp + Ki/s + Kd s) e^(−s tau) / (J s² + b s), arm horizontal, k = 1, tau = 22 ms: the data are 20 ms old, and the program itself works in steps of 2 ms (half a step for holding, half a step for the difference in D).
Crossover (size 1) at 3.79 Hz = 23.8 rad/s. Phase margin 45.8 degrees = 0.80 rad; divided by 23.8 rad/s: 33.6 ms of extra delay. Margins are rounded down here.
Phase −180 degrees at 10.7 Hz, size 1/2.87 there.
0.5 kg: 2.30 Hz, 47 degrees, 57 ms, 4.8 times. 1 kg: 1.70 Hz, 43 degrees, 70 ms, 6.7 times.
Below 0.5 Hz the phase is beyond −180 degrees as well, because of the sum: the loop also has a LOWER limit of strength, 0.063 for the empty hand and 0.200 with 1 kg (rounded up).
CHOOSING THE CROSSOVER ON PURPOSE: a delay tau costs omega times tau of the phase. If 30 degrees may be spent on 20 ms, the crossover must stay below 0.52 / 0.02 = 26 rad/s = 4.1 Hz.`,
  );
  await H.fig(s, A + 'A6_G3_open_loop.png', 'Bode diagram of the open loop for the empty hand with data 20 milliseconds old: size 1 at 3.8 swings per second with a phase margin of 45 degrees; gain margin 2.8 at 10.7 swings per second', { keyH: 0 });
  H.formula(s, E + 'open', '', 5.7, 5.55, 7.03, 0.95, { fs: 18 });

  // FIGURE A6_G3_distance.png | A6/A6_deeper_pictures.py nyquist
  s = D.deep(
    'A6.G3',
    'Text left',
    'One number: the distance from −1',
    [
      'Draw size and angle together as one curve in the plane. An answer of size 1 that is 180° late is the point **−1**.',
      '**Nyquist** (1932): whether the curve goes around this point decides about stability.',
      'The **shortest distance** counts all changes, not only pure delay or pure strength. With strength 1 it is 0.57. With 2.5 it is 0.10.',
      'One divided by it is the highest point of the sensitivity: here 1.74.',
    ],
    `THE DISTANCE FROM −1
|1 + L| is the distance of a point of the curve from −1, and Sens = 1/(1 + L) is the ratio with/without control of A6.4. So the peak of that curve is the inverse of the shortest distance.
Strength 1, 20 ms: empty 0.575 (peak 1.74 at 7.1 Hz), 0.5 kg 0.71 (1.41 at 4.7 Hz), 1 kg 0.72 (1.38 at 2.0 Hz). Distances are rounded down.
Åström and Murray name 0.5 to 0.8 as a usual range for this stability margin.
Why not only the two classical margins? A curve can pass both axes far from −1 and still come close to it in between. Two changes at the same time do exactly this.
Our open loop has no poles in the right half, so "do not encircle −1" is the condition. The picture shows the curve for positive frequencies; the full curve has a mirror half for the negative ones, and Ki/s and the free joint need a small detour around zero. With the arm straight up there is one, and the curve MUST encircle −1 once.`,
  );
  await H.fig(s, A + 'A6_G3_distance.png', 'Nyquist curves of the empty hand: with strength 1 the curve keeps a distance of 0.57 from the point minus one, with strength 2.5 only 0.10', {
    key: 'Ask for the **distance**, not only for two margins.',
    src: cites('nyquist1932', 'astrom2021') + '. Curves: own calculation.',
  });

  s = D.deep(
    'A6.G3',
    'Text left',
    'The law of the waterbed',
    [
      'Draw the logarithm of the sensitivity over a **linear** frequency axis. Below zero the loop helps, above zero it hurts.',
      '**Bode’s integral:** if the loop is stable and the open loop is not unstable, both areas are **equal**.',
      'Counted up to 16 kHz: strength 1 gives 51 and 51, strength 3 gives 136 and 136.',
      'If the open loop is unstable, the area above is **larger**, and the more so the faster it runs away.',
    ],
    `BODE'S INTEGRAL
0.5 kg, data 20 ms old. Areas in rad/s, counted up to 100,000 rad/s (16 kHz): strength 1: 50.8 above, 50.7 below; strength 3: 136.0 and 136.0.
The two areas have no final size: with D in the loop and a delay the curve goes on wiggling around zero, and both areas grow slowly with the upper end (up to 10,000 rad/s: 40.6 and 105; up to a million: 61 and 167). Both grow by k Kd / (J pi) times ln 10 for every factor of ten: 10.2 at strength 1 and 30.5 at strength 3. What the law says here is that their DIFFERENCE goes to zero. The model means little at such frequencies; there the real arm bends.
CONDITIONS: the closed loop is stable. The usual textbook version also asks that s L(s) goes to zero for large s. OUR LOOP DOES NOT FULFIL THIS: with an ideal D the size of s L goes to k Kd / J = 13.9 at strength 1 and 41.6 at strength 3. Without delay the difference would then not be zero. With delay the answer turns round and round, exp(−i omega tau), and positive and negative parts cancel, as in the integral of sin(x)/x. So the signed integral still converges to zero, but only when it is counted from 0 upwards. We checked this numerically: difference 0.02 at 100,000 rad/s. A real D has a filter; then the textbook condition holds.
p_j: poles of the open loop in the right half. For a stick with rate r the right side is pi times r.
Since no real loop works above some frequency, the area above zero must be spent below it: a high hill if there is little room. Stein's lecture (2003) shows the accident of an aircraft and the meltdown of Chernobyl in this light.`,
  );
  chart(s, J.S_f, [['strength 1', J.S_ln[0], 'a'], ['strength 3', J.S_ln[1], 't']], {
    h: 3.9, title: 'ln of (angle with ÷ angle without control), 0.5 kg', lo: -4, hi: 2, unit: 1, x0: 0, x1: 25, xu: 5, xf: '0', fmt: '0', xt: 'Frequency (Hz), linear', alt: 'The logarithm of the sensitivity for strength 1 and 3: both curves are below zero at low and above zero at high frequencies; the areas are equal',
  });
  H.formula(s, E + 'integral', '', 5.7, 5.3, 7.03, 0.95, { fs: 20 });
  src(s, cites('stein2003', 'astrom2021') + '. Curves: own calculation.');

  // ──────────────── G4
  // FIGURE A6_G4_two_poles.png | A6/A6_deeper_pictures.py two
  s = D.deep(
    'A6.G4',
    'Text left',
    'Can the motor reach every state?',
    [
      'Here you get two tests to do before you design a controller.',
      '**Controllable:** the motor can bring the machine from every state to every other one. The test: the matrix C has full rank.',
      'Two poles of the **same** length on one cart: each push moves both equally. If they lean against each other, no push can bring both upright.',
      'With 0.50 m and 0.49 m the test says yes. But catching them from 1° within a second needs **66 m/s²** on average (root mean square).',
    ],
    `CONTROLLABILITY
Two light poles with a mass at the top, the acceleration a of the cart is the input: theta'' = (g theta − a) / l.
Equal lengths: the difference theta1 − theta2 has the equation d'' = (g/l) d, without a. Rank 2 of 4.
Effort: the smallest root mean square of a over one second that brings both poles from +1 and −1 degree to rest. 0.50 and 0.49 m: 65.6 m/s²; 0.45 m: 12.1; 0.40 m: 5.5; 0.25 m: 1.5 m/s².
So the rank is a yes or no, and the more useful question is "how expensive". The Gramian answers it.
The cart with ONE pole has rank 4: one motor is enough for four numbers.`,
  );
  await H.fig(s, A + 'A6_G4_two_poles.png', 'A cart with two poles of equal length that lean against each other: rank 2 of 4. A cart with poles of 0.5 and 0.25 metres: rank 4 of 4', { keyH: 0 });
  H.formula(s, E + 'ctrb', '', 5.7, 4.75, 7.03, 0.8, { fs: 20 });
  H.formula(s, E + 'twop', '', 5.7, 5.7, 7.03, 0.95, { fs: 20 });

  s = D.deep(
    'A6.G4',
    'Title only',
    'Can the sensor see every state?',
    null,
    `OBSERVABILITY
C says what the sensor measures. The matrix O stacks C, CA, CA², CA³.
Only the tilt: rank 2 of 4. The place of the cart does not act on the tilt, so no clever filter can find it. The pole stays up, and the cart drifts away.
Only the place of the cart: rank 4 of 4. The pole pushes the cart back when it leans, and a model can calculate the tilt from this motion. It is possible on paper, but sensitive: the force of the pole on the cart is small.
Only the angle of our arm: rank 2 of 2. The speed follows from the change of the angle.
Kalman introduced both words around 1960 and showed that they are two sides of the same calculation; the paper of 1963 describes the parts of a machine that can be reached and seen.
In filters (C3.3) the same question decides whether an error can be found at all.`,
  );
  gain(s, 'The same test for sensors: can the program find out all numbers of the state from what it measures?');
  D.table(
    s,
    [
      ['Machine and sensor', 'Rank', 'What it means'],
      ['Our arm, angle only', '[[k|2 of 2]]', 'The speed follows from the change of the angle'],
      ['Cart and pole, only the place of the cart', '[[k|4 of 4]]', 'The leaning pole pushes the cart. A model can find the tilt'],
      ['Cart and pole, only the tilt', '[[a|2 of 4]]', 'Nobody can tell where the cart is. The pole stays up, the cart drifts away'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [4.7, 1.7, 5.73], fs: 18, rowH: [0.5, 0.6, 0.6, 0.85] },
  );
  H.formula(s, E + 'obsv', '**Observable** if O has full rank. C is the row that says what the sensor measures.', 0.6, 4.65, 12.13, 1.65, { fs: 20, split: 5.6, size: 18 });
  src(s, D.cite('kalman1963') + '. Ranks: own calculation.', 0.6, 6.45);

  // ──────────────── G5
  s = D.deep(
    'A6.G5',
    'Title only',
    'An energy that can only fall',
    null,
    `LYAPUNOV
Idea of Alexander Lyapunov (1892): you need not solve the equation of motion. Find a number V that is zero at the target, positive around it, and never grows along a motion.
For our arm P behaves like a spring, so take kinetic energy plus the work of "spring and weight": V is the energy of slide 15.
WITH THE LIMIT OF THE MOTOR: sat(x) cuts x at ±7 Nm. w = Kp (q* − q) + W cos q is what the program asks for without the brake (W is the weight torque at the horizontal, 7.65 Nm). U is the work of the CUT torque against the weight. Then dV/dt = q̇ [sat(w − Kd q̇) − sat(w)] − b q̇². sat never decreases, so the first part is ≤ 0 for each sign of q̇.
It is zero only when the arm stands still. Standing still for good is possible only at the target, on the rim (23.8 degrees) or in the valley behind it (−23.8 degrees), where motor and weight are equal again. This is the theorem of Krasovski and LaSalle.
THE PROOF HOLDS FOR: continuous control, fresh data, a known weight and no I. We also checked it along 42,411 simulated motions: no step raised V.
EASIER TO READ than Lyapunov's own text: the book of Åström and Murray, chapter 5, and Tedrake's Underactuated Robotics.
Takegaki and Arimoto (1981) used this idea for robot arms with many joints.`,
  );
  gain(s, 'Here you get a proof that covers all motions at once, also those at the limit of the motor.');
  H.formula(s, E + 'V', '**V:** motion plus the landscape that motor and weight build', 0.6, 1.75, 12.13, 1.15, { fs: 18, split: 8.4, size: 16 });
  H.formula(s, E + 'Vdot', '**V only falls:** the brake never adds energy', 0.6, 3.05, 12.13, 1.0, { fs: 20, split: 7.4, size: 17 });
  H.rows(
    s,
    [
      ['V is zero', 'at the target, and larger everywhere around it.', X.T],
      ['V falls', 'while the arm moves, whether the motor is at its limit or not. **sat** cuts the torque at 7 Nm.', X.A],
      ['So it ends', 'where it can stand still: at the target, on the rim, or in the valley behind the rim.', X.S],
    ],
    0.6, 4.3, 12.13, 0.6, 0.1, 2.2, { f1: 19, f2: 18 },
  );
  src(s, cites('lyapunov1992', 'lasalle1960', 'takegaki1981') + '. W: weight torque, q*: target, s: angle under the integral.', 0.6, 6.45);

  // FIGURE A6_G5_bowl_with_rim.png | A6/A6_deeper_pictures.py rim
  s = D.deep(
    'A6.G5',
    'Text left',
    'A bowl with a rim',
    [
      'This is the landscape U for 1 kg, a target of 45° and a motor of 7 Nm.',
      'The bowl around the target has a **rim at 24°**. Behind it the ground goes down again: there the weight wins. This is the point of no return.',
      'The rim is 0.21 joules high. In this model an arm that starts **inside** the bowl with less energy than that cannot get over it.',
      'A stronger motor raises the rim: 6 Nm 0.02 J, 7 Nm 0.21 J, 7.5 Nm 0.41 J.',
    ],
    `THE RIM
U(q) for Kp = 20, sat at 7 Nm, W = 7.65 Nm. Rim at 23.8 degrees, 0.217 J above the target. The safe set is the connected part around the target in which V is below 0.217 J. Behind the rim U is low again, but that valley does not belong to it. From rest safe between 23.9 and 53.4 degrees (on the other side the same height). At the target safe with less than 1.19 rad/s = 68 degrees per second: ½ x 0.3044 x 1.195² = 0.217 J.
6 Nm: rim at 38.4 degrees, 0.026 J. 7.5 Nm: 11.5 degrees, 0.413 J. (All rounded to the safe side.) From 7.65 Nm on there is no rim on this side.
The number is useful for a designer: "energy that a push may bring in". The push of 10 N for 0.1 s acts at a right angle to the arm, so it brings the same speed at every angle: 4.2 Nm x 0.1 s / 0.304 = 1.38 rad/s or 79 degrees per second, if nothing else acts. In the simulation the controller already works against it, and 56 degrees per second are left at the end of the push.`,
  );
  await H.fig(s, A + 'A6_G5_bowl_with_rim.png', 'Energy over the angle: a bowl around the target at 45 degrees, a rim at 24 degrees and a deeper valley beyond it', {
    key: 'The height of the rim is the **energy a push may bring in**.',
  });

  // FIGURE A6_G5_safe_and_true.png | A6/A6_deeper_pictures.py safe
  s = D.deep(
    'A6.G5',
    'Text left',
    'Guaranteed is smaller than possible',
    [
      'Dark green: below the rim. The energy **guarantees** that these starts come back, for the model.',
      'Light green: they come back in the simulation as well, but this proof does not cover them.',
      'The guarantee covers 4% of this map, the simulation finds 76%.',
      'So a proof is careful. If it says no, the arm may still be fine.',
      'Computers can search for better functions V, also for controllers that are neural networks.',
    ],
    `GUARANTEED AND POSSIBLE
The picture shows 12,221 starts (0 to 100 degrees, up to 300 degrees per second), 1 kg, 45 degrees, 7 Nm, P 20, D 3, weight known, fresh data. Inside the safe set (4.0% of the picture) all starts come back; altogether 75.6%. In our full calculation (42,411 starts, −90 to 120 degrees and up to 500 degrees per second) it is 1.2% and 80%. So the percentages belong to the frame of the map; the picture says more.
From rest: guaranteed 23.9 to 53.4 degrees; in the simulation it comes back from 24.0 to 85.0 degrees (directly).
Why so small? V counts energy and does not ask for the direction: a speed towards the target is counted as danger.
Better: quadratic functions with a cross term, sums of squares, or a V found by a solver. Dai and co-authors (2021) train a network controller together with a network V and let a solver check the conditions, for example for a pendulum and a small quadrotor in simulation.
With the sum I and with delay this simple V is not enough any more.`,
  );
  await H.fig(s, A + 'A6_G5_safe_and_true.png', 'Map of start angle and start speed: a small dark green area around the target is guaranteed by the energy, a much larger light green area comes back in the simulation', {
    key: 'A proof says “surely yes” or “I do not know”.',
    src: `Learned controllers with a checked V: ${D.cite('dai2021')}. Map: own calculation.`,
  });

  // ──────────────── G6
  s = D.deep(
    'A6.G6',
    'Title only',
    'Gains from a price list: LQR',
    null,
    `LQR
Linear quadratic regulator. Q and R are prices: Q for each number of the state that is away from its target, R for the force. The computer finds the K with the smallest total bill. X solves the Riccati equation (are). In Python: scipy.linalg.solve_continuous_are.
A2.9 shows it for the cart and pole. Here are the two price lists behind the maps of the next slide.
Gentle: Q = diag(1, 10, 1, 1), R = 10. Hurried: Q = diag(100, 10, 1, 1), R = 0.1.
K gentle = −0.32, −27.64, −1.06, −5.78. K hurried = −31.62, −96.43, −23.58, −21.44 (place, tilt, speed, turning speed).
Start with 3 degrees of tilt: the gentle one drives 0.21 m with at most 1.4 N, the hurried one 0.05 m with 5.0 N. A2.9 starts with 12 degrees, four times as much: about 0.9 m and 6 N, 0.2 m and 20 N (the limit). Same controllers, other start.
OUR ARM: "one unit of cost" for 5 degrees, 1 rad/s or 2 Nm gives P = 22.9 for every load and D = 3.0, 3.6, 4.1. So A2's gains of 20 and 3 are close to such a price list.
POLE PLACEMENT is the other way: you choose the poles and solve for K. It says nothing about the price.
"Best" here means: for this list, for the linear model, without limits. C7 goes on from here.`,
  );
  gain(s, 'Here you get the gains of A2.9 from two price lists, and what such a controller promises.');
  H.formula(s, E + 'cost', '', 0.6, 1.75, 12.13, 0.95, { fs: 21 });
  H.formula(s, E + 'are', '**X** comes from this equation. A program solves it.', 0.6, 2.85, 12.13, 0.8, { fs: 20, split: 7.2, size: 17 });
  D.table(
    s,
    [
      ['Price list for the cart', 'Start 3° tilted: way of the cart', 'Largest force', 'Starts that are caught'],
      ['[[s|Force is expensive]]', '0.21 m', '1.4 N', '18%'],
      ['[[a|Force is cheap]]', '0.05 m', '5.0 N', '41%'],
    ],
    { x: 0.6, y: 3.95, w: 12.13, colW: [3.6, 3.7, 2.2, 2.63], fs: 18, rowH: [0.5, 0.55, 0.55] },
  );
  wide(s, 'The same recipe for our arm, with prices for 5°, 1 rad/s and 2 Nm: P = 22.9 and D = 3.0, 3.6, 4.1 for the three loads. Close to 20 and 3.', 5.75, 0.85, 17);
  src(s, D.cite('kalman1960control') + '. Numbers: own calculation.', 0.6, 6.65, 7);

  // FIGURE A6_G6_caught.png | A6/A6_deeper_pictures.py caught
  s = D.deep(
    'A6.G6',
    'Text left',
    'Which starts does it catch?',
    [
      'The recipe knows no limits. The real cart has 20 N and 1.2 m of rail on each side.',
      'So we simulate. Green starts end upright, with the cart on the rail.',
      'From rest the gentle one catches **16°**, the hurried one **34°**. The gentle one runs out of rail.',
      'With 5 m of rail it is the other way round: 47° and 35°. **The map belongs to controller, motor and room together.**',
    ],
    `WHICH STARTS?
True equations of cart and pole, 5 s, ±70 degrees and ±6 rad/s, cart at rest in the middle.
Gentle 18.1% of the starts, from rest up to 16.1 degrees. Hurried 41.2%, up to 34.9 degrees.
40 N instead of 20 N: 16.2 and 42.3 degrees. Rail 0.6 m to each side: 8.4 and 25.8 degrees. Rail 5 m: 47.2 and 35.0 degrees.
So the gentle one is limited by the rail and the hurried one by the force.
Diagonal shape: a pole that leans to the right but swings to the left comes back almost by itself.
An older version of this picture gave a rail of 1.2 m. It is 1.2 m to EACH side.`,
  );
  await H.fig(s, A + 'A6_G6_caught.png', 'Two maps of tilt and turning speed at the start. With expensive force 18 percent of the starts are caught, with cheap force 41 percent', {
    key: '“Optimal” means: cheapest for this list. It says nothing about the size of the green area.',
    src: 'Own simulation, 20 N, 1.2 m of rail to each side.',
  });

  s = D.deep(
    'A6.G6',
    'Text left',
    'What LQR guarantees, and when the guarantee is gone',
    [
      'With **all states measured** the curve stays at least 1 away from −1. So the phase margin is at least 60°, and the strength may fall to just above one half or grow without limit. This holds for the linear model.',
      'If a filter has to **estimate** the state, the guarantee is gone. Doyle’s summary (1978) is: “There are none.”',
    ],
    `GUARANTEES
The inequality |1 + L| ≥ 1 holds for the linear model with one input, all states measured without delay, R > 0 and Q ≥ 0 (and every growing motion must cost something), at all frequencies except 0, where the open loop of the cart is infinite. With several inputs it needs diagonal prices R (Safonov and Athans 1977).
Phase margin at least 60 degrees: a point at distance ≥ 1 from −1 on the unit circle. Gain from just above ½ to infinity, one change at a time.
Our cart: smallest distance 1.0 in both cases, phase margins 60.1 and 64.5 degrees, crossover at 9.31 and 18.64 rad/s, so the loop is stable below 112.7 and 60.4 ms of delay. The table rounds down, because at 61 ms the second loop is already unstable: a swing of 3 Hz grows by 14% per second.
A margin in degrees is no margin in milliseconds: divide by the crossover.
Doyle, "Guaranteed margins for LQG regulators", 1978. Abstract: "There are none." With an estimator in the loop you have to check the margins yourself.
Neither guarantee says anything about the limit of the motor.`,
  );
  H.formula(s, E + 'circle', '', 5.7, 1.35, 7.03, 0.95, { fs: 22 });
  D.table(
    s,
    [
      ['Cart and pole', 'Force expensive', 'Force cheap'],
      ['Shortest distance from −1', '1.0', '1.0'],
      ['Phase margin', '60°', '64°'],
      ['Crossover', '9.3 rad/s', '18.6 rad/s'],
      ['Delay it can bear', '[[k|112 ms]]', '[[a|60 ms]]'],
    ],
    { x: 5.7, y: 2.55, w: 7.03, colW: [3.03, 2.1, 1.9], fs: 17, rowH: 0.5 },
  );
  key(s, 'After you add a filter or an observer, **calculate the margins again**.', 5.35, 0.85);
  src(s, cites('safonov1977', 'doyle1978') + '. Numbers: own calculation.', 5.7, 6.35, 7.03);

  // ──────────────── G7
  s = D.deep(
    'A6.G7',
    'Title only',
    'How old may the data be? A formula',
    null,
    `THE DELAY FORMULA
P and D on an inertia J, without friction and without the sum: L = (Kp + Kd s) e^(−s tau) / (J s²). Size 1 at the frequency omega of the formula. The angle that D gives there, arctan(Kd omega / Kp), is the phase margin without delay. Delay uses up omega times tau.
For our three arms: omega = 24.3, 15.2 and 11.4 rad/s; 53.6, 76.2 and 91.3 ms. All numbers of the table are rounded DOWN: they are the largest delays that are allowed.
With friction and the sum (linear model, continuous control): 55.6, 79.1 and 92.4 ms at strength 1; 88, 102, 96 at 0.5; 30, 48, 62 at 2; 21, 34, 45 at 3.
Our program works in steps of 2 ms. Its own matrix (with all steps of the delay in it) is stable up to 52, 76 and 90 ms at strength 1, and unstable one step later. In our test, where the arm must also be calm in time: 48, 68, 76 ms. All of this is calculated, for small swings; Webots: slide 30.
READ IT BACKWARDS: large Kd at fixed Kp: omega about Kd/J and the angle goes to 90 degrees: tau comes close to 1.57 J / Kd and never reaches it. For the empty hand this is 67 ms. So D alone sets the limit, and a light arm (small J) allows less delay.
At strength 0.5 the heavy arm no longer has the largest number: with little strength the sum becomes the problem.`,
  );
  gain(s, 'Here you get the limits of A6.3 with a pocket calculator, and what happens when the arm itself is unstable.');
  H.formula(s, E + 'taumax', '', 0.6, 1.75, 12.13, 1.25, { fs: 22 });
  D.table(
    s,
    [
      ['Oldest data in ms', 'Empty hand', '0.5 kg', '1 kg'],
      ['The formula (P and D, strength 1)', '53', '76', '91'],
      ['With friction and the sum: strength 0.5', '88', '102', '96'],
      ['Strength 1', '55', '79', '92'],
      ['Strength 2', '30', '48', '62'],
      ['Strength 3', '21', '34', '45'],
    ],
    { x: 0.6, y: 3.25, w: 12.13, colW: [6.13, 2.0, 2.0, 2.0], fs: 17, rowH: 0.42 },
  );
  wide(s, 'The limit of the formula is always below 1.6 · J ÷ D. **A light arm and a strong brake need the freshest data.**', 5.95, 0.75, 17);

  s = D.deep(
    'A6.G7',
    'Text left',
    'The shortest stick that you can balance',
    [
      'The tilt of a stick grows at the rate r. It doubles every 0.69 ÷ r seconds.',
      'With P and D alone the delay must be shorter than **√2 ÷ r**. No choice of gains can do better.',
      'Experts have about 0.23 s. This gives at least **39 cm**. The shortest stick that they balanced for four minutes had 32 cm.',
      'So they do more than P and D. The authors suggest a prediction.',
    ],
    `THE SHORTEST STICK
theta'' = r² theta − a, r² = 1.5 g / l for a thin uniform stick; a is the acceleration of the hand, scaled. a = P theta + D theta', both tau late.
A search over all P and D gave tau r < 1.381 on our grid, below the limit √2 = 1.414 that Insperger and Milton state for this case (l > ¾ g tau²).
Values of √2 / r: pencil 18 cm 156 ms, ruler 30 cm 201, stick 1 m 368, broom 1.4 m 436, our arm straight up without a load 269 ms (its friction is left out; with it the arm doubles in 0.14 s).
In doublings: the largest delay is √2 / 0.69 = 2.04 doubling times. In practice you need far less, because near the limit there is no margin.
Experts, seated: delay 0.23 s, shortest stick 0.32 m for 240 s (Milton et al. 2016).
The conclusion about prediction is theirs; other explanations, such as controlling acceleration as well, are discussed in the literature.`,
  );
  H.formula(s, E + 'unstable', '', 5.7, 1.35, 7.03, 1.05, { fs: 19 });
  D.table(
    s,
    [
      ['Upright, no friction', 'Doubles in', 'P and D bear less than'],
      ['Pencil, 18 cm', '77 ms', '156 ms'],
      ['Ruler, 30 cm', '99 ms', '201 ms'],
      ['Our arm, empty', '132 ms', '269 ms'],
      ['Stick, 1 m', '181 ms', '368 ms'],
      ['Broom, 1.4 m', '214 ms', '436 ms'],
    ],
    { x: 5.7, y: 2.65, w: 7.03, colW: [2.9, 1.7, 2.43], fs: 17, rowH: 0.46 },
  );
  key(s, 'About **two doubling times** is the end. Plan with much less.', 5.6, 0.75);
  src(s, cites('insperger2017', 'milton2016') + '. Table: own calculation.', 5.7, 6.45, 7.03);

  s = D.deep(
    'A6.G7',
    'Text left',
    'How wrong may the model be?',
    [
      'Bending, the current in the motor, a loose screw: our model leaves them out. Call the relative error Δ.',
      '**Small gain:** if the loop with the model is stable, **Δ itself is stable**, and |Δ| stays below the curve at every frequency, then the true loop is stable.',
      'At 10 Hz the model may be wrong by 3.5 times with strength 1, but only by **51%** with strength 3.',
      'High frequencies are where we know least. So a strong controller needs a good model of the fast parts.',
    ],
    `SMALL GAIN
True arm = model times (1 + Delta).
THREE CONDITIONS, all needed: the loop with the model itself (Delta = 0) is stable inside, with every signal; Delta is stable and proper (it does not grow without limit at high frequencies); the largest value of |Delta(i omega) T(i omega)| over all omega is below 1, T = L/(1+L).
WHY DELTA MUST BE STABLE: take L = 1/(s+1) and Delta = 1/(s−1). Then |Delta T| is at most 1/2, but the true loop has the equation s² + s − 1 = 0, with a pole at +0.62. It runs away.
The chart shows 1/|T| for 0.5 kg and 20 ms.
Strength 1: 2 Hz 0.73, 5 Hz 1.59, 10 Hz 3.5. Strength 3: 0.82, 0.63, 0.51. Largest |T|: 1.50 and 2.38, so at the worst frequency 66% and 42%.
Example: a bending arm has a sharp resonance where the true answer is many times larger than in the model. If it lies at 8 Hz, strength 3 is dangerous, strength 1 may be fine.
The test is careful: it covers the worst Delta with every phase. It can say "not guaranteed" for an arm that works.
This is the start of robust control (H-infinity). Uncertain loads are better described as changes of J, because there we know more than the size of the error: the maps of A6.3 do this.`,
  );
  const nT = J.T_f.filter((f) => f <= 12).length;
  chart(s, J.T_f.slice(0, nT), [['strength 1', J.T_allow[0].slice(0, nT), 'a'], ['strength 3', J.T_allow[1].slice(0, nT), 't']], {
    h: 3.9, title: 'Error of the model that is allowed (1 = 100%), 0.5 kg', lo: 0, hi: 5, unit: 1, x0: 0, x1: 12, xu: 2, xf: '0', fmt: '0', xt: 'Frequency (Hz)', alt: 'The allowed relative error of the model over the frequency: with strength 1 it grows from 0.7 to about 4, with strength 3 it stays between 0.4 and 1',
  });
  H.formula(s, E + 'gain', '', 5.7, 5.35, 7.03, 0.95, { fs: 20 });

  // ──────────────── G8
  s = D.deep(
    'A6.G8',
    'Title only',
    'Loop time or steady delay: what counts more?',
    null,
    `LOOP TIME AND DELAY
P 20, I 40, D 3, strength 1. "Loop time": the program looks and changes the torque only every T, no other delay, limit from the eigenvalues of the step matrix. "Steady delay": continuous control with data tau old, limit from the same model with steps of 0.5 ms.
Rounded down: empty 60.4 and 55.6 ms; 0.5 kg 86.1 and 79.1; 1 kg 105.1 and 92.4 ms. (Without the sum the empty hand has 59.6 ms, A6.G2.)
WHY ALMOST EQUAL: holding the torque costs half a step on average. The speed from two measurements belongs to the middle between them: another half step, but only for D. Together a little less than one whole step.
If the speed is measured directly, holding costs only half a step.
RULE FOR A BUDGET: age of the data = sensor + filter + cable + one loop time (half for holding, half for the difference) + motor.
Many books demand 20 to 40 samples in one swing of the crossover. For our empty hand: 3.8 Hz, so 76 to 152 per second or a step of 7 to 13 ms. Our exercise uses 2 ms.
Aliasing (A3.3): shaking faster than half the sampling rate appears as a slow motion that is not there.`,
  );
  gain(s, 'Here you get the exchange rate between a slow program and an old measurement.');
  D.table(
    s,
    [
      ['Limit in ms (strength 1)', 'Empty hand', '0.5 kg', '1 kg'],
      ['Program looks only every T, fresh data', '60.4', '86.1', '105.1'],
      ['Program looks all the time, data τ old', '55.6', '79.1', '92.4'],
    ],
    { x: 0.6, y: 1.85, w: 12.13, colW: [6.13, 2.0, 2.0, 2.0], fs: 19, rowH: [0.55, 0.62, 0.62] },
  );
  H.rows(
    s,
    [
      ['Half a step', 'because the torque is **held** until the next look.', X.A],
      ['Another half', 'for D, because a speed from two looks belongs to the **middle** between them.', X.T],
      ['Together', 'a loop time of T acts almost like data that are T old.', X.INK],
    ],
    0.6, 3.95, 12.13, 0.6, 0.1, 2.5, { f1: 19, f2: 18 },
  );
  wide(s, 'Age of the data = sensor + filter + cable + **one loop time** + motor. Write this sum down for your robot.', 6.05, 0.75, 18);

  s = D.deep(
    'A6.G8',
    'Text left',
    'At the limit the loop is open',
    [
      'When the motor gives all it has, the angle no longer changes the torque. **The loop is cut.** Two machines run alone.',
      '**The arm:** from rest, the motor at its limit can bring it to the target only from above 24°.',
      '**The sum:** alone it grows as long as an error is left. This is windup.',
      'If the sum stops at the limit, the controller rests, too.',
    ],
    `WINDUP AS A QUESTION OF STABILITY
1 kg, 45 degrees, 7 Nm, P 20, I 40, D 3, data 20 ms old, own simulation.
Push of 8 N: past the target 2.3 (stops adding) and 7.1 degrees (goes on adding); within 2 degrees after 0.99 and 1.23 s. 10 N: 2.8 and 26.2 degrees; 1.61 and 2.02 s.
Clamping: the sum stops while the torque is at its limit. Back-calculation: the difference between wanted and possible torque is fed back into the sum; then the controller has a pole of its own in the left half (A2.G16).
General: with the motor at its limit the controller must be stable by itself. PID without anti-windup is not, because its own pole stands at zero.
With 7 Nm the weight is stronger between 23.8 and −23.8 degrees: an arm at rest there first goes down, whatever the controller does. This is why the point of no return belongs to motor and load. A moving arm is another question: friction helps to slow it, and a swing through the bottom could still bring it back, if there is room.
Test each loop once with the motor at its limit, IN THE SIMULATION. With more than 7.65 Nm it is gone.`,
  );
  D.table(
    s,
    [
      ['1 kg, 45°, 7 Nm', 'The sum stops', 'It goes on adding'],
      ['Push of 8 N: past the target', '2.3°', '7.1°'],
      ['stays within 2° after', '0.99 s', '1.23 s'],
      ['Push of 10 N: past the target', '[[k|2.8°]]', '[[a|26.2°]]'],
      ['stays within 2° after', '1.61 s', '2.02 s'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.23, 1.8, 2.0], fs: 17, rowH: 0.55 },
  );
  key(s, 'A controller with memory needs a plan for the time in which **the motor cannot follow**.', 4.6, 0.95);
  src(s, 'Own simulation. Three ways to stop the sum: A2.G16.', 5.7, 5.75, 7.03);

  // ──────────────── G9
  // FIGURE A6_G9_gear_play.png | A6/A6_deeper_pictures.py teeth
  s = D.deep(
    'A6.G9',
    'Text left',
    'Gear play: for a moment nothing pushes',
    [
      'Here you get two reasons why real joints tremble when the calculation says “stable”.',
      '**Play** is the gap between the teeth. While the motor crosses it, no torque reaches the arm.',
      'When the arm holds its hand out, the weight presses the teeth to one side. The gap stays closed.',
      'When it stands **straight up**, nothing presses. The motor hits one side, then the other.',
    ],
    `GEAR PLAY
Two masses: motor (inertia 0.03 kg m² seen at the joint) and arm (0.128), a gap of 1 degree between them, stiff teeth with some damping, sensor at the hand, data 20 ms old, empty hand.
The effect is like an extra delay that depends on the size of the swing: a large swing hardly notices the gap, a small one is lost in it. So a small swing grows, a large one shrinks, and both end in the same steady swing. This is called a limit cycle.
Linear margins do not show it.
Real gears: A4.3. Some gears have almost no play, for example strain-wave gears.
Survey: Nordin and Gutman, 2002.`,
  );
  await H.fig(s, A + 'A6_G9_gear_play.png', 'Left: the arm is held out and its weight presses the teeth to one side. Right: the arm stands straight up, the tooth of the motor is in the middle of the gap and knocks to both sides', {
    key: 'The same joint can be calm in one posture and tremble in another. **Test both.**',
    src: cites('nordin2002'),
  });

  s = D.deep(
    'A6.G9',
    'Text left',
    'A small tremble that never ends',
    [
      'The empty arm stands straight up, strength 2, data 20 ms old. It gets a push.',
      'Without play it calms down. With **1° of play** it goes on trembling by 0.7°. This does not become smaller.',
      'Strength 1.5: 0.45°. Strength 2.5: 1.1°. With the hand held out all are calm.',
      'What helps: less strength, a gear without play, or a light constant load that keeps the teeth together.',
    ],
    `THE STEADY TREMBLE
Peak to peak in the last seconds of an own simulation: it did not get smaller in the simulated time.
Strength 1, 1.5, 2, 2.5 with 1 degree of play: 0.34, 0.45, 0.68, 1.08 degrees after 30 s. Without play all four calm down.
AT STRENGTH 1 BE PATIENT: for 10 to 20 seconds the arm looks calm. Then a slow, small tremble of 0.34 degrees grows by itself. A test of six seconds would have called it calm; ours did at first.
Sensor at the MOTOR instead of the hand: at strength 1 it is calm, but the arm rests 0.5 degrees beside the top, because the program does not see the gap. At strength 2 it trembles as well, by 0.63 degrees. The horizontal hand hangs 0.57 degrees too low at both strengths. So the place of the sensor changes the error, and it does not remove the tremble. Many robots measure on both sides.
Constant load: two motors that work a little against each other, or a spring.`,
  );
  chart(s, J3.play_t, [['1° of play', J3.G9_90_play.map((v) => v - 90), 'a'], ['no play', J3.G9_90_none.map((v) => v - 90), 't']], {
    h: 4.2, title: 'Arm straight up, strength 2: angle beside the top (degrees)', lo: -4, hi: 2, unit: 1, xu: 0.5, xf: '0.0', x0: 0, x1: 3, xt: 'Time (s)', alt: 'After the push the arm without gear play calms down; with one degree of play a steady tremble of 0.7 degrees remains',
  });
  key(s, 'A swing that neither grows nor stops is called a **limit cycle**.', 5.65, 0.85);

  s = D.deep(
    'A6.G9',
    'Text left',
    'Dry friction and the sum: a slow hunt',
    [
      'A joint that **sticks** needs 0.8 Nm to break loose, and 0.5 Nm while it slides.',
      '**Without I** the arm stops 1.3° beside the target. P is too weak to break it loose.',
      '**With I** the sum grows until it breaks loose. It jumps to the other side, and everything starts again.',
      'What helps: stop adding inside a small band, or tell the program about the friction. A2.4 shows the jumping.',
    ],
    `HUNTING
0.5 kg (known), P 20, D 3, I 0 or 40. Without I: rests at 1.30 degrees in this run; anything up to 0.8 / 20 = 2.3 degrees is possible.
With I 40: between −0.45 and +0.48 degrees, five changes of the sign in the last 20 s.
So the average error is zero, but the arm is never quiet. In A6.G5 terms: dry friction gives a whole range of resting places, and I makes each of them temporary.
What helps? A dead band for the sum accepts a small error. Friction compensation adds 0.5 Nm in the direction of the motion (never more than the true friction, otherwise it swings). A small tremble added on purpose (dither) breaks the sticking.
Literature: Armstrong-Hélouvry et al. (1994) for models and remedies, Olsson and Åström (2001) for limit cycles by friction.`,
  );
  const t0 = J3.dry_t.findIndex((v) => v >= 1);
  chart(s, J3.dry_t.slice(t0), [['I = 0', J3.dry_0.slice(t0), 'a'], ['I = 40', J3.dry_40.slice(t0), 's']], {
    h: 4.2, title: 'Angle beside the target (degrees)', lo: -2, hi: 1, unit: 0.5, x0: 0, x1: 40, xu: 5, xf: '0', fmt: '0.0', xt: 'Time (s)', alt: 'Without the sum the arm rests 1.3 degrees beside the target; with the sum it creeps and jumps between minus 0.45 and plus 0.48 degrees',
  });
  key(s, 'A sum and a sticking joint do not come to rest together.', 5.65, 0.75);
  src(s, cites('armstrong1994', 'olsson2001') + '. Curves: own simulation.', 5.7, 6.5, 7.03);

  const out = path.join(__dirname, '../decks/A6_Will_It_Settle_Down.pptx');
  await D.save(out);
  await dashes(out);
})();
