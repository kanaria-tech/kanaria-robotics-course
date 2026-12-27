// Lecture D2, part 1: Learning by trying
// Main part for newcomers, "Go deeper" (D2.G1 to D2.G14) at the end.
// Numbers: D2/D2_part1_numbers.py prints every number of the slides. The measured ones come from the .json files read below.
const fs = require('fs'),
  path = require('path');
const NAME = 'Learning by trying';
const H = require('../lib/head.js')('D2', NAME, 1, 'D2_part1_title_picture.jpg');
const { D, pres, X, A, G, S, md, src, opener, cap, lines, big, box, rows, roadmap, takeaway, cites, formula, fig } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, `D2_part1_${f}.json`), 'utf8'));
const TAB = rd('table_learning'),
  NET = rd('deep_rl_results'),
  CMP = rd('comparisons_and_offline'),
  MOD = rd('world_model_many'),
  DOG = rd('half_dog_results'),
  ELSE = rd('half_dog_other_worlds'),
  DEEP = rd('deeper_numbers'),
  MORE = rd('extra_checks');
const P = 'D2_part1_',
  OWN = 'Measured for this lecture, December 2026.';

// bars with a number at the end of each one
const bar = (s, labels, values, cols, x, y, w, h, title, alt, o = {}) =>
  s.addChart(pres.charts.BAR, [{ name: o.name || 'Value', labels, values }], {
    x,
    y,
    w,
    h,
    barDir: o.dir || 'bar',
    chartColors: cols,
    barGapWidthPct: o.gap || 40,
    ...D.chartFonts,
    catAxisLabelFontSize: o.lf || 15,
    catAxisLabelColor: X.INK,
    catAxisOrientation: o.dir ? 'minMax' : 'maxMin',
    showCatAxisTitle: !!o.xt,
    catAxisTitle: o.xt,
    catAxisTitleFontSize: 13,
    catAxisTitleColor: X.G,
    valAxisHidden: true,
    valAxisMinVal: 0,
    valAxisMaxVal: o.max,
    valGridLine: { style: 'none' },
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || '0',
    dataLabelFontSize: 16,
    dataLabelFontBold: true,
    showLegend: false,
    showTitle: true,
    title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: alt,
    objectName: title,
  });
const pc = (a) => a.map((v) => Math.round(v * 1000) / 10);
const T20 = TAB.base.mean.map((_, i) => i * 2); // one exam after every 20 rounds = 2 minutes
const at = (xs, ys, t) => {
  let i = xs.findIndex((q) => q >= t - 1e-9);
  if (i < 0) return ys[ys.length - 1];
  if (i === 0) return ys[0];
  const f = (t - xs[i - 1]) / (xs[i] - xs[i - 1]);
  return ys[i - 1] + f * (ys[i] - ys[i - 1]);
};
// a card with one key sentence
const key = (s, t, x, y, w, h, fs = 18) => {
  D.card(s, x, y, w, h);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.45, h, fontSize: fs, valign: 'middle', paraSpaceAfter: 4 });
};
// cards next to each other: [head, text, colour]
const cards = (s, list, x, y, w, h, o = {}) => {
  const g = o.gap ?? 0.14,
    W = (w - g * (list.length - 1)) / list.length;
  list.forEach((r, i) => {
    const X0 = x + i * (W + g);
    D.card(s, X0, y, W, h);
    D.txt(s, r[0], { x: X0 + 0.18, y: y + 0.1, w: W - 0.3, h: o.hh || 0.42, fontSize: o.f1 || 18, bold: true, color: r[2] || X.INK, valign: 'middle' });
    D.txt(s, r[1], { x: X0 + 0.18, y: y + 0.1 + (o.hh || 0.42) + 0.04, w: W - 0.3, h: h - (o.hh || 0.42) - 0.22, fontSize: o.f2 || 15, paraSpaceAfter: 4 });
  });
};

(async () => {
  let s;

  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture D2, part 1', 'Rewards, walking robots, networks, imagined worlds', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture is like a photo with a long exposure: one arm at many moments of two seconds. The arm with a weight hangs down. Its motor is too weak to lift the weight. It swings to one side, comes back, and goes up on the other side.

The program contains no line that says "swing first". The arm found this movement by trying, in 1,000 rounds of practice. (The movement is calculated. It is the result of the program that the students get this week.)

Ask: "How did you learn to ride a bicycle?" Collect: somebody showed it, somebody held me, I fell. Part 1 is about trying and falling. Part 2 is about watching somebody.

HOW D2 IS DIVIDED
Part 1, this deck: learning by trying (D2.1), walking (D2.2), networks (D2.6), rewards and old recordings (D2.7), learned models of the world (D2.8).
Part 2: learning by watching (D2.3, D2.4, D2.5) and testing (D2.9). The numbers of the topics are fixed, therefore they jump here.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (D2.G1 to D2.G14) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 270 minutes. Opening 14, D2.1 63, D2.2 43, D2.6 65, D2.7 36, D2.8 23, exercise, take-home sentences and quiz 25. The number in brackets at the top of every note is the time for that slide.

THREE SESSIONS: first the opening, D2.1 and the exercise slides (about 90 minutes; this is all that the exercise needs). Then D2.2 and D2.6 (about 110). Then D2.7, D2.8 and the quiz (about 75).

SHORT VERSION (about 2 hours): opening; from D2.1 everything except "One step of learning as a formula" and "Four ages"; from D2.2 the first two slides, the points, and "Vary what you do not know"; from D2.6 "The table is too small", "A network", "Do more of what worked", "Same arm, three methods" and "Which method"; from D2.7 the three rewards, the boat and the hand; from D2.8 only "How much practice".

ONE EXAMPLE runs through the lecture: a small arm with a weak motor. We use it for the table, the networks, wrong rewards, comparisons, old recordings and learned models. All numbers of this arm were calculated for this lecture, with programs that you can read.

WHAT THEY NEED: angle, torque, a loop in Python. Network, training, gradient and policy are explained in one plain line where they appear first.`,
  );
  roadmap(s, [
    ['D2.1', 'How does a machine learn by trying?', 'State, action, reward, and a table with 2,700 numbers', '63 min', 'B9770E'],
    ['D2.2', 'How does a robot dog learn to walk?', 'Thousands of copies practise in a simulator, then one robot walks', '43 min', X.A],
    ['D2.6', 'What if the table is too small?', 'Networks: DQN, PPO, SAC, and which one for which robot', '65 min', X.T],
    ['D2.7', 'What if you ask for the wrong thing?', 'Rewards, loopholes, opinions of people, old recordings', '36 min', X.G],
    ['D2.8', 'Can a robot practise in its imagination?', 'Learn how the world answers, then plan with it', '23 min', X.S],
  ]);

  s = D.slide(
    'Title only',
    'Three ways to give a robot a skill',
    null,
    `THREE WAYS (3 min)
Walk from left to right.

WRITE IT DOWN: almost everything until now: kinematics, PID, planning. It is precise, and you can prove things about it. It works when somebody understands the task. Rules for tying a shoe are very hard to write.

SHOW IT: part 2 of this lecture. A person moves the robot, the robot copies.

LET IT TRY: today. We only say what is good. It works when a try is cheap. That is why simulators are so important here.

Ask for each of these: which way would you choose? "Move a box along a straight line" (write). "Fold a T-shirt" (show). "Walk over stones" (try, in a simulator).

MIXTURES are normal. A learned walk sits on top of a motor controller with 200 steps per second, and this controller was written by a person.`,
  );
  {
    const c = [
      ['Write it down', md.MdEdit, X.S, 'An engineer writes the rules.', 'Good for exact positions and known machines', 'A2, B2, C5, C6'],
      ['Show it', md.MdVisibility, X.T, 'A person does it, the robot copies.', 'Good for tasks of the hands', 'D2, part 2'],
      ['Let it try', md.MdReplay, X.A, 'We only say what is good. The robot finds out how.', 'Good for walking and balancing', 'D2, part 1: today'],
    ];
    for (let i = 0; i < 3; i++) {
      const x = 0.6 + i * 4.11;
      D.card(s, x, 1.45, 3.91, 3.95);
      D.dot(s, x + 0.25, 1.7, 0.8, c[i][2], '');
      await D.icon(s, c[i][1], x + 0.4, 1.85, 0.5, 'FFFFFF', c[i][0]);
      D.txt(s, c[i][0], { x: x + 1.25, y: 1.7, w: 2.5, h: 0.8, fontSize: 24, bold: true, valign: 'middle' });
      D.txt(s, [c[i][3], c[i][4]], { x: x + 0.25, y: 2.8, w: 3.45, h: 1.8, fontSize: 18, paraSpaceAfter: 10 });
      D.txt(s, c[i][5], { x: x + 0.25, y: 4.8, w: 3.45, h: 0.4, fontSize: 15, color: X.G });
    }
  }
  D.txt(s, 'Robots often mix the three: a **learned** walk sits on top of a **written** motor controller.', { x: 0.6, y: 5.75, w: 12.1, h: 0.45, fontSize: 19 });

  s = D.slide(
    'Text left',
    'This motor is too weak to lift the arm',
    [
      'You know this arm from lecture A2: a weight of 1.2 kg, 30 cm from the joint.',
      'To hold the arm level, the motor needs a torque of 3.53 newton metres (Nm). In A2 it had 12 Nm. **Today it has only 2 Nm.**',
      'If it pushes up with its full 2 Nm, the arm comes to rest at about 34 degrees above the lowest point.',
      'Is it impossible to stand up?',
    ],
    `THE RUNNING EXAMPLE (3 min)
Let the students calculate first: 1.2 x 9.81 x 0.30 = 3.53 Nm. The motor can do 2 Nm. It holds the arm where sin(angle) = 2 / 3.53. That is 34.5 degrees from the bottom. From there up to 145.5 degrees gravity is stronger than the motor. Near the top it becomes weak again.

Ask: "So is it impossible?" Give them a minute. Usually somebody says: swing.

DEMONSTRATION: take a light bag (one or two kilograms, closed, nothing hard inside) and stand where nobody is within two metres. Lift it slowly with a stretched arm. Then swing it up gently, once. Same muscles.

DATA OF THE ARM, also in the exercise: inertia 0.128 kg m² (weight and rod), friction 0.1 Nm per rad/s, one decision every 50 ms.

WITH A SWING it goes: a small program that always pushes in the direction of the movement brings the arm to the top after 1.45 s. So the motor is strong enough. (A constant push of 2 Nm swings up to 65 degrees once, because the arm arrives with speed. Then it comes to rest at 34.5.)`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, P + 'eq_weak', 5.95, 1.35, { fs: 24, w: 6.5, h: 1.35 });
  big(s, 5.7, 2.9, 2.25, '3.53 Nm', 'to hold it level', X.A, 1.4);
  big(s, 8.09, 2.9, 2.25, '2 Nm', 'what the motor has', X.S, 1.4);
  big(s, 10.48, 2.9, 2.25, '34°', 'here a steady push ends', X.G, 1.4);
  key(s, 'With a steady push, more time does not help.', 5.7, 4.5, 7.03, 1.1);
  src(s, 'Calculated with the data of the arm in lecture A2.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'The way up begins in the wrong direction',
    [
      'Left: a program that always pushes up. The arm stays at about 34 degrees.',
      'Right: a program that has practised. The arm first moves **away** from the goal, comes back with speed, and stands after 1.4 seconds.',
      'At first the right action looks wrong. A program that improves only the next moment does not find it.',
      '**The question of today:** how can a machine get better at something when it is never shown the solution?',
    ],
    `THE SWING (3 min)
Watch the animation twice. The violet arrow is the torque of the motor. The dashed line on the left marks 34 degrees.

THE CENTRAL DIFFICULTY of learning by trying is already here: going down and away gives fewer points now and more points later.

Ask: "Who has done this as a child?" On a swing you do the same: many small pushes at the right moment.

The left arm swings a little before it comes to rest, because the friction is small.

THE TIME: in the animation the arm starts 1.7 degrees beside the lowest point and is up after 1.35 s, that is 27 decisions. In the exams of the program it hangs exactly still, and the same arm needs 1.8 s (36 decisions). "Up" means less than 30 degrees from the top.`,
  );
  await fig(s, G + P + 'opening_weak.gif', 'Animation: an arm that pushes up with 2 Nm stops at 34 degrees, a learned arm swings away first and then stands', {
    cap: 'Same arm, same motor. Violet arrow: the torque.',
    key: 'Fewer points now, more points later: this is why learning by trying is difficult.',
    src: 'Own simulation. Right: after 1,000 rounds of practice.',
  });

  D.courseMap(
    'D2',
    `COURSE MAP (1 min)
D2 belongs to part D, learning robots. It uses the motor controller of A2, the walking robots of B1 and the simulators of C2. D0 explains how machines learn from examples. D3 builds on both parts of D2.`,
  );

  // ════════════════ D2.1
  D.section('D2.1 Learning by trying', 'D2.1');

  s = opener(
    'D2.1',
    'Learning by trying',
    ['The same arm at sixteen ages. Top left: no practice. Bottom right: 90 minutes of practice. Green: it stands.'],
    'About 63 minutes',
    `TRANSITION (1 min)
Each small picture is the same arm at another age: after 0, 20, 40, 60, 80 and 100 rounds in the first rows, 500 to 900 rounds in the last row. One round is six seconds, so 900 rounds are 90 minutes. All of them come from one learning run.

Ask: "Which one is the oldest?" and "Do you see an age at which it got worse?" Learning is not a straight line. We will see this in the curve.

VOCABULARY: the English term is reinforcement learning. The learner is called agent, everything around it environment. In this lecture we say arm and world.`,
  );
  await D.fit(s, G + P + 'topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: sixteen arms at different ages of learning, the older ones stand upright');

  s = D.slide(
    'Text left',
    'A loop of state, action and reward',
    [
      '[[s|State:]] where am I, and how fast? Here two numbers.',
      '[[a|Action:]] what do I do? Here three possibilities: push left with 2 Nm, let go, push right with 2 Nm.',
      '[[p|Reward:]] how good was that? One number: −1 at the bottom, 0 at the top.',
      'The world answers with a new state, and the loop starts again, 20 times per second.',
    ],
    `THE LOOP (4 min)
The animation shows the numbers of a learned arm in slow motion. Stop at some step and read all three cards aloud.

THE REWARD here is (height between 0 and 1) minus 1. So the best place has 0 and every other place costs points.

VOCABULARY for the papers: the loop is called the agent-environment loop. A complete try, here six seconds, is an episode; we say round. The sum of all points is the return.

Ask: "What does the arm never hear?" The right action. It hears only a grade.`,
  );
  await fig(s, G + P + 'topic1_loop.gif', 'Animation: the arm moves step by step, three cards show state, action and reward as numbers', {
    cap: 'The numbers of a learned arm, in slow motion.',
    key: 'The arm never hears which action was right. It only hears **how good the result was**.',
  });

  s = D.slide(
    'Text left',
    'The grade comes without the right answer',
    [
      'Perhaps you know programs that learn from examples: here is a picture, the right answer is “cat”.',
      'Learning by trying, **reinforcement learning**, is different. The teacher gives only a grade, often late.',
      'The arm is up after 27 decisions. Which of them was the good one? This is called the **credit assignment problem**.',
    ],
    `EXAMPLES OR TRIES (3 min)
Supervised learning: here is the picture, the right answer is "cat". Reinforcement learning: here is the situation, you did something, that was minus 0.4.

THE LATE GRADE is the central difficulty. Ask: "You pass an exam. Which evening of learning was the one that helped?"

27 DECISIONS: in the animation the arm is up after 1.35 seconds, and it decides every 0.05 seconds.

THE THIRD ROW has a consequence that surprises beginners: a bad learner collects bad data. An arm that never reaches the top has no data about the top.

Children learn in both ways, too: words from examples, walking by trying.`,
  );
  D.table(
    s,
    [
      ['', 'Learning from examples', 'Learning by trying'],
      ['**The teacher says**', '“This is a cat”', '“That was −0.4”'],
      ['**When?**', 'at once', 'often much later'],
      ['**The data**', 'are there before the learning', 'come from what the learner does'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.75, 2.55, 2.73], fs: 17, rowH: [0.5, 0.8, 0.8, 0.95] },
  );
  key(s, 'An arm that never reaches the top learns nothing about the top.', 5.7, 4.8, 7.03, 1.25);

  s = D.slide(
    'Text left',
    'The angle alone is not enough',
    [
      'Same place, same weight. On the left the arm swings away, on the right it comes back. **The best push is the opposite.**',
      'So the state must contain the speed, too.',
      'The rule: the state holds everything from the past that matters for the future. Then the learner may forget how it got here. This is the **Markov property**.',
    ],
    `STATE (4 min)
Ask before you explain: "You see a photo of a ball in the air above a net. Who gets the point?" One photo does not tell. With two photos it is clear.

A CHECKLIST for a robot state: places, speeds, the last commands (because of delay), and the wish (where shall I go?). For the walking robots of D2.2 the list is exactly this.

COMMON BUG in student projects: the reward depends on something that is not in the state. Example: points for the time that is left, but the robot has no clock. The learner sees the same state with different grades and learns an average that is wrong for both.

VOCABULARY: a problem in which the state has this property is a Markov decision process, MDP. If the robot sees only a part of it, it is a partially observable one, POMDP. Most real robots are the second kind.

LINK TO PART 2: several camera pictures one after the other are often used as a state.`,
  );
  await D.fit(s, A + P + 'topic1_state.png', 5.7, 1.35, 7.03, 3.55, 'Two arms at the same angle, one swings away, one swings back, the best push is opposite');
  cards(
    s,
    [
      ['Angle only', 'not enough', X.A],
      ['Angle and speed', 'enough for this arm', X.OK],
      ['+ last commands', 'needed when a motor answers late', X.T],
    ],
    5.7,
    5.1,
    7.03,
    1.4,
    { f1: 17, f2: 16 },
  );

  s = D.slide(
    'Text top',
    'The reward says what you want, not how to do it',
    ['The rings show how many points the arm gets at every angle. All three sound reasonable. **Which one would you choose?**'],
    `REWARD (4 min)
Vote first, by hands: height, top, or speed?

HEIGHT: every centimetre upwards counts. It leads the arm like a path with signposts.
TOP: only the last 20 degrees count. The arm hears nothing for a long time. This reward is stricter than our exams: there an arm counts as up from 30 degrees on. An arm at 25 degrees is up, but with "top" it gets -1.
SPEED: somebody thought "it has to swing, so let us reward speed". What the arm does with this rule comes in D2.7, and in the exercise.

THE PRINCIPLE: write down WHAT, and leave the HOW to the learner. If you give points for the swing, you get a swing.

MINUS POINTS: here the best place has 0 and all others are negative. So every moment that is not at the top costs something. It means "hurry up".

Homework question: what happens if a walking robot gets one point for every second in which it has not fallen? Standing still is safe.`,
  );
  await D.fit(s, A + P + 'topic1_dials.png', 0.6, 2.1, 8.9, 4.05, 'Three rings with an arm: reward for height, reward only at the top, reward for speed');
  rows(
    s,
    [
      ['height', 'a path with signposts', 'B9770E'],
      ['top', 'only the last 20°, no hint', X.INK],
      ['speed', 'what could go wrong?', X.A],
    ],
    9.75,
    2.2,
    2.98,
    1.15,
    0.18,
    1.05,
    { f1: 17, f2: 15.5 },
  );
  D.txt(s, 'In the next slides the arm learns with **height**.', { x: 0.6, y: 6.3, w: 12.1, h: 0.4, fontSize: 17 });

  s = D.slide(
    'Text left',
    'Later points count less',
    [
      'An action is good if **all** the points after it are good. So we add them up. The sum that the arm **expects** is called the **value**.',
      'A point in ten seconds is less sure than a point now. So each later step is multiplied once more by a number below one, the **discount** γ (gamma). We call it patience.',
      'With γ = 0.5 almost nothing counts after a quarter of a second. With 0.95 the arm looks about one second ahead.',
    ],
    `PATIENCE (4 min)
READ THE FORMULA: r1 is the first reward. It comes 0.05 s after the action and counts fully. r2 comes one step later. Each step further away is multiplied by gamma once more.

TWO WORDS: the sum that one round really brings is called the return. The value is the return that the learner expects from here on, if it goes on acting in the same way.

THE CHART counts the time from this first reward. With gamma = 0.95 a reward that comes 20 steps (one second) after the first one counts 36 percent of it (0.95^20). With 0.5 a reward that comes 5 steps (a quarter of a second) after the first one counts 3 percent.

RULE OF THUMB: the learner looks 1 / (1 - gamma) steps ahead. 0.95: 20 steps, at 50 ms this is one second. 0.99: 100 steps, 5 seconds.

THINK IN SECONDS. If you double the number of decisions per second, you must change gamma, too.

Ask: "Why not gamma = 1?" Then all the future counts, and without an end of the round the sum has no limit.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, P + 'eq_gam', 5.95, 1.35, { fs: 23, w: 6.5, h: 0.95 });
  {
    const t = Array.from({ length: 41 }, (_, i) => i * 0.05);
    lines(
      s,
      t,
      [
        ['γ = 0.5', t.map((_, i) => 0.5 ** i), 'a'],
        ['γ = 0.8', t.map((_, i) => 0.8 ** i), 'p'],
        ['γ = 0.95', t.map((_, i) => 0.95 ** i), 't'],
        ['γ = 0.99', t.map((_, i) => 0.99 ** i), 's'],
      ],
      5.7,
      2.5,
      7.03,
      4.1,
      {
        title: 'How much does a point count if it comes later?',
        xt: 'seconds after the first reward (one step = 0.05 s)',
        lo: 0,
        hi: 1,
        unit: 0.5,
        fmt: '0.0',
        alt: 'Line chart: weight of a later point for gamma 0.5, 0.8, 0.95 and 0.99 over two seconds',
      },
    );
  }

  s = D.slide(
    'Text left',
    'An impatient arm does not learn the swing',
    [
      'The swing costs points for about half a second, and only then come the good ones. So is patience important?',
      'We trained 50 arms for each value of γ. Every two minutes each arm has an **exam**: ten seconds from hanging, without random moves. It passes if it is up (less than 30° from the top) for more than half of the time.',
      '**“Learned”** means: at least three of the last five exams passed.',
      'Up to 0.4 **none** of them learns it. From 0.6 on almost all of them do.',
    ],
    `PATIENCE, MEASURED (3 min)
THE EXPERIMENT: 50 arms for each gamma, 1,000 rounds each, that is 100 minutes of practice. The 50 arms differ only in their random numbers.

THREE MEASURES that we keep apart in the whole lecture: "learned", also called "stands at the end" (three of the last five exams passed), "last exam passed" (only the very last one), and "first good exam" (the time until the first pass). For gamma 0.95 the counts are 48, 41 and 50 of 50.

NUMBERS: 0.3: 0. 0.4: 0. 0.5: 16. 0.6: 46. 0.7: 48. 0.8: 50. 0.95: 48. 0.99: 48. The differences between 46 and 50 are small enough to be chance.

At 0.4 the picture is not completely dark: 38 of the 50 arms passed an exam at some moment, but they lost the skill again.

WHY 0.95 in the exercise, when 0.7 is enough? It is in the middle of the range that works. A value at the edge breaks when something else changes.`,
  );
  {
    const k = ['0.3', '0.4', '0.5', '0.6', '0.7', '0.8', '0.95', '0.99'];
    bar(s, k, k.map((q) => TAB.pat[q].good), ['5B51B8'], 5.7, 1.35, 7.03, 3.95, 'How many of 50 arms have learned the swing?', 'Bar chart: arms of fifty that learned the swing for each gamma: 0, 0, 16, 46, 48, 50, 48, 48', {
      dir: 'col',
      lf: 15,
      max: 58,
      xt: 'patience γ',
    });
  }
  key(s, 'An arm that counts only the next moments does not learn the swing.', 5.7, 5.45, 7.03, 0.95);
  src(s, OWN, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'One cell: one situation, three numbers',
    [
      'Where does the arm keep what it learns? In a table.',
      'Cut the angle into 36 pieces and the speed into 25. That gives 900 **cells**, 900 different situations.',
      'In every cell stand **three numbers**, one for each action: “If I do this here, how many points will follow?” Such a number is called a **Q-value**.',
      'Acting is easy now: find your cell and take the action with the largest number.',
    ],
    `ONE CELL (4 min)
The picture shows a cell of a real table, in the middle of its training. The arm is 10 degrees before the lowest point and swings with 3 radians per second. Each of the three numbers is an answer to the same question: how many points will follow, counted with patience?

-7.88 is the largest of the three, although it is negative. No value can be above zero, because the best reward is 0.

Ask: "Why are the three numbers so similar?" One push of 50 ms changes little. The large differences are between the cells.

SIZES: one cell is 10 degrees wide and 0.88 rad/s high. Speeds go from -11 to +11 rad/s.

Q stands for quality.`,
  );
  await fig(s, A + P + 'topic1_cell.png', 'A grid with 900 cells, one cell enlarged with three numbers for the three actions', {
    cap: 'A real cell in the middle of the training.',
    key: '900 cells × 3 actions = **2,700 numbers**. This is the whole memory of the arm.',
    src: 'One training of the exercise program (SEED 5), round 501.',
  });

  s = D.slide(
    'Text left',
    'The table fills with experience',
    [
      'The colour shows the best number of each cell. Dark: many minus points will follow. Light: soon I am at the top. White with a point: an action is still untried.',
      'The arm starts at the bottom, with zeros everywhere. What it learns spreads from cell to cell.',
      'The light band through the middle is the way up: enough speed in the right place.',
      'The green curve shows the exams, one after every 20 rounds.',
    ],
    `THE TABLE (4 min)
Explain the picture slowly. Across: the angle, from hanging over standing back to hanging. Up: the speed; the middle row is standing still. Light grey cells have never been visited.

WHITE CELLS: the arm was there, but at least one of the three actions has not been tried. Its zero is then the best number of the cell. This zero is the start value and no experience, so we do not paint it like a good place. After 300 rounds there are 63 white cells, after 1,000 rounds 23.

At the end about 2,600 of the 2,700 numbers have been tried at least once (middle of 50 arms: 2,608).

THE LIGHT BAND: if you are left of the top with the right speed, you arrive by yourself. Too slow: you fall back. Too fast: you pass.

THE GREEN CURVE is the share of the exam in which the arm is up. "Up" means less than 30 degrees from the top. The best exams of our 50 arms reach 87 percent, because even the fastest way up needs about 1.3 of the 10 seconds.

The complete learning takes less than a second on a laptop.`,
  );
  await fig(s, G + P + 'topic1_value.gif', 'Animation: the table of values fills with colour during 1,000 rounds while the exam curve rises', {
    cap: '1,000 rounds of six seconds: 100 minutes of practice.',
    key: 'No formula of physics is in this table. It contains only experience.',
    src: 'One training of the exercise program (SEED 5).',
  });

  s = D.slide(
    'Text left',
    'After every action, one number is corrected',
    [
      'The arm compares two things after each action.',
      '**What the table said:** −7.88.',
      '**What happened:** the reward −1.00, and then the best number of the new cell, −6.95, multiplied by the patience 0.95. Together −7.60.',
      'Reality was better than the table. So the number rises a little, by a fifth of the difference.',
    ],
    `ONE STEP OF LEARNING (5 min)
The numbers are from a real training of the exercise program (SEED 5, round 501, 0.80 s after the start). The arm is 10 degrees before the bottom and swings with 3 rad/s. It pushes with +2 Nm, in the direction of the swing.

CALCULATE TOGETHER: 0.95 x (-6.95) = -6.60. Plus the reward -1.00: -7.60. The difference to the table: -7.60 - (-7.88) = +0.28. A fifth of it is 0.056. New number: -7.82.

A DETAIL: the reward of this moment is the worst possible one, the arm is at the bottom. The number rises anyway, because the next cell is better than expected. This is how "fewer points now, more points later" gets into the table.

LET THE STUDENTS DO ONE on the board: table -5, reward -0.5, best next -4, patience 0.9, step one half. Answer: -0.5 - 3.6 = -4.1; new number -5 + 0.5 x 0.9 = -4.55.

LEARNING A GUESS FROM A GUESS is called bootstrapping. A picture: you drive to Ankara and expect 5 hours. After one hour a sign says 3.5 hours to go. You do not need to arrive to know that your first guess was too long.`,
  );
  await fig(s, G + P + 'topic1_step.gif', 'Animation: one cell, its reward, the next cell, and the corrected number', {
    cap: 'One step in a real training, round 501.',
    key: 'The arm corrects a guess with the next reward and the next guess, **one step later**. It does not wait for the end.',
    src: 'One training of the exercise program (SEED 5).',
  });
  D.deeper(s, 'D2.G2', 'Temporal differences');

  s = D.slide(
    'Text left',
    'One step of learning as a formula',
    [
      'The same step, written once for all cells. The arrow means: replace the old number by the new one.',
      'The part in brackets is the surprise: what happened, minus what the table said.',
      'The **learning rate** α (alpha) says how much the arm believes the news. It starts at 0.35 and becomes smaller during the training.',
      'This rule is called **Q-learning**. It is from 1989.',
    ],
    `THE FORMULA (4 min)
Read it from right to left, in words, then with the numbers of the last slide.

s is the state, a the action, s' and a' the state and the action one step later. "max over a'" means: the largest of the three numbers in the next cell.

-1.00 + 0.95 x (-6.95) = -7.60. Minus the old value -7.88: 0.28. Times 0.20: 0.056. New value -7.82.

LEARNING RATE of the exercise: 0.35 at the beginning, 0.05 at the end. Early the news is important, later many old experiences count more than one new one.

HISTORY: Q-learning is from the doctoral thesis of Christopher Watkins (1989); the proof with Peter Dayan followed in 1992. Andrew Barto and Richard Sutton received the Turing Award 2024 for the foundations of reinforcement learning.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.9);
  D.eq(s, P + 'eq_q', 5.85, 1.35, { fs: 18, w: 6.73, h: 1.9 });
  D.card(s, 5.7, 3.4, 7.03, 0.8);
  D.eq(s, P + 'eq_qn', 5.95, 3.4, { fs: 18, w: 6.5, h: 0.8 });
  D.table(
    s,
    [
      ['Symbol', 'Meaning', 'Here'],
      ['[[k|Q(s, a)]]', 'value of action a in state s', '−7.88'],
      ['[[p|r]]', 'reward', '−1.00'],
      ['[[k|max Q(s′, a′)]]', 'largest of the 3 numbers in the next cell s′', '−6.95'],
      ['[[t|γ]]', 'patience', '0.95'],
      ['[[a|α]]', 'learning rate', '0.20'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [1.75, 4.18, 1.1], fs: 15, rowH: [0.34, 0.35, 0.35, 0.35, 0.35, 0.35] },
  );
  src(s, cites('watkins1989'), 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G1', 'The Bellman equation');

  s = D.slide(
    'Text left',
    'The whole method in fourteen lines',
    [
      'This is the core of the exercise in plain Python, a little shortened.',
      'One round has 120 decisions, that is six seconds. 1,000 rounds are 100 minutes for the arm and about one second for your computer.',
      'In the line with **random()** the arm sometimes does not take the best action. It tries something else.',
      'The last three lines are the formula.',
    ],
    `THE CODE (4 min)
Go through it line by line. The exercise has the same lines with a few more details: hanging_down() places the arm near the lowest point, move() also gets the mass, points() also gets the kind of reward, and rate falls from 0.35 to 0.05 during the training.

row = the three numbers of the current cell. row.index(max(row)) = the best action so far.

Ask: "Where is the physics?" In move(): ten small steps of 5 ms, as in lecture C2. The arm learns in its own small simulator. Then the table is used in Webots.

Ask: "What does the program know about gravity, about swinging, about the goal?" Only points() knows the goal. The word "swing" does not appear.

Ask: "What do I have to change so that the arm learns to hang still?" The reward, one line.

FOR STRONG STUDENTS: the maximum of three uncertain guesses is on average too high. This is called overestimation. It returns with networks and with old recordings.`,
  );
  D.code(
    s,
    `for n in range(rounds):
    angle, speed = hanging_down()
    cell = table.cell(angle, speed)
    for _ in range(120):              # 6 seconds
        row = table.q[cell]
        if random() < curiosity:
            a = randrange(3)          # try something
        else:
            a = row.index(max(row))   # the best so far
        angle, speed = move(angle, speed, MOVES[a])
        cell = table.cell(angle, speed)
        best = max(table.q[cell])
        news = points(angle) + patience * best
        row[a] += rate * (news - row[a])`,
    5.7,
    1.35,
    7.03,
    4.05,
    14,
  );
  key(s, 'The word “swing” is nowhere in this program. The arm finds the swing because it gives more points.', 5.7, 5.5, 7.03, 1.1);

  s = D.slide(
    'Text left',
    'Try something new, or use what you know?',
    [
      'You are new in Adana, and the first restaurant is quite good. Do you always go there, or do you try others?',
      'A learner has this question in every cell. Trying is called **exploration**, using what it knows **exploitation**.',
      'With 10% random moves almost all arms learn. With only random moves they stay near the bottom and learn a poor table.',
      'But without any random move it works, too. Why?',
    ],
    `EXPLORATION (4 min)
The chart shows the average of 50 arms for each line, one exam every two minutes.

- 10 percent random: 48 of 50 arms have learned it at the end.
- 0 percent random: 50 of 50. This surprises. The next slide explains it.
- 100 percent random: 0 of 50. The arm is hardly ever at the top, so it learns little about standing. In the exam 49 of the 50 arms turn round and round.
- 50 percent random (not in the chart): 46 of 50, but later: the middle arm needs 38 minutes instead of 28.

THE NAME of the rule "with a small probability do something random" is epsilon-greedy.

Ask: "What is dangerous about random moves on a real robot?" They break gears and fingers. This is one of the reasons for simulators.`,
  );
  lines(
    s,
    T20,
    [
      ['10% random moves', pc(TAB.base.mean), 't'],
      ['no random moves', pc(TAB.cur0.mean), 's'],
      ['only random moves', pc(TAB.cur100.mean), 'a'],
    ],
    5.7,
    1.35,
    7.03,
    4.2,
    {
      title: 'Share of the exam in which the arm is up (%), average of 50 arms',
      xt: 'minutes of practice',
      xu: 20,
      lo: 0,
      hi: 100,
      unit: 25,
      xf: '0',
      alt: 'Line chart: with 10 percent random moves and without random moves the average rises to about 75 percent, with only random moves it stays near 12 percent',
    },
  );
  key(s, 'Too much trying: the arm never uses what it knows.', 5.7, 5.7, 7.03, 0.8);
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'High start values make the arm try new things',
    [
      'The table starts with zeros. Zero is the best possible value here, because no reward is above zero.',
      'Every minus point makes a tried action look **worse** than one that was not tried yet. So the arm tries new things by itself. This is called **optimistic start values**.',
      'If the table starts with −20, every new thing looks bad. The arm stays with what it knows. **None of 50 arms** ever stands, even after 300 minutes.',
    ],
    `START VALUES (4 min)
THE EXPERIMENT: same program, 50 arms each. Start value 0: 48 of 50 have learned it. Start value -20: 0 of 50, also with 3,000 instead of 1,000 rounds. In the table with -20 the arms try only about 260 (middle: 259) of the 2,700 numbers, in the table with 0 about 2,600.

WHY -20? It is the worst possible value: -1 point for ever, with patience 0.95, adds up to -1 / (1 - 0.95) = -20.

A MISTAKE FROM THE PREPARATION OF THIS LECTURE: the first version of the program used a reward between 0 and +1 with a table of zeros. No arm learned it. The reason was this: when no reward is below zero, a zero is the worst possible value. With the reward "height minus 1" the same table of zeros became optimistic. D2.G3 shows the calculation.

NO GUARANTEE that everything is tried. A cell that the arm never reaches is never tried; the best of the 50 arms tried 2,642 of the 2,700 numbers. And where a reward and the next value are both exactly zero, the number stays zero: a tie.

Ask: "Which kind of trying is dangerous on a real robot?" Both. Random moves belong into a simulator or behind limits for force and speed, with nobody near the robot.`,
  );
  bar(s, ['start value 0: new things look good', 'start value −20: new things look bad'], [TAB.base.good, TAB.fg.good], ['2E9E5B', 'E4572E'], 5.7, 1.35, 7.03, 2.35, 'How many of 50 arms have learned the swing?', 'Bar chart: start value 0: 48 of 50 arms, start value minus 20: 0 of 50 arms', { max: 60, lf: 14 });
  bar(s, ['start value 0', 'start value −20'], [MORE.tried['0.0'].tried, MORE.tried['-20.0'].tried], ['2E9E5B', 'E4572E'], 5.7, 3.8, 7.03, 1.7, 'How many of the 2,700 numbers were ever tried?', 'Bar chart: with start value 0 the middle arm tried 2,608 numbers, with minus 20 only 259', { max: 3200, lf: 14, fmt: '#,##0' });
  key(s, 'Start with values that are too good, and experience corrects them.', 5.7, 5.6, 7.03, 0.85, 17);
  src(s, `${OWN} Lower chart: middle one of 50 arms.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G3', 'Changing a reward');

  s = D.slide(
    'Text top',
    'The arm learns to arrive before it learns to stay',
    ['After 10 minutes it knows the bottom. After 30 minutes it passes the top but cannot stop there. After 100 minutes it goes up and stays.'],
    `FOUR AGES (3 min)
The same training, stopped at four moments. In the picture no arm makes random moves: each one does what its table says.

0 minutes: the table is empty, all three numbers are equal, and the program takes the first: always the same push.
10 minutes (100 rounds): it does not reach the top yet. It knows the lower half quite well, and of the 1,350 numbers for the upper half it has tried about 355 (middle of 50 arms).
30 minutes (300 rounds): it has reached the top and passes through it again and again.
100 minutes (1,000 rounds): up and stay.

THE EXERCISE has a similar experiment with ROUNDS = 100 and 300. It is not exactly the same: there the learning rate falls to 0.05 within these few rounds, here we stopped a training of 1,000 rounds.

Ask: "Why does it learn to arrive before it learns to stay?" Staying can only be practised by an arm that arrives. Every skill with several parts has this property: a robot that never reaches the door handle never learns to press it. So people start some rounds near the goal, or make the task easier at the beginning. (Next topic.)`,
  );
  await D.fit(s, G + P + 'topic1_ages.gif', 0.6, 1.95, 12.13, 4.6, 'Animation: four arms after 0, 10, 30 and 100 minutes of practice, only the last one swings up and stays');
  src(s, 'One training of the exercise program (SEED 5), stopped at four moments.', 1.18, 6.6);

  s = D.slide(
    'Text left',
    'The table becomes a map of what to do',
    [
      'For every situation the map shows the best action. Such a rule is called a **policy**.',
      'You can read physics in it. Upper half: the arm turns one way, and the push is mostly orange. Lower half: the other way, mostly violet. Push where you already go, as on a swing.',
      'The noise at the edges: the arm was there only a few times. Do not trust the map there.',
    ],
    `THE POLICY (4 min)
Follow the yellow point. It starts at the edge of the map (hanging), makes one swing, comes back through the bottom with high speed, and climbs to the centre.

At every step the colour under the point tells the motor what to do. When the training is over, acting is a lookup.

Ask: "Is this a PID controller?" Near the top, a controller of this kind would draw two areas with a straight border. In the centre the learned map looks similar. Further away it is different: it pushes away from the goal.

The map is not perfect. Some cells in the middle are wrong. The arm is saved by feedback: 50 ms later it looks again and corrects.

With two numbers in the state we can print the whole policy and look at it. With the 100 or more inputs of a walking robot we cannot. This is a reason to test much more.`,
  );
  await fig(s, G + P + 'topic1_policy.gif', 'Animation: a point travels through the coloured policy map while the arm swings up', {
    key: ['**Policy:** what to do in every situation. The robot needs this to act.', '**Value:** how good a situation is. The learner needs it to find the policy.'],
    fs: 16.5,
  });

  s = D.slide(
    'Text left',
    'Learning can go backwards',
    [
      'The violet line is one single arm. After 78 minutes of practice it is up for 80% of its exam. Two minutes later it does not get up at all. Another two minutes later it stands again.',
      'Why? The table is a chain of guesses that use each other. One changed number in an important cell sends the arm another way, to cells with bad numbers.',
      'So keep the **best** version of a training, not the last one.',
    ],
    `ONE ARM (2 min)
Two of the 50 arms, one exam every two minutes. The violet arm (seed 1): 82, 80, 0, 86 and 81 percent after 76, 78, 80, 82 and 84 minutes. The other arm (seed 2) also has bad exams, for example 0 percent after 64 minutes.

Ask: "You stop the training after 80 minutes and test once. What do you write in your report?"

WHAT PEOPLE DO against it: save the table (or the network) after every exam and keep the best one, make the learning rate smaller with time (our program does this), and test more than once.`,
  );
  lines(s, T20, [['first arm', pc(TAB.lives[0]), 't'], ['second arm', pc(TAB.lives[1]), 'p']], 5.7, 1.35, 7.03, 4.2, {
    title: 'Share of the exam in which the arm is up (%), two single arms',
    xt: 'minutes of practice',
    xu: 20,
    xf: '0',
    lo: 0,
    hi: 100,
    unit: 25,
    ls: 2.5,
    alt: 'Line chart: two single arms rise to about 80 percent and fall back to zero several times, the first one for example after 80 minutes',
  });
  key(s, 'A skill can disappear for a while and come back.', 5.7, 5.7, 7.03, 0.8);
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Same program, fifty different results',
    [
      'All 50 arms run the same program. Only the random numbers differ.',
      '**One run says little.** The first arm passes an exam after 14 minutes, the last one after 36.',
      'In the very last exam 41 of the 50 arms stand, and 9 fail.',
      'Ask of every report: how many runs, and what happened in the bad ones?',
    ],
    `LEARNING CURVES (2 min)
Measured: 50 arms, one exam every 20 rounds (two minutes). The thick line is the average. Between the two thin lines lie 80 percent of the arms.

FIRST GOOD EXAM: the fastest arm after 14 minutes, the middle one after 28, the slowest after 36. 48 of the 50 arms have learned it (three of the last five exams passed). In the very last exam only 41 stand.

THE LIMIT: the best single exams reach 87 percent, because even the fastest way up takes about 1.3 of the 10 seconds.

Bridge to part 2, topic D2.9: how many tests do you need before you may say "it works"?`,
  );
  lines(
    s,
    T20,
    [
      ['average', pc(TAB.base.mean), 'i'],
      ['10% of the arms are above this line', pc(TAB.base.q90), 's'],
      ['10% of the arms are below this line', pc(TAB.base.q10), 'a'],
    ],
    5.7,
    1.35,
    7.03,
    4.2,
    {
      title: 'Share of the exam in which the arm is up (%), 50 arms',
      xt: 'minutes of practice',
      xu: 20,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 25,
      ls: 2.5,
      alt: 'Line chart: the average of 50 arms rises to about 75 percent, the best tenth reaches 86 percent, the worst tenth jumps between 10 and 50 percent',
    },
  );
  key(s, 'Report many runs, with the bad ones.', 5.7, 5.7, 7.03, 0.8);
  src(s, OWN, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G14', 'How many runs?');

  // ════════════════ D2.2
  D.section('D2.2 Learning to walk', 'D2.2');

  s = opener(
    'D2.2',
    'Learning to walk',
    ['This half dog was trained for this lecture. It has eight motors, 44 numbers that it can change, and two hours of practice behind it.'],
    'About 43 minutes',
    `TRANSITION (1 min)
The dog on the right is our own. It lives in the simulator MuJoCo and can only move in a plane, like a paper figure. That is why we call it half a dog. It has learned to walk by trying.

Ask the students to look at the legs: the diagonal ones move together. This is a trot. We gave the dog a clock that suggests a rhythm for the legs. The movement itself it found by trying.

CONNECTION TO B1.3 (legs): there we learned how a walking robot keeps its balance and what a gait is. Here we learn how the program for it is made today.`,
  );
  await D.fit(s, G + P + 'topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a simple four-legged robot trots over a floor with lines');

  s = D.slide(
    'Text left',
    'Thirty-four days of practice in twenty minutes',
    [
      'Walking needs much more practice than our arm, and a beginner falls all the time. On a real robot, falls break gears.',
      'So the robot practises in a simulator, and not alone. In a well-known study, **4,096 copies** of the robot ANYmal practised at the same time on one graphics card. All share one policy.',
      'After 20 minutes the copies together had 34 days of practice, and they climbed stairs. Then the policy was copied to a real robot.',
    ],
    `PRACTICE IN PARALLEL (4 min)
SOURCE: N. Rudin, D. Hoeller, P. Reist and M. Hutter, "Learning to walk in minutes using massively parallel deep reinforcement learning", presented at the conference CoRL in 2021, printed in 2022. Computer: one workstation with an Intel i9-11900K and one NVIDIA RTX A6000 graphics card. Flat ground: under 4 minutes. Uneven ground: 20 minutes.

THE CALCULATION: 1,500 learning steps. In each one, every copy makes 24 decisions of 0.02 seconds. 4,096 x 1,500 x 24 = 147 million decisions, 2.9 million seconds, 34 days.

Ask: "Why are 4,096 copies different from one that practises 4,096 times longer?" The amount is the same, but the experiences are different: at every moment some robots climb, some fall, some stand. This keeps the learning stable.

THE GREEN AND RED POINTS are a sketch, not data of the study.

THE 20 MINUTES do not include the time in which people chose the rewards and the training ground.`,
  );
  await fig(s, G + P + 'topic2_days.gif', 'Animation: 4,096 points turn from red to green while one clock counts 34 days and another one 20 minutes', {
    cap: 'A sketch: each point is one copy of the robot.',
    src: `Numbers: ${cites('rudin2022')}`,
  });
  D.card(s, 5.7, 5.3, 7.03, 1.2);
  D.eq(s, P + 'eq_days', 5.95, 5.3, { fs: 20, w: 6.5, h: 0.75 });
  D.txt(s, 'copies × steps of learning × decisions in each step × time of one decision', { x: 5.9, y: 6.02, w: 6.7, h: 0.4, fontSize: 14.5, color: X.G, align: 'center' });

  s = D.slide(
    'Title only',
    'What the dog feels, and what it decides',
    null,
    `INPUTS AND OUTPUTS (4 min)
Go from left to right.

INPUTS: its own body (joint angles and speeds, direction of gravity, own speed), the last command, the wish of the user, and the ground: in the study 108 height values under and around the robot.

THE POLICY is a small network. What a network is comes in D2.6; for now: a long calculation with many numbers that training changes.

OUTPUTS: twelve target angles, one per motor, fifty times per second. Between them a classical controller (lecture A2) turns the angles into torques. The simulator of the study calculates this part 200 times per second, with a small learned model of the real motors.

Ask: "Why does the network not give the torques directly?" It can. Target angles are easier to learn and forgive a late answer, because the leg stays near a position.

Ask: "What is missing in the list?" A camera. Many walking robots walk blind and react to what the legs feel.

THE STATE AGAIN: the last command and the own speed are there because of the Markov property.`,
  );
  D.card(s, 0.6, 1.35, 3.75, 4.6);
  D.txt(s, 'It feels', { x: 0.85, y: 1.45, w: 3.2, h: 0.45, fontSize: 21, bold: true, color: X.S });
  D.txt(s, ['**Its body:** 12 joint angles, 12 joint speeds, where is down, how fast am I', '**Its past:** the last command', '**The wish:** speed and turn', '**The ground:** 108 heights'], { x: 0.85, y: 2.0, w: 3.3, h: 3.85, fontSize: 17.5, paraSpaceAfter: 11 });
  D.card(s, 8.98, 1.35, 3.75, 4.6);
  D.txt(s, 'It decides', { x: 9.23, y: 1.45, w: 3.2, h: 0.45, fontSize: 21, bold: true, color: X.A });
  D.txt(s, ['**12 target angles**, one for each motor, 50 times per second', 'A classical controller from lecture A2 turns every angle into a torque, 200 times per second in the simulator.'], { x: 9.23, y: 2.0, w: 3.3, h: 3.85, fontSize: 17.5, paraSpaceAfter: 11 });
  await D.fit(s, A + P + 'topic2_go2.png', 4.75, 1.5, 3.85, 2.75, 'Four-legged robot');
  box(s, 'Policy', 'a small network', 5.35, 4.55, 2.65, 0.95, X.T);
  D.line(s, 4.4, 5.02, 5.3, 5.02, { arrow: true, w: 3, color: X.S });
  D.line(s, 8.05, 5.02, 8.93, 5.02, { arrow: true, w: 3, color: X.A });
  D.txt(s, 'Learning on top, classical control below. What is already known does not have to be learned.', { x: 0.6, y: 6.12, w: 12.1, h: 0.42, fontSize: 18 });
  src(s, `Inputs and rates: ${cites('rudin2022')}, robot ANYmal. Picture: Unitree Go2, ${cites('menagerie')}.`, 0.6, 6.62);

  s = D.slide(
    'Text left',
    'Three terms of the reward say what we want',
    [
      '“Walk nicely” is not a reward. It must be **one number**, 50 times per second.',
      'The study adds nine terms, each with a weight. Three of them give points.',
      'A robot that stands still gets few points. So it begins to move.',
    ],
    `WHAT GIVES POINTS (3 min)
The three terms of the study: follow the wanted speed forward and sideways, follow the wanted turning speed, keep each foot in the air for a while before it touches the ground again.

HOW A WISH BECOMES POINTS: the wanted speed is for example 0.6 m/s. The difference between wanted and real speed goes through a bell curve: no difference gives all points, a large difference gives almost none. The formulas and weights are in D2.G10.

WHY A TERM FOR LONG STEPS? The authors wrote that it gives a better looking walk. Without such a term robots often take many small steps.

Ask: "Which term makes the robot start to move?" The first one.

LINK TO SOFTWARE: the reward is the specification. The learner uses every gap in the specification. This is the subject of D2.7.`,
  );
  D.table(
    s,
    [
      ['Gives points', 'Without this term ...'],
      ['**Wanted speed**', 'standing still is good enough'],
      ['**Wanted turn**', 'it drifts to one side'],
      ['**Long steps**', 'it takes many tiny steps'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.4, 3.63], fs: 18, rowH: [0.5, 0.95, 0.95, 1.05] },
  );
  key(s, 'People choose the nine weights. Here they put their knowledge into the robot.', 5.7, 5.15, 7.03, 1.2);
  src(s, `The terms: ${cites('rudin2022')}. Second column: our explanation.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Six terms cost points, so that it moves gently',
    [
      'The other six terms say how a robot must **not** move.',
      'Without them a learner finds movements that work in the simulator and break a real robot.',
      'If the costs are too high, lying down and doing nothing is best.',
      'What would our weak arm do if every push cost a lot?',
    ],
    `WHAT COSTS POINTS (3 min)
Ask: "Which term prevents trembling?" The one for sudden new commands. Trembling costs nothing in a simulator, and it destroys gears.

THE LAST QUESTION: it hangs still and saves energy. A cost that is too high makes doing nothing the best choice.

THE METHOD OF THE STUDY: weights were chosen by hand and by trying. They are listed in D2.G10, with formulas.

PRACTICAL ADVICE for a project: print each term separately while the robot learns. If one term makes almost the whole sum, the others do not count.`,
  );
  D.table(
    s,
    [
      ['Costs points', 'Without this term ...'],
      ['Moving up and down', 'it hops'],
      ['Rolling and tilting', 'camera and load shake'],
      ['Fast joint movements', 'gears wear out'],
      ['Large torques', 'motors get hot'],
      ['Sudden new commands', 'it trembles'],
      ['Knee touches something', 'it crawls'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.4, 3.63], fs: 17.5, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  src(s, `The terms: ${cites('rudin2022')}. Second column: our explanation.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G10', 'Rewards and noise');

  s = D.slide(
    'Text left',
    'Levels: practise at the border of your ability',
    [
      'Put a beginner on high stairs, and every try ends in the same fall. It learns nothing.',
      'So the training ground has levels, as in a video game. A robot that crosses its field moves one level up. A robot that does not come far moves one level down.',
      'After some time each copy practises where it sometimes succeeds and sometimes fails. This is called a **curriculum**.',
    ],
    `CURRICULUM (3 min)
In the study: slopes up to 25 degrees and stairs from 5 to 20 cm. All levels are built next to each other in one big world, and the robots walk from field to field. A robot goes up when it leaves its field of 8 m, and down when it has moved less than half of the distance that was asked for. Robots that finish the highest level are sent back to a random one, so that they do not forget the easy ground.

Ask: "What happens if there is no way down?" Weak ones stay at a level that is too hard and produce only falls.

Ask: "Which quantity would you raise step by step for our weak arm?" For example the weight: start with 0.5 kg. Or start near the top.

FORGETTING: networks lose skills that are not practised. The word is catastrophic forgetting. The mixture of levels helps against it.

The four pictures were drawn for this lecture, they are not from the study.`,
  );
  await D.fit(s, A + P + 'topic2_terrain.png', 5.7, 1.35, 7.03, 3.55, 'Four training grounds: flat, slope, low stairs, high stairs, with a robot dog');
  cards(
    s,
    [
      ['Success', 'one level up', X.OK],
      ['Failure', 'one level down', X.A],
      ['Highest level', 'then a random one', X.T],
    ],
    5.7,
    5.1,
    7.03,
    1.25,
    { f1: 17, f2: 16 },
  );
  src(s, `Rules of the levels: ${cites('rudin2022')}. The pictures are our own.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Our own test: half a dog learns 44 numbers',
    [
      'Our dog can only move in a plane. Its policy is a small matrix with 44 numbers: 22 for the two front legs, 22 for the two hind legs.',
      'Change the 44 numbers a little, at random, in 12 directions, forwards and backwards. Let the 24 dogs run for four seconds.',
      'Move the numbers towards the better dogs. **Repeat this 100 times.**',
      'It gets points for moving forward and staying on its legs, and loses some for expensive movements.',
    ],
    `OUR OWN DOG (4 min)
Model and training were made for this lecture (MuJoCo; one training takes 20 to 45 seconds on one processor core of an Apple M5 Pro). The method is called augmented random search.

THE FOUR ROWS are the same dog after 2, 51, 65 and 131 minutes of practice (4 seconds per run, all runs added).

AFTER 51 MINUTES it gets its points by falling forward: 0.4 m, then the end. This is a local optimum: a behaviour that is better than all similar ones. A team that stops here says "it does not work".

THE 44 NUMBERS: each leg has 11 inputs and 2 outputs. The outputs say how far the target angles of its hip and its knee move away from the resting pose. Inputs: tilt, turning speed, forward and vertical speed of the trunk; angle and speed of the two joints of this leg; two numbers of the clock (next slide); a constant 1. The two front legs use the same 22 numbers, the two hind legs the other 22.

WHAT IS MISSING compared with a real robot: falling sideways, soft ground, noise of the sensors.`,
  );
  await fig(s, G + P + 'topic2_dog.gif', 'Animation: four rows with the dog after 2, 51, 65 and 131 minutes of practice; the last one walks more than four metres', {
    cap: 'One of twelve trainings. The numbers show how far the dog came in four seconds.',
    key: 'After 51 minutes it throws itself forward. After 65 minutes it walks.',
    src: OWN,
  });
  D.deeper(s, 'D2.G12', 'Random search');

  s = D.slide(
    'Text left',
    'A small hint decides: with a clock all twelve walk',
    [
      'We gave the dog one hint: a **clock** with two beats per second. Two diagonal legs get the same beat, the other two the opposite one.',
      'We trained 12 dogs with the clock and 12 without it, with different random numbers.',
      'With the clock all 12 walk at the end, at about 1 metre per second. Without it **none** does. They all stay with falling forward.',
      'So put in what you know.',
    ],
    `TWELVE AND TWELVE (4 min)
THE CHART shows the middle one of 12 dogs at each moment. For about 50 minutes both groups do the same: fall forward.

WITH THE CLOCK: 0.5 m/s is reached after 33 minutes (fastest), 52 (middle) and 90 (slowest). At the end 1.04 to 1.12 m/s. "Walks" means here and on the later slide: in all four tests it stays on its feet for the full four seconds and comes further than 2 m, only the feet touch the ground, the trunk stays above 0.25 m and tilts less than 20 degrees. (Twelve more dogs that we trained later with the clock walk, too.)

WITHOUT THE CLOCK: 0.1 m/s after about two hours, all twelve fall. With much more practice or with another method it can be different; we did not test that.

THE CLOCK is a pair of numbers, sine and cosine of a phase that turns twice per second. The front left and the hind right leg see the same phase, the other two see the opposite one. Without it the matrix has no rhythm of its own.

Ask: "Is this cheating?" No. Engineers put in what they know, and they say that they did it.`,
  );
  {
    const med = (k, t) => {
      const v = DOG[k].map((d) => at(d.minutes, d.speed, t)).sort((a, b) => a - b);
      return (v[5] + v[6]) / 2;
    };
    const t = Array.from({ length: 23 }, (_, i) => i * 5);
    lines(s, t, [['with the clock', t.map((q) => med('clock', q)), 's'], ['without the clock', t.map((q) => med('noclock', q)), 'a']], 5.7, 1.35, 7.03, 4.2, {
      title: 'Speed of the half dog (m/s), middle one of 12 dogs',
      xt: 'minutes of practice',
      xu: 10,
      xf: '0',
      lo: 0,
      hi: 1.2,
      unit: 0.4,
      fmt: '0.0',
      alt: 'Line chart: with the clock the speed rises from 0.1 to about 1.1 metres per second between 40 and 90 minutes, without the clock it stays at 0.1',
    });
  }
  key(s, 'With the clock: **12 of 12** walk. Without it: **0 of 12**.', 5.7, 5.7, 7.03, 0.8);
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Vary what you do not know',
    [
      'A policy that has practised in one perfect world can fail in the real one (lecture C2).',
      'So each copy practises in a slightly different world: **domain randomisation**.',
      'Too much variation makes the robot timid. It walks as if every floor were ice.',
    ],
    `VARY (3 min)
The three rows are from the study with the 4,096 copies: friction between 0.5 and 1.25, a push every 10 seconds that changes the speed of the body by up to 1 m/s, and noise on the measured values. D2.G10 has the table of the noise.

Ask for each row: "What can the robot learn from it?" Friction: do not rely on the floor. Pushes: always be ready for a step to the side. Noise: do not believe one single measurement.

LINK TO C2: there this idea has its own topic, with the question how large the ranges should be.`,
  );
  D.table(
    s,
    [
      ['Not known', 'In the simulator', 'The robot learns'],
      ['**Friction**', 'random, 0.5 to 1.25', 'not to rely on the floor'],
      ['**Pushes**', 'one every 10 seconds', 'to be ready for a step'],
      ['**Sensor errors**', 'random errors', 'not to trust one single value'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.1, 2.5, 2.43], fs: 17, rowH: [0.5, 1.0, 1.0, 1.0] },
  );
  key(s, 'After a thousand different worlds, the real one can be one more of them.', 5.7, 5.2, 7.03, 1.15);
  src(s, `Ranges: ${cites('rudin2022')}. Third column: our explanation.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G10', 'Rewards and noise');

  s = D.slide(
    'Text left',
    'Measure first, then vary around the measured value',
    [
      'Some differences can be measured. Then do not guess them.',
      'In a study of 2026 a team built a new humanoid. From a command to the first movement of the joint about 13 milliseconds passed. They measured this **delay**, and they measured their motors.',
      'Then they trained 16,384 copies with random delays from 0 to 25 milliseconds. The measured value lies in the middle.',
    ],
    `MEASURE (3 min)
SOURCE: A. B. Hu and others, "What matters for sim-to-real locomotion on your newly built humanoid", December 2026, not yet reviewed (arXiv). 25 joints, 23 of them moved by the policy, 50 decisions per second, one graphics card (RTX PRO 6000 Blackwell). They measured the delay in two ways: sudden small commands (middle: about 13 ms until the joint begins to move) and slow swings compared with the simulator (14.3 ms). The robot was not tested on rough ground.

WHY THE MIDDLE MATTERS: random values around a wrong centre do not contain the truth. The robot then becomes timid and still meets something new.

HOW DO YOU MEASURE A DELAY? Send a jump as a command, record the angle, and read the time until the first movement. C2.3 shows how to find such numbers from recordings.

Ask: "What does delay do to a controller?" It reacts to old news. A robot that has practised with delay learns calmer movements.`,
  );
  {
    D.card(s, 5.7, 1.4, 7.03, 3.45);
    D.txt(s, 'Delay between command and movement', { x: 5.95, y: 1.5, w: 6.5, h: 0.45, fontSize: 18, bold: true });
    const X0 = 6.3,
      k = 5.8 / 25;
    s.addShape(S.roundRect, { x: X0, y: 2.65, w: 25 * k, h: 0.55, rectRadius: 0.1, fill: { color: 'BFE0E1' }, line: { type: 'none' }, objectName: 'Range of the training' });
    D.txt(s, 'range of the training', { x: X0 + 3.55, y: 2.65, w: 2.2, h: 0.55, fontSize: 15, valign: 'middle', align: 'center' });
    D.line(s, X0 + 13 * k, 2.35, X0 + 13 * k, 3.5, { w: 4, color: X.A });
    D.txt(s, '**measured: 13 ms**', { x: X0 + 13 * k - 1.2, y: 2.0, w: 2.4, h: 0.34, fontSize: 16, color: X.A, align: 'center' });
    [0, 5, 10, 15, 20, 25].forEach((v) => D.txt(s, String(v), { x: X0 + v * k - 0.4, y: 3.6, w: 0.8, h: 0.32, fontSize: 15, align: 'center', color: X.G }));
    D.txt(s, 'milliseconds', { x: X0, y: 4.0, w: 25 * k, h: 0.35, fontSize: 15, align: 'center', color: X.G });
  }
  key(s, 'Variation does not repair a wrong centre. First measure, then vary.', 5.7, 5.1, 7.03, 1.15);
  src(s, `Numbers: ${cites('hu2026humanoid')}, preprint`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Our test: what does variation bring?',
    [
      'We trained 12 half dogs in one fixed world and 12 with varied friction, delay and weight. Then we tested all of them in new worlds.',
      'On slippery ground and with late commands most dogs of **both** groups walk.',
      'The difference comes with a load of 30%. We repeated this line with 24 new dogs, and it became clearer. At 60% variation hardly helps.',
    ],
    `VARIATION, MEASURED (4 min)
THE TEST: "one world" means friction 0.9, no delay, normal weight. "Varied" means a new world for each run: friction 0.3 to 1.25, commands late by 0, 1 or 2 decisions (0 to 40 ms), weight of the trunk times 0.8 to 1.6.

ALL RESULTS, dogs that walk, one world -> varied:
Friction 0.6: 11 -> 12. 0.4: 11 -> 11. 0.3: 9 -> 10.
Commands 20 ms late: 12 -> 12. 40 ms: 12 -> 11. 60 ms: 11 -> 12.
Trunk 30 percent heavier: 1 -> 7. 60 percent: 0 -> 1. 100 percent: 0 -> 0.

THREE THINGS TO DISCUSS
1. Variation is not needed for everything. This dog forgives friction and delay anyway.
2. It helps where the world changes the task, here the weight.
3. The varied dogs had seen up to 60 percent more weight, and still only 1 of 12 carries it. A linear policy with 44 numbers has no memory and cannot find out how heavy it is.

HOW SURE IS IT? Differences of one dog in 12 mean nothing. 1 against 7 has p = 0.03 in Fisher's exact test, but we picked this line out of nine after we had seen the results, so it was only a hint. Therefore we fixed this one question and trained 24 new dogs: 1 against 11, p = 0.0001. We varied friction, delay and weight together, so the test does not say which of the three did it.`,
  );
  D.table(
    s,
    [
      ['New world', 'Trained in one world', 'Trained in many worlds'],
      ['Slippery: friction 0.3', '9 of 12', '10 of 12'],
      ['Commands 40 ms late', '12 of 12', '11 of 12'],
      ['Trunk 30% heavier', { t: '**1 of 12**', color: X.A }, { t: '**7 of 12**', color: X.OK }],
      ['The same, 24 new dogs', { t: '**1 of 12**', color: X.A }, { t: '**11 of 12**', color: X.OK }],
      ['Trunk 60% heavier', '0 of 12', '1 of 12'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.83, 2.0, 2.2], fs: 17, rowH: [0.72, 0.58, 0.58, 0.58, 0.58, 0.58], align: ['left', 'center', 'center'] },
  );
  key(s, 'Test in new worlds. Then you see what variation brings.', 5.7, 5.2, 7.03, 1.15);
  src(s, OWN, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'A teacher that sees everything trains a student',
    [
      'The simulator knows the friction under each foot. A real robot does not.',
      'So some teams train in two steps. First a **teacher** learns by trying and may use this hidden knowledge.',
      'Then a **student** copies the teacher, with real sensors only. A memory of the last moments helps it to guess what it cannot see.',
    ],
    `TEACHER AND STUDENT (4 min)
SOURCE: J. Lee and others, "Learning quadrupedal locomotion over challenging terrain", Science Robotics, 2020. The student had only the sensors of its own body, no camera. In tests outside it walked over mud, snow, rubble and plants, ground that the simulator did not contain.

WHY NOT TRAIN THE STUDENT DIRECTLY? It must solve two problems at once: find out how to walk, and find out where it is. The teacher solves the first one alone.

THE STUDENT LEARNS FROM EXAMPLES: the teacher gives the right answer for each moment. Part 2 is about this.

YOU DO THE SAME ON ICE: you do not see it, but after one step you know it.

DEMONSTRATION: one student closes the eyes, another one sees a glass on the table and says "left, a little further". Then the first one alone.

A SHORTER WAY: during the training the critic sees the hidden knowledge and the actor does not. We meet the two in the next topic. Details in D2.G11.`,
  );
  {
    box(s, 'The simulator', 'knows everything', 5.7, 1.45, 2.1, 1.0, X.DK);
    box(s, 'Teacher', 'learns by trying', 8.35, 1.45, 2.0, 1.0, X.T);
    box(s, 'walks', 'in the simulator', 10.9, 1.45, 1.83, 1.0, X.A);
    D.line(s, 7.85, 1.95, 8.3, 1.95, { arrow: true, w: 3 });
    D.line(s, 10.4, 1.95, 10.85, 1.95, { arrow: true, w: 3 });
    box(s, 'Real sensors', 'and a memory', 5.7, 3.85, 2.1, 1.0, X.S);
    box(s, 'Student', 'copies the teacher', 8.35, 3.85, 2.0, 1.0, X.T);
    box(s, 'walks', 'in the real world', 10.9, 3.85, 1.83, 1.0, X.A);
    D.line(s, 7.85, 4.35, 8.3, 4.35, { arrow: true, w: 3 });
    D.line(s, 10.4, 4.35, 10.85, 4.35, { arrow: true, w: 3 });
    D.line(s, 9.35, 2.55, 9.35, 3.78, { arrow: true, w: 4, color: X.T, dash: 'dash' });
    D.txt(s, '“Here I would do this”', { x: 9.55, y: 2.95, w: 2.9, h: 0.4, fontSize: 16, bold: true, color: X.T });
  }
  key(s, 'Only the student goes onto the robot.', 5.7, 5.2, 7.03, 0.95);
  src(s, `For example ${cites('lee2020')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G11', 'Teacher and student');

  s = D.slide(
    'Title only',
    'What these studies tested, and what stays open',
    null,
    `TESTED AND OPEN (3 min)
Let the students sort the sentences before you show the table: write them on the board without the columns.

LEFT: only what the three opened studies report. Stairs: in the simulation almost all robots managed steps of up to 20 cm; the real robot climbed stairs, too, and its speed was limited to 0.6 m/s, because its height map had errors.

RIGHT: what these studies did not test or say that they cannot do. Above slopes of 25 degrees the robots slide. The humanoid of 2026 was not tested on rough ground.

A PROOF: with a classical controller you can sometimes prove something, inside its model. For a network with thousands of numbers this is still a subject of research.

IN PRACTICE a learned policy often gets a small written part below it: this part checks torque, angle and speed and can stop everything.

Ask: "Would you let a learned policy drive a lift for people?"`,
  );
  D.table(
    s,
    [
      ['', 'Tested and reported', 'Not tested, or it did not work'],
      ['**Ground**', 'stairs up to 20 cm, slopes up to 25°, mud, snow, rubble', 'steeper slopes: the robot slides'],
      ['**Practice**', '34 days in 20 minutes on one graphics card', 'the time to choose the rewards'],
      ['**Sensors**', 'walking without a camera, only by feeling', 'fast walking on stairs with a wrong height map'],
      ['**Safety**', 'thousands of simulated tests, some real ones', 'a proof that the robot never falls'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.7, 5.1, 5.33], fs: 17.5, rowH: [0.5, 0.85, 0.85, 0.85, 0.85] },
  );
  D.txt(s, 'A common way to be safer: the learned part **proposes**, and a small written part **checks** torque, angle and speed.', { x: 0.6, y: 5.65, w: 12.1, h: 0.5, fontSize: 18 });
  src(s, cites('rudin2022', 'lee2020', 'hu2026humanoid'), 0.6, 6.5);

  // ════════════════ D2.6
  D.section('D2.6 From table to network', 'D2.6');

  s = opener(
    'D2.6',
    'From table to network',
    ['This network drives our weak arm. Left: the angle as two numbers, and the speed. Right: one number for each action. The largest one wins.'],
    'About 65 minutes',
    `TRANSITION (1 min)
What they see is a real network that was trained on the weak arm (method DQN, 4,611 weights). The picture shows 9 of the 64 neurons in each hidden layer, and their real activity while the arm swings up. In the first three columns amber is positive and violet negative.

THE THREE OUTPUTS on the right are different: here the colours show only the order. The three numbers are all negative and lie close together, for example -12.19, -12.47 and -12.14. The highest one of each moment is amber, the lowest one violet.

The three circles on the left: cosine and sine of the angle, and the speed. Why sine and cosine? So that 359 degrees and 1 degree are neighbours.

This topic has more abbreviations than any other. Three of them should stay in the memory: DQN, PPO, SAC.`,
  );
  await D.fit(s, G + P + 'topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a neural network with changing colours of neurons and connections while it controls the arm');

  s = D.slide(
    'Text left',
    'A table is too small for a robot with many joints',
    [
      'Our arm has two measured values. Many robots have ten times as many.',
      'Cut each value into only ten pieces, and count the cells.',
      'And what our table learns at 29 degrees does not help it at 31 degrees.',
      'We need something that **guesses between** the places it has seen.',
    ],
    `TOO MANY CELLS (3 min)
The number of cells is 10 to the power of the number of values. Let them calculate: at 1,000 visits per second, how long does the robot arm with speeds need to see each cell once? 10^12 / 1000 = 10^9 seconds = 32 years.

THE NAME is curse of dimensionality. It comes from Richard Bellman, who also gave his name to the equation behind Q-learning.

"GUESSES BETWEEN" is called generalisation. It is the reason for networks. It also brings new problems: if you change the network at 30 degrees, it changes a little at 200 degrees, too. In a table a correction changes one cell only. (The neighbours learn from it later, when the arm passes through them.)

THE LAST ROW is the humanoid of D2.2, with 78 measured values.`,
  );
  D.table(
    s,
    [
      ['Robot', 'Values', 'Cells', 'Time, at least'],
      ['Weak arm: angle, speed', '2', '100', '0.1 seconds'],
      ['Robot arm: 6 angles', '6', '1,000,000', '17 minutes'],
      ['Robot arm: angles, speeds', '12', '10¹²', '**32 years**'],
      ['Humanoid of D2.2', '78', '10⁷⁸', 'impossible'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.85, 0.95, 1.35, 1.88], fs: 16.5, rowH: [0.5, 0.68, 0.68, 0.68, 0.68], align: ['left', 'center', 'right', 'right'] },
  );
  key(s, 'A **table** learns every place alone. A **network** also changes its guess for the neighbours.', 5.7, 5.05, 7.03, 1.3);
  src(s, `Time: 1,000 new cells per second. 78 values: ${cites('hu2026humanoid')}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'A network: numbers in, sums, numbers out',
    [
      'A **neural network** is a long calculation with many adjustable numbers, the **weights**. It is built from layers of **neurons**: each one multiplies its inputs by weights, adds them and bends the sum.',
      '**Training** means: show an example, compare the output with the right answer, and change every weight a little. The **gradient** says in which direction the error grows fastest. Training goes the opposite way.',
      'The open points were never shown. The curve goes through them, too.',
    ],
    `WHAT IS A NETWORK (4 min)
Whoever has heard D0 knows this. For the others this slide is enough.

THE ANIMATION is a real training: a network with one input value, the angle of the arm at rest, learns how many points will follow. The filled points are the examples, the open ones were kept back. The error at the open points after 3,000 steps is 0.10, at the filled points 0.08; before the training it was 4.8. The drawing of the network on the left is simplified.

GRADIENT in one picture: you stand on a hillside in fog. You feel with your feet where it goes up most steeply: this is the gradient. If you want to go down (less error), you make a small step the opposite way. If you want to go up (more points), you follow it. The second case comes with the policy gradient.

BENT: after each sum comes a curved function. Without it the whole network would be one straight line.

Ask: "Where would you not trust the curve?" Outside the points. A network also gives an answer there, and it does not say that it is only a guess.`,
  );
  await fig(s, G + P + 'topic6_fit.gif', 'Animation: a small network on the left, on the right its curve moves onto the example points during training', {
    cap: 'A real training with 3,000 steps.',
    key: 'The network guesses **between** the examples. Far away from them it guesses, too, without a warning.',
  });

  s = D.slide(
    'Text left',
    'DQN: a network instead of the table',
    [
      'The state goes in, and three numbers come out: one Q-value for each action. The rule of learning stays the same.',
      'This method is called **DQN**, deep Q-network. The left map is our table, the right one the network.',
      'Both bring the arm to the top. The network has no empty cells and no noise. It fills every place with a guess.',
      'DQN became famous in 2015: the same method learned 49 video games from the picture on the screen.',
    ],
    `DQN (3 min)
SOURCE: V. Mnih and others, "Human-level control through deep reinforcement learning", Nature, 2015. 49 Atari games, one network trained separately for each game, with the same settings.

OUR NETWORK: two hidden layers with 64 neurons, 4,611 weights: 3 x 64 + 64, 64 x 64 + 64, 64 x 3 + 3.

COMPARE THE TWO MAPS with the students: the diagonal at the top is the same. In the corners the network looks very sure. But it has seen as little there as the table. The table shows missing knowledge as noise or white cells. The network hides it.

Ask: "Which map would you rather have in a robot next to people?" There is no simple answer. With the table you see where it is blind.`,
  );
  await D.fit(s, A + P + 'topic6_netmap.png', 5.7, 1.35, 7.03, 3.2, 'Two policy maps: the table with noisy cells, the network with smooth regions');
  key(s, 'A table shows where it knows nothing. A network does not show it.', 5.7, 4.8, 7.03, 1.2);
  src(s, `Video games: ${cites('mnih2015')}. Maps: ${OWN[0].toLowerCase() + OWN.slice(1)}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'The network needs a fifth of the practice',
    [
      'We gave the same arm to the table and to DQN, and we asked: after how many minutes of practice is the arm up for more than half of an exam?',
      'The middle one of 50 tables needs 28 minutes. The middle one of 30 networks needs 5.4 minutes.',
      'One reason: an experience at 29 degrees also teaches the network something about 31 degrees.',
      'At the end **all 30** networks stand.',
    ],
    `DQN, MEASURED (3 min)
NUMBERS: table, 50 arms: first exam above one half after 14 to 36 minutes, the middle one 28. DQN, 30 arms: 4.6 to 6.7 minutes, the middle one 5.4. The exam came every 2 minutes for the table and every 25 seconds for DQN.

At the end (after 50 minutes of practice) all 30 networks stand in the exam. Of the 50 tables 48 have learned it after 100 minutes.

THE OTHER SIDE is computing: the table needs less than a second for a complete training. The 30 networks together need 16 seconds on a laptop, about half a second each. For large networks this becomes hours on a graphics card.

"PRACTICE" always means time of the arm, not time of the computer. Keep the two apart. They come back in the comparison of the three methods.`,
  );
  bar(s, ['Table (50 arms)', 'DQN (30 arms)'], [28, 5.4], ['5F6E7B', '0B8A8F'], 5.7, 1.35, 7.03, 3.1, 'Minutes of practice until the arm passes its exam (middle one)', 'Bar chart: table 28 minutes, DQN 5.4 minutes', { fmt: '0.0', max: 34, lf: 16 });
  big(s, 5.7, 4.65, 3.4, '14 to 36', 'minutes: fastest and slowest table', X.G, 1.4);
  big(s, 9.33, 4.65, 3.4, '4.6 to 6.7', 'minutes: fastest and slowest network', X.S, 1.4);
  src(s, `${OWN} Exam: up for more than half of ten seconds.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'DQN mixes old and new experiences',
    [
      'Neighbouring moments look almost the same. A network that sees 200 times “hanging down” forgets everything else.',
      'So every experience goes into a large store, the **memory**. For each step of learning the network gets a random handful from it.',
      'It is like a box of vocabulary cards: mix them, and use each card many times.',
      'Old experience is allowed, because DQN asks for the best next action and not for the one that was taken. Such methods are called **off-policy**.',
    ],
    `MEMORY (3 min)
The usual name is replay buffer. Our DQN remembers 60,000 decisions (50 minutes) and takes 64 of them for each step of learning.

TWO ADVANTAGES: the mixture, and the reuse. Each experience is used many times. That is why DQN needs so little practice.

MEASURED: if our DQN learns only from the newest 64 decisions, in their order, the arm needs 7.5 instead of 5.4 minutes. This arm forgives it. In larger problems the difference can be much larger.

Ask: "When does a memory hurt?" When the robot changes. If the gears are worn today and the memory is from last month, it contains old truths.

OFF-POLICY: the learner improves one way of acting (always the best action) with experience from another way of acting (an older policy, 10 percent random moves). Our table does this, too. The opposite is ON-POLICY: the learner improves the same policy that collected the experience, so old experience soon stops fitting. PPO, a few slides further, is on-policy.`,
  );
  {
    D.card(s, 5.7, 1.4, 7.03, 4.9);
    D.txt(s, 'The memory: 60,000 decisions', { x: 5.95, y: 1.5, w: 6.5, h: 0.45, fontSize: 18, bold: true, color: X.S });
    const cols = ['0B8A8F', '5B51B8', 'E4572E', 'F2A93B', '2E9E5B', '5F6E7B'],
      picked = { '0,7': 1, '1,2': 4, '2,10': 2, '3,5': 5 };
    for (let r = 0; r < 4; r++)
      for (let c = 0; c < 13; c++)
        s.addShape(S.roundRect, { x: 6.0 + c * 0.5, y: 2.1 + r * 0.5, w: 0.43, h: 0.43, rectRadius: 0.05, fill: { color: picked[`${r},${c}`] !== undefined ? cols[picked[`${r},${c}`]] : 'D5DBE0' }, line: { type: 'none' }, objectName: 'Memory' });
    D.line(s, 9.21, 4.2, 9.21, 4.75, { arrow: true, w: 4 });
    D.txt(s, 'a random handful', { x: 9.4, y: 4.28, w: 2.6, h: 0.36, fontSize: 16, color: X.G });
    [1, 4, 2, 5].forEach((q, i) => s.addShape(S.roundRect, { x: 7.75 + i * 0.75, y: 4.9, w: 0.62, h: 0.62, rectRadius: 0.06, fill: { color: cols[q] }, line: { type: 'none' }, objectName: 'Sample' }));
    D.txt(s, 'Our program learns from 64 of them at once.', { x: 5.95, y: 5.7, w: 6.5, h: 0.4, fontSize: 16, align: 'center' });
  }

  s = D.slide(
    'Text left',
    'DQN learns from a slow copy of itself',
    [
      'The network learns from its own guess for the next moment. If it changes at every step, its goal moves, too.',
      'So there are two networks. One learns. The other is a copy that follows slowly, by 1% per step. **The copy says what comes next.**',
      'We switched off both ideas, one after the other. Without the slow copy the arm needs 14.0 minutes instead of 5.4. Without both, only 16 of 30 arms stand at the end.',
    ],
    `SLOW COPY (4 min)
The usual name is target network.

A PICTURE: you shoot at a target that moves every time you shoot. With the slow copy the target stays almost still for a while.

MEASURED, 30 arms for each version, minutes until the first exam above one half (middle one; fastest and slowest):
complete: 5.4 (4.6 to 6.7), 30 of 30 stand at the end.
only the newest 64 decisions instead of a random handful: 7.5 (5.4 to 10.4), 30 of 30.
without slow copy: 14.0 (8.3 to 17.9), 30 of 30.
without both: 19.6 (10.8 to 33.3), 16 of 30.

"ONLY THE NEWEST 64" still uses each decision about 16 times: 4 new ones come in and 4 old ones go out at every step. So this line tests the mixing, not the reuse.

It is a small problem with two state values. In large problems a DQN without both ideas often does not learn at all.

D2.G4 has the formula and the reasons why this kind of learning can diverge.`,
  );
  {
    const k = ['dqn', 'dqn_no_memory', 'dqn_no_slow', 'dqn_neither'];
    bar(s, ['complete DQN', 'only the newest 64', 'without slow copy', 'without both'], k.map((q) => NET[q].median), ['0B8A8F', '7FB9BC', 'F0A090', 'E4572E'], 5.7, 1.35, 7.03, 3.5, 'Minutes of practice until the arm passes its exam', 'Bar chart: complete 5.4 minutes, only the newest 64 decisions 7.5, without slow copy 14.0, without both 19.6', { fmt: '0.0', max: 24, lf: 16 });
  }
  key(s, 'The first three versions: 30 of 30 arms stand at the end. Without both: **16 of 30**.', 5.7, 5.05, 7.03, 1.1);
  src(s, `${OWN} Middle one of 30 arms.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G4', 'DQN in detail');

  s = D.slide(
    'Text left',
    'Three buttons are not enough for twelve motors',
    [
      'DQN calculates one number for each action. This works for a short list of actions, as in a video game.',
      'A motor has no buttons. It takes any torque between −2 and +2 Nm.',
      'Three steps for each of the 12 motors of a dog give 3¹² = 531,441 combinations. DQN would need one output for each.',
      'So we ask the network another question.',
    ],
    `FROM VALUES TO ACTIONS (3 min)
3 to the power of 12 = 531,441. Calculate it together: 3^2 = 9, 3^4 = 81, 3^8 = 6,561, 3^12 = 6,561 x 81.

TWO FAMILIES:
- Value methods: learn how good everything is; the action follows. (Q-learning, DQN)
- Policy methods: learn directly what to do. (Policy gradient, PPO)
- Many modern methods do both: an actor and a critic. (PPO in practice, SAC)

Ask: "How would you choose the best of infinitely many torques?" You cannot compare them one by one.`,
  );
  {
    D.card(s, 5.7, 1.4, 3.4, 4.0);
    D.card(s, 9.33, 1.4, 3.4, 4.0);
    D.txt(s, 'How good is each one?', { x: 5.9, y: 1.5, w: 3.05, h: 0.45, fontSize: 18, bold: true, color: X.S });
    D.txt(s, 'What shall I do?', { x: 9.53, y: 1.5, w: 3.05, h: 0.45, fontSize: 18, bold: true, color: X.T });
    [
      ['−2 Nm', '−8.00'],
      ['0 Nm', '−8.07'],
      ['+2 Nm', '−7.88'],
    ].forEach((q, i) => {
      const y = 2.15 + i * 0.75;
      s.addShape(S.roundRect, { x: 5.95, y, w: 2.9, h: 0.6, rectRadius: 0.08, fill: { color: i === 2 ? X.S : 'D5DBE0' }, line: { type: 'none' }, objectName: 'Button' });
      D.txt(s, q[0], { x: 6.1, y, w: 1.3, h: 0.6, fontSize: 17, bold: true, valign: 'middle', color: i === 2 ? X.W : X.INK });
      D.txt(s, q[1], { x: 7.4, y, w: 1.3, h: 0.6, fontSize: 17, valign: 'middle', align: 'right', color: i === 2 ? X.W : X.INK });
    });
    D.txt(s, 'Take the largest number.', { x: 5.95, y: 4.6, w: 2.95, h: 0.6, fontSize: 16.5 });
    box(s, '+1.35 Nm', '', 9.75, 2.6, 2.55, 0.95, X.T, { fs: 24 });
    D.txt(s, 'The network gives the torque directly.', { x: 9.58, y: 4.6, w: 2.95, h: 0.7, fontSize: 16.5 });
  }
  key(s, 'Do not ask: “How good is each action?” Ask: **“What shall I do?”**', 5.7, 5.6, 7.03, 1.0);

  s = D.slide(
    'Text left',
    'The answer is a bell curve',
    [
      'The network does not give one torque. It gives a **bell curve**: about this much, and so unsure am I.',
      'The robot draws its action from the curve. So it tries new things all the time, and its tries stay close to what already works.',
      'Early in the training the curve is wide. Later it becomes narrow.',
      'After the training the robot takes the middle of the curve.',
    ],
    `THE BELL CURVE (3 min)
The network gives the middle, and a second number gives the width. Mathematicians call it a normal distribution with mean and standard deviation.

With twelve motors there are twelve bell curves: twelve middles and twelve widths, 24 numbers instead of 531,441. In SAC the network gives both. In our PPO the width is one learned number that is the same in all states.

THE LIMIT: a bell curve has no end, a motor has one. The programs therefore draw a number from the curve and squeeze it into -2 to 2 Nm (with a tanh, D2.G8).

Ask: "What is the advantage compared with one completely random action in ten?" The tries stay close to what works. A beginner at basketball varies the throw a little; he does not throw backwards every tenth time.

The two curves are examples, not measured.`,
  );
  {
    const t = Array.from({ length: 81 }, (_, i) => -2 + i * 0.05),
      g = (m, w) => t.map((v) => Math.exp(-0.5 * ((v - m) / w) ** 2) / (w * Math.sqrt(2 * Math.PI)));
    lines(s, t, [['early in the training', g(0.2, 0.8), 'p'], ['late in the training', g(1.35, 0.25), 't']], 5.7, 1.35, 7.03, 4.0, {
      title: 'How often is each torque tried?',
      xt: 'torque (Nm)',
      x0: -2,
      x1: 2,
      xu: 1,
      lo: 0,
      hi: 2,
      unit: 1,
      fmt: '""',
      alt: 'Two bell curves over the torque: a wide one early in training and a narrow one at 1.35 newton metres late in training',
    });
  }
  key(s, 'One bell curve for each motor: 12 motors, 12 curves.', 5.7, 5.6, 7.03, 0.8);
  src(s, 'Two examples, drawn, not measured.', 5.7, 6.55, 7.03);

  s = D.slide(
    'Text left',
    'Do more of what worked',
    [
      'How do we teach a bell curve? Throw eight balls. Some land closer to the basket than usual: green. Some land further away: red.',
      'Now move the curve **towards the green throws and away from the red ones**. Then throw again.',
      'This rule is called the **policy gradient**. It works for one number and for a network with millions of weights.',
      'In the first rounds all balls miss. Still the rule finds the direction: some misses are smaller than others.',
      'α is the size of the step.',
    ],
    `POLICY GRADIENT (5 min)
The animation is a real calculation: throw strength from a bell curve, eight throws per round, points for being close to the basket. It is simplified: "usual" is the mean of the eight throws, the results are divided by their spread, and the width shrinks by a fixed rule when the throws become good. D2.G5 calculates the exact rule.

READ THE FORMULA: the middle of the curve moves by alpha times the average of (result minus usual result) times (throw minus middle). Two throws on the board: middle 3.0. Throw 3.4 gives 0.8 points, throw 2.6 gives 0.2. Usual result: 0.5. First: +0.3 x +0.4 = +0.12. Second: -0.3 x -0.4 = +0.12. Both say: stronger!

"MINUS USUAL RESULT" is important. If all results are positive and we leave it out, every throw pulls the curve towards itself. D2.G5 measures how much noise this makes.

DEMONSTRATION with a paper ball and the waste bin: a student throws with closed eyes. After each throw the class says only a number from 0 to 10. No "left", no "stronger". Five to eight throws are enough to see learning by trying.

HISTORY: R. Williams, 1992, the algorithm REINFORCE.

THE WEAKNESS: after every change of the curve the old throws lose their value. They came from another curve. So this family needs much practice.`,
  );
  await fig(s, G + P + 'topic6_pg.gif', 'Animation: eight throws per round, the violet bell curve moves until the balls land in the basket', {
    cap: 'Violet: the bell curve for the strength of the throw.',
    src: cites('williams1992'),
  });
  D.card(s, 5.7, 5.5, 7.03, 0.9);
  D.eq(s, P + 'eq_pg', 5.85, 5.5, { fs: 17, w: 6.75, h: 0.9 });
  D.deeper(s, 'D2.G5', 'The policy gradient');

  s = D.slide(
    'Text left',
    'Better than usual? A critic knows',
    [
      'Minus five points. Is that good? For an arm at the bottom it is very good. For an arm that already stands it is bad.',
      'So a second network learns how many points are **usual** in each situation. It is called the **critic**. The network that acts is the **actor**.',
      'After every action we ask: was it better than usual? The difference is the **advantage**.',
      'V(s): usual points in the old state. V(s′): in the new state.',
    ],
    `ACTOR AND CRITIC (4 min)
READ THE FORMULA: V(s) is what the critic calls usual in state s. V(s') is the same for the next state. r is the reward, gamma the patience.

One step gives only an estimate of the advantage: the critic can be wrong, and chance plays a part. That is why the formula has a wavy equals sign. The exact definition is in D2.G6.

After the training the robot needs only the actor.

THE EXAMPLE: usual for this place: -6.0. The arm does something, gets -0.40, and comes to a place where -5.0 is usual. Advantage: -0.40 + 0.95 x (-5.0) - (-6.0) = -0.40 - 4.75 + 6.0 = +0.85. Better than usual. Do it more often.

It is the surprise of D2.1 again, now used for the actor.

Ask: "What if the critic is wrong?" Then the actor learns wrong things for a while. The critic learns from the same experiences and gets better, too.

SPORTS: a coach does not only say "you needed 12 seconds". The coach says "that was faster than usual for you". The first is a reward, the second an advantage.

HIDDEN KNOWLEDGE: the critic is needed only in the simulator. So it may see friction, exact heights and the mass of the load.`,
  );
  {
    box(s, 'Actor', 'What shall I do?', 5.7, 1.5, 2.5, 1.1, X.A, { fs: 20, fs2: 15 });
    box(s, 'World', 'reward and new state', 10.23, 1.5, 2.5, 1.1, X.DK, { fs: 20, fs2: 15 });
    box(s, 'Critic', 'What is usual here?', 7.96, 3.6, 2.5, 1.1, X.T, { fs: 20, fs2: 15 });
    D.line(s, 8.3, 2.05, 10.13, 2.05, { arrow: true, w: 4, color: X.A });
    D.txt(s, 'action', { x: 8.6, y: 1.62, w: 1.3, h: 0.35, fontSize: 15, align: 'center', color: X.G });
    D.line(s, 11.4, 2.7, 10.55, 4.05, { arrow: true, w: 4, color: X.G });
    D.line(s, 7.86, 4.05, 6.95, 2.7, { arrow: true, w: 4, color: X.T });
    D.txt(s, 'advantage', { x: 5.85, y: 3.3, w: 1.45, h: 0.35, fontSize: 15, color: X.G });
    D.card(s, 5.7, 5.0, 7.03, 1.5);
    D.eq(s, P + 'eq_adv', 5.95, 5.08, { fs: 20, w: 6.5, h: 0.65 });
    D.eq(s, P + 'eq_advn', 5.95, 5.75, { fs: 19, w: 6.5, h: 0.65 });
  }
  D.deeper(s, 'D2.G6', 'Advantage estimation');

  s = D.slide(
    'Text left',
    'PPO: small steps, because a policy can break',
    [
      'After one too large step of learning a robot can forget how to walk. Then all new experiences are about falling.',
      '**PPO** has a brake. If a good action is already 20% more frequent than before, making it still more frequent brings no gain.',
      'This makes a break less likely. It does not exclude it.',
      'PPO learns from **fresh** experiences only, so it needs much practice.',
    ],
    `PPO (3 min)
THE QUESTION BEHIND THE BRAKE: how much more often would I take this action now than before? For bad actions it is the other way round; both cases are on the next slide.

PPO = proximal policy optimization, J. Schulman and others, 2017. "Proximal" means near: the new policy stays near the old one. The study of the walking robots and the humanoid study of 2026 both use it.

THE CIRCLE: collect experiences with the present policy, for example 24 decisions of each of 4,096 robots. Improve the policy with them in a few small steps, never far from the old one. Throw the experiences away. Again.

Ask: "Where do you know this idea from?" Software: small changes, tests after each one.

WHY SIMULATORS FIT: fresh experience is cheap there. With 4,096 copies, throwing data away does not hurt.

ON-POLICY is the word for methods that improve the same policy that collected the experience.

THE BRAKE IS SOFT: in our own test 7 of 30 PPO arms do not stand at the end.`,
  );
  {
    const B = [
      ['1  Collect', 'fresh experiences with the present policy', X.S],
      ['2  Improve', 'the policy, but only by a small step', X.T],
      ['3  Throw away', 'the experiences, and start again', X.G],
    ];
    B.forEach((r, i) => {
      box(s, r[0], r[1], 6.6, 1.5 + i * 1.3, 5.2, 0.98, r[2], { fs: 20, fs2: 16 });
      if (i < 2) D.line(s, 9.2, 2.51 + i * 1.3, 9.2, 2.77 + i * 1.3, { arrow: true, w: 4 });
    });
    D.line(s, 11.85, 4.6, 12.4, 4.6, { w: 4 });
    D.line(s, 12.4, 4.6, 12.4, 1.98, { w: 4 });
    D.line(s, 12.4, 1.98, 11.88, 1.98, { arrow: true, w: 4 });
  }
  key(s, 'In a fast simulator fresh experience is cheap. PPO fits there.', 5.7, 5.35, 7.03, 1.05);
  src(s, cites('schulman2017'), 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'The limit of PPO for good and for bad actions',
    [
      'Across: how often the new policy takes an action, compared with the old one. 1 means: as often as before.',
      '**Better than usual** (teal): more often is rewarded, up to 1.2. After that the line is flat.',
      '**Worse than usual** (orange): less often is rewarded, down to 0.8. After that the line is flat.',
      'The user chooses the 20%. With 5% our arm learns slowly. Without a limit **none** of 30 arms learns.',
    ],
    `BOTH SIGNS (5 min)
READ THE CHART: up is good for the learner. The learner moves along a line as long as it rises in its direction.

TEAL, advantage +1: moving to the right (more often) brings gain until 1.2. Then no further gain: no reason to go on in this round.
ORANGE, advantage -1: moving to the left (less often) brings gain until 0.8. Then flat.

AND THE WRONG DIRECTION? If a bad action has become MORE frequent, to the right on the orange line, there is no flat part. The line keeps falling, and the learner is pushed back with full strength. The same for a good action that became rarer. So the brake works only for steps in the wanted direction. All four cases are in D2.G7.

THE 20 PERCENT: the authors compared 0.1, 0.2 and 0.3 in their paper, 0.2 was best in their tests. In OUR test, 30 arms each, middle one until the first good exam: limit 5%: 62 minutes, 10%: 43, 20%: 34, 40%: 50 and only 6 of 30 stand at the end, no limit: no arm ever passes.

THEN new experiences are collected, and the comparison starts again at 1.`,
  );
  {
    const t = Array.from({ length: 49 }, (_, i) => 0.4 + i * 0.025);
    lines(s, t, [['action better than usual', t.map((r) => Math.min(r, 1.2)), 's'], ['action worse than usual', t.map((r) => -Math.max(r, 0.8)), 'a']], 5.7, 1.35, 7.03, 4.15, {
      title: 'Gain of the learner',
      xt: 'how often now, compared with before (1 = as often)',
      x0: 0.4,
      x1: 1.6,
      xu: 0.2,
      lo: -1.6,
      hi: 1.6,
      unit: 0.8,
      fmt: '0.0',
      alt: 'Line chart: for a good action the gain rises up to a ratio of 1.2 and is flat afterwards; for a bad action it is flat below 0.8 and falls above it',
    });
  }
  key(s, 'The flat parts say: for this action it is far enough in this round.', 5.7, 5.65, 7.03, 0.8);
  src(s, `Rule: ${cites('schulman2017')}. Tests: ${OWN[0].toLowerCase() + OWN.slice(1)}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G7', 'PPO: all four cases');

  s = D.slide(
    'Text left',
    'SAC: points for staying undecided',
    [
      '**SAC** gives points for two things: for the result, and for **not being too sure**. If two actions are almost equally good, it keeps both alive.',
      'The **temperature** says how much the second part counts. Hot: the robot tries a lot. Cold: it decides.',
      'Like DQN, SAC has a memory and uses each experience many times. So it needs **little practice**, but more computing for each step.',
      'When a real robot has to practise, a try is expensive. SAC fits there.',
    ],
    `SAC (4 min)
SAC = soft actor-critic, T. Haarnoja and others, 2018. "Soft" means: not only the best action counts.

AN EXAMPLE for the sentence under the chart: "undecided" is measured by the entropy. Two ways with 50 percent each: 0.69. With 95 and 5 percent: 0.20. With the temperature 0.4 the first policy gets 0.28 extra points, the second one 0.08: a difference of 0.2. But the second one takes the better way in 95 instead of 50 percent of the cases, so it wins only 0.45 times the advantage of this way. The two policies are equal if the better way brings 0.44 points more (0.45 x 0.44 = 0.2). Nothing jumps at this value: the best mixture changes smoothly, as THE CHART shows.

THE CHART: two ways around a tree, the right one is slightly better. Hot: both ways are used often. Cold: almost only the better one. The curves are calculated: the probability is proportional to exp(value / temperature).

WHY IS IT GOOD TO STAY UNDECIDED? If one way is blocked tomorrow, the robot still knows the other. And it keeps trying where it does not matter much.

THE SAME FORMULA describes the energy of atoms in a gas (Boltzmann). In language models the same number is called temperature, too. Hot: surprising words. Cold: always the most probable word.

REAL ROBOTS: the authors let a small four-legged robot learn to walk in about 2 hours of real training, without a simulator.`,
  );
  {
    const t = Array.from({ length: 121 }, (_, i) => -90 + i * 1.5);
    const v = (a) => 0.9 * Math.exp(-(((a + 40) / 20) ** 2)) + 1.0 * Math.exp(-(((a - 40) / 20) ** 2));
    const p = (T) => {
      const e = t.map((a) => Math.exp(v(a) / T)),
        m = e.reduce((x, y) => x + y) * 1.5;
      return e.map((q) => (q / m) * 100);
    };
    const c = p(0.05);
    lines(s, t, [['hot: both ways stay alive', p(0.4), 'p'], ['cold: almost only the better one', c, 't']], 5.7, 1.35, 7.03, 4.15, {
      title: 'How often is each direction tried?',
      xt: 'direction in degrees: left of the tree, right of the tree',
      x0: -90,
      x1: 90,
      xu: 30,
      xf: '0',
      lo: 0,
      hi: Math.ceil(Math.max(...c)),
      unit: 2,
      fmt: '""',
      alt: 'Line chart: at high temperature two similar hills at minus 40 and plus 40 degrees, at low temperature mostly one high hill at plus 40 degrees',
    });
  }
  key(s, 'SAC counts: **points + temperature × how undecided it is**', 5.7, 5.65, 7.03, 0.8);
  src(s, cites('haarnoja2018'), 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G8', 'SAC in detail');

  s = D.slide(
    'Text left',
    'Same arm: 3, 5 and 34 minutes of practice',
    [
      'All three methods get the weak arm, and all their networks have two layers of 64 neurons. We trained 30 arms with each.',
      '**SAC: 2.9 minutes. DQN: 5.4. PPO: 34.** The two with a memory need much less practice.',
      'But look at the clock on the wall. In PPO 16 arms practised at once. With thousands of copies half an hour of practice takes a moment.',
      'PPO is also less steady here: at the end 23 of its 30 arms stand.',
    ],
    `OUR COMPARISON (4 min)
Own small programs, two hidden layers of 64 neurons, 30 arms for each method, reward "height", patience 0.95. Minutes until the first exam above one half, middle one (fastest to slowest):
SAC 2.9 (2.5 to 3.3), 30 of 30 stand at the end.
DQN 5.4 (4.6 to 6.7), 30 of 30.
PPO 33.6 (25.6 to 49.6), 23 of 30 after 333 minutes. Five of the other seven turn through the top again and again.

COMPUTING on the laptop, 30 arms together: DQN 16 s, SAC 38 s, PPO 46 s.

LIMITS OF THIS TEST: one tiny problem, one set of settings per method, no long search. DQN chooses among three torques, SAC and PPO use any torque between -2 and 2 Nm. SAC has three networks that learn, PPO two, DQN one (D2.G4). Do not conclude "SAC is better than PPO". The result fits the idea that using old experience again saves practice. It does not prove it, because the methods differ in more than this.

THE LINES END where our tests ended: SAC after 25 minutes, DQN after 50. PPO was trained for 333 minutes; the chart shows the first 60.

TWO MEASURES: sample efficiency counts decisions, wall-clock time counts hours. With a real robot the first matters, with a simulator the second.`,
  );
  {
    const t = Array.from({ length: 61 }, (_, i) => i),
      f = (k) => t.map((m) => (m <= NET[k].minutes[NET[k].minutes.length - 1] ? at(NET[k].minutes, pc(NET[k].mean), m) : null)); // no line where nothing was measured
    lines(s, t, [['SAC', f('sac'), 't'], ['DQN', f('dqn'), 's'], ['PPO', f('ppo'), 'a']], 5.7, 1.35, 7.03, 4.15, {
      title: 'Share of the exam in which the arm is up (%), average of 30 arms',
      xt: 'minutes of practice',
      xu: 10,
      xf: '0',
      lo: 0,
      hi: 100,
      unit: 25,
      alt: 'Line chart: SAC reaches 85 percent after about 5 minutes and ends at 25 minutes, DQN after about 8 minutes and ends at 50, PPO after about 55 minutes',
    });
  }
  key(s, 'Practice of the robot and time on the clock are two different measures.', 5.7, 5.65, 7.03, 0.8);
  src(s, `${OWN} Tests ended after 25 (SAC), 50 (DQN) and 333 minutes (PPO).`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G14', 'How many runs?');

  s = D.slide(
    'Title only',
    'Three questions before you choose a method',
    null,
    `THREE QUESTIONS (3 min)
Ask the questions for a robot of your own choice, or let the students bring one.

1. BUTTONS OR NUMBERS? A short list of actions: DQN is possible. Torques, angles, speeds: PPO or SAC.
2. CHEAP OR EXPENSIVE? A fast simulator: PPO, because fresh experience costs almost nothing. A real robot: SAC and its relatives, because each experience is used many times.
3. IS IT KNOWN ALREADY? If somebody can show it, start with demonstrations (part 2). If somebody can write it down, write it down.

The third question is the one that beginners forget.`,
  );
  {
    const q = [
      ['Buttons or numbers?', ['A short list of actions: **DQN** is possible.', 'Torques or angles: **PPO** or **SAC**.'], X.S],
      ['Is a try cheap or expensive?', ['Cheap, in a fast simulator: **PPO**.', 'Expensive, on a real robot: **SAC**, with a memory.'], X.A],
      ['Is the skill known already?', ['Somebody can show it: copy first (part 2).', 'Somebody can write it down: no learning needed.'], X.T],
    ];
    q.forEach((r, i) => {
      const y = 1.4 + i * 1.7;
      D.card(s, 0.6, y, 12.13, 1.5);
      D.dot(s, 0.9, y + 0.35, 0.8, r[2], String(i + 1), { fs: 26 });
      D.txt(s, r[0], { x: 2.0, y, w: 4.3, h: 1.5, fontSize: 22, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: 6.4, y, w: 6.1, h: 1.5, fontSize: 19, valign: 'middle', paraSpaceAfter: 6 });
    });
  }

  s = D.slide(
    'Title only',
    'Which method for which robot?',
    null,
    `WHICH ONE (4 min)
Cover the right column and let the students choose with the three questions.

DOG: cheap simulator, twelve target angles: PPO.
PLUG INTO A SOCKET on a real arm: relatives of SAC plus demonstrations and corrections by a person. The study HIL-SERL needed 1 to 2.5 hours on the real robot for most of its tasks; see D2.8.
WAREHOUSE: "which robot takes which order" is a decision with a few choices.
MOVE A BOX from A to B: a planner does it (B2, C5). A good engineer also knows when not to use the new tool.

PROGRAM LIBRARIES (December 2026): Stable-Baselines3 to use, CleanRL to read (each method in one file). For walking robots with many copies the simulators bring their own PPO programs.`,
  );
  D.table(
    s,
    [
      ['Task', 'Actions', 'A try is ...', 'Good first choice'],
      ['Robot dog learns to walk', '12 angles', 'cheap: thousands of copies in a simulator', '**PPO**'],
      ['Real arm puts a plug into a socket', '6 numbers', 'expensive: a real arm, a real socket', '**SAC**, with demonstrations'],
      ['Which robot takes the next order?', 'a short list', 'cheap, in a simulated hall', '**DQN**, or a classical planner'],
      ['Our weak arm', '3 torques', 'cheap', 'a **table** is enough'],
      ['Move a box from A to B', '6 numbers', 'not needed', '**no learning:** a planner knows it'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.9, 1.6, 3.5, 3.13], fs: 17.5, rowH: [0.5, 0.82, 0.82, 0.82, 0.82, 0.82] },
  );
  src(s, `Programs to start with: ${cites('raffin2021', 'huang2022')}`, 0.6, 6.5);

  const list4 = (s, L, from, col) =>
    L.forEach((r, i) => {
      const y = 1.4 + i * 1.28;
      D.card(s, 0.6, y, 12.13, 1.13);
      D.dot(s, 0.85, y + 0.24, 0.65, col, String(from + i), { fs: 21 });
      D.txt(s, r[0], { x: 1.8, y, w: 4.7, h: 1.13, fontSize: 20, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: 6.6, y, w: 5.95, h: 1.13, fontSize: 17.5, valign: 'middle' });
    });
  s = D.slide(
    'Title only',
    'It does not learn: look at the task first',
    null,
    `CHECKLIST, FIRST HALF (3 min)
Sooner or later most students with a project in this field stand here. The list is in the order in which we would look.

1. CAN IT BE SOLVED AT ALL? Write a simple program by hand, or let a person steer. For the weak arm: push in the direction of motion. It reached the top in 1.45 seconds. So the motor is strong enough.
2. LOOK AT THE ROBOT. Many mistakes in a reward are visible in ten seconds of film.
3. THE REWARD: print every term separately. Which term makes almost the whole sum?
4. THE GOOD PLACE: if the robot never reaches it, it cannot learn that it is good. Then help: higher start values, more trying, an easier task first, or demonstrations.

OUR OWN CASE: the weak arm did not learn at the beginning. We tried finer cells and other values of gamma. The reason was number 4: the start values were too low (see the slide on start values). Number 1 had shown that the task was possible, so we knew that the mistake was in the learning.`,
  );
  list4(
    s,
    [
      ['Can the task be solved at all?', 'Steer by hand, or write a simple rule first.'],
      ['What does the robot do?', 'Watch it. A film often shows more than the learning curve.'],
      ['Which term of the reward wins?', 'Print each term. Perhaps one of them makes almost the whole sum.'],
      ['Does it ever reach the good place?', 'If it never does, it cannot learn that the place is good.'],
    ],
    1,
    X.A,
  );

  s = D.slide(
    'Title only',
    'It does not learn: then look at the learning',
    null,
    `CHECKLIST, SECOND HALF (3 min)
5. THE NUMBERS that go into a network should lie between about -1 and 1. An angle goes in as sine and cosine.
6. TIME: think of gamma in seconds. If the robot decides 50 times per second, gamma 0.95 means less than half a second (20 steps of 20 ms). Delay belongs to the state (last commands).
7. SEVERAL RUNS: perhaps the method works and you had bad luck. In our PPO test 23 of 30 arms are good at the end. If you train only one, you see a bad one in about one of four cases.
8. ONLY THEN another algorithm.

Ask: "Why is number 8 so popular?" Because it is easy to install another library, and hard to look at your own reward.`,
  );
  list4(
    s,
    [
      ['Are the inputs of similar size?', 'All of them between about −1 and 1, angles as sine and cosine.'],
      ['Do the times fit?', 'Patience in seconds, decisions per second and delay belong together.'],
      ['Was it bad luck?', 'Train at least five times with different random numbers.'],
      ['Only now: another algorithm', 'Often the reason was one of the first seven.'],
    ],
    5,
    X.S,
  );

  // ════════════════ D2.7
  D.section('D2.7 Rewards and old recordings', 'D2.7');

  s = opener(
    'D2.7',
    'You get what you ask for',
    ['Somebody thought: “It must swing, so let us give points for speed.” The arm gets its points. It turns, and turns, and turns.'],
    'About 36 minutes',
    `TRANSITION (1 min)
The arm on the right is well trained. It is not broken. It gets points for speed, and it found the best way to get them.

Ask: "Whose mistake is it?" The answer is the topic: the person who wrote the reward.

(The movement is the real learned policy with the reward "speed". The clock shows for how long it has been turning.)

CONNECTION: goals for people have the same problem. A company pays programmers per line of code. What happens?`,
  );
  await D.fit(s, G + P + 'topic7_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: an arm spins round and round, a clock counts the seconds');

  s = D.slide(
    'Text left',
    'Three rewards, three behaviours',
    [
      'Same arm, same program, the same 100 minutes of practice. Only the reward and the start values differ.',
      '**Speed counts:** it turns for ever.',
      '**Only the top counts**, and the table starts with −20: after every try the number is −20 again, so all moves look the same. It never learns that the top is good.',
      '**Height counts**, and new things look good: it stands.',
    ],
    `THREE REWARDS (4 min)
In the exercise, measured in Webots: 43.7 turns in 20 seconds with the reward "speed" (SEED 5).

THE MIDDLE ARM: reward "top" and start value -20. Every try below the top gives -1 + 0.95 x (-20) = -20, the start value again. In our 50 arms not one of the 2,700 numbers ever changed. When all three numbers are equal, the program takes the first move, -2 Nm. So this arm pushes steadily to one side, swings a little and ends about 34 degrees from the bottom, like the arm on slide 5, left.

Let the students describe what they see before you explain. Then ask: "Which of the three has the best learning curve?" The first one: its points rise quickly and without jumps. A rising curve says only that the arm gets more points.

RULE: look at the robot, and then at the curve.`,
  );
  await fig(s, G + P + 'topic7_says.gif', 'Animation: three arms, the first spins, the second hangs, the third stands', {
    cap: 'Three trained arms. Only the last one does what we meant.',
    key: 'All three follow their reward. The first two fail for **different** reasons.',
    src: 'Three trainings of the exercise program (SEED 5).',
  });

  s = D.slide(
    'Text left',
    'A wrong wish or a silent wish?',
    [
      'We trained 50 arms for each reward. There are two different problems.',
      '**A wrong wish:** the points rise, and the robot does the wrong thing.',
      '**A silent wish:** the reward names the right goal, but the robot never finds it. The points stay flat.',
    ],
    `TWO PROBLEMS (3 min)
NUMBERS, 50 arms each, 100 minutes of practice:
- "speed": 0 of 50 stand, 48 of 50 turn round and round (middle one: 35 turns in 20 seconds). The other two swing to and fro.
- "top" with start value -20: 0 of 50 stand, none ever reached the top.
- "top" with start value 0: 44 of 50 have learned it. The middle one needs 30 minutes until the first good exam.
- "height" with start value 0: 48 of 50, 28 minutes.

The first problem is dangerous, because the curve looks good. The second costs time.

HELP AGAINST A SILENT WISH: signposts on the way (reward "height"), higher start values, an easier task first, starting near the goal, demonstrations.

D2.G3 explains which signposts do not change the best solution.`,
  );
  D.table(
    s,
    [
      ['Reward', 'New things look', 'Arms that stand', 'Problem'],
      ['speed', 'good', { t: '0 of 50, 48 turn', color: X.A }, 'the wish is wrong'],
      ['only the top', 'bad', { t: '0 of 50, all hang', color: X.A }, 'the wish is silent'],
      ['only the top', 'good', { t: '44 of 50', color: X.OK }, 'none'],
      ['height', 'good', { t: '48 of 50', color: X.OK }, 'none'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.5, 1.55, 2.05, 1.93], fs: 17, rowH: [0.75, 0.7, 0.7, 0.7, 0.7] },
  );
  key(s, 'A rising learning curve is not enough. Look at the robot.', 5.7, 5.2, 7.03, 1.1);
  src(s, OWN, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G3', 'Signposts in a reward');

  s = D.slide(
    'Text left',
    'The boat that never finished the race',
    [
      'In 2016 a research team trained a program on a video game with a boat race.',
      'The points of the game came from targets along the way. Arriving gave nothing extra.',
      'The boat found a quiet bay with three targets that came back again and again. It drove in circles there, hit other boats and caught fire.',
      'It got about **20% more points** than human players. It never finished the race.',
    ],
    `THE BOAT (3 min)
SOURCE: OpenAI, "Faulty reward functions in the wild", 21 December 2016. The game is CoastRunners. The drawing is our own; the original film is on the page of OpenAI.

Ask: "Did the program make a mistake?" No. It did what gave points. The researchers had assumed that points and arriving belong together.

THE NAME of this effect is reward hacking or specification gaming. A list of Google DeepMind (2020) collects about 60 examples. One of them: a robot hand gets points when the bottom face of a red block is high. It should put the block on another one. It turned the block upside down.

Ask: "What would be a better reward for the boat?" Points for arriving, or for progress along the track.`,
  );
  await fig(s, G + P + 'topic7_boat.gif', 'Animation: a boat drives in circles through three targets while the race track lies empty', {
    cap: 'Our own drawing of the story.',
    key: 'The easy number (points) replaced the real wish (win the race).',
    src: cites('openai2016', 'krakovna2020'),
  });

  s = D.slide(
    'Text left',
    'The hand that only looked as if it grasped',
    [
      'In another study people watched short films of a simulated hand. They only said which of two films looked better.',
      'The hand should grasp an object. It learned to stop **between the camera and the object**. In the film this looked like a grasp.',
      'The people were satisfied, and the object was never touched.',
      'The team added thick lines to the picture, so that people could judge the depth.',
    ],
    `THE HAND (3 min)
SOURCE: OpenAI and DeepMind, "Learning from human preferences", 13 June 2017; the study is Christiano and others, 2017.

DEMONSTRATION: hold your thumb in front of one eye so that it "touches" the lamp on the ceiling.

THE SAME IDEA as with the boat: what was measured ("looks good in the film") was not what was wanted ("holds the object").

Ask: "How could the team have noticed it earlier?" A second camera. Or a test without people: is the object higher than before?

Notice the difference from the boat: here the reward came from people, and it was wrong, too. People are also a measuring device with errors.`,
  );
  await fig(s, A + P + 'topic7_hand.png', 'Left: from the side the gripper is far in front of the ball. Right: in the camera picture it looks like a grasp', {
    cap: 'Our own drawing of the story.',
    key: 'People can be deceived, too, if they see only one picture.',
    src: cites('openai2017', 'christiano2017'),
  });

  s = D.slide(
    'Text left',
    'Find the loophole before the robot does',
    [
      'How could these two robots get many points **without** doing what we want?',
      'The general rule is **Goodhart’s law**: as soon as a number becomes the goal, it says less about what we wanted.',
      'Three habits help. Reward the result and not the way. Watch films. Look for the loophole yourself, before the training.',
    ],
    `LOOPHOLES (4 min)
Cover the last column. Read the reward, and let the students invent the loophole.

CLEANING ROBOT: it collects the dust, drops it and collects it again. Or it cleans where the most dust falls and leaves the rest.
DELIVERY ROBOT: it drives too fast, takes only the short ways, or puts the parcel down in front of the wrong door.

These two are examples for thinking, not reports.

GOODHART'S LAW: Charles Goodhart was an economist; he wrote in 1975 about numbers that a bank uses as targets. The short form that is quoted today comes from an article by the anthropologist Marilyn Strathern (1997) about grades for universities.

MORE EXAMPLES from life: a school that prepares only for the test. Likes. Steps per day, with the phone tied to a dog.`,
  );
  D.table(
    s,
    [
      ['The robot', 'gets points for', 'Better question'],
      ['Cleaning robot', 'grams of dust per hour', 'Is the floor clean at the end?'],
      ['Delivery robot', 'deliveries per hour', 'Did the right parcel arrive, and was the way safe?'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [1.75, 2.35, 2.93], fs: 17.5, rowH: [0.5, 1.0, 1.0] },
  );
  key(s, '**Your task:** find one loophole in each reward.', 5.7, 4.3, 7.03, 1.0, 19);
  src(s, `Goodhart’s law: ${cites('strathern1997')}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Which one is better, A or B?',
    [
      'Some wishes are hard to write down. What is a //friendly// walk? But when you see two walks, you can say which one is friendlier.',
      'So let people **compare** two short films. A program looks for a reward that explains the answers.',
      'In a study of 2017 about 900 answers, less than one hour of work, taught a simulated figure a backflip.',
    ],
    `PREFERENCES (4 min)
SOURCE: P. Christiano and others, 2017. 900 answers, less than an hour of a person, about 70 hours of simulated practice.

THE TABLE: the points of a film are the sum of the guessed rewards in it. The larger the difference, the more certain is the answer. The program changes the guessed reward until these percentages fit the real answers as well as possible. The formula behind the table is from Bradley and Terry, 1952; the ratings of chess players use the same one. It stands in D2.G3.

THE BEST KNOWN USE: chat programs. People compare two answers of a language model, a reward is fitted to their choices, and the model is trained with it. The name is RLHF, reinforcement learning from human feedback.

CLASSROOM: two students walk across the room, one friendly, one angry. The class votes. Then ask: "Write down the formula for friendly."`,
  );
  {
    [
      ['Film A', 5.7, X.A],
      ['Film B', 7.95, X.S],
    ].forEach((r) => box(s, r[0], '', r[1], 1.45, 2.05, 0.9, r[2], { fs: 20 }));
    box(s, 'A person', '“A is better”', 10.55, 1.45, 2.18, 0.9, X.DK, { fs: 18, fs2: 14 });
    D.line(s, 10.04, 1.9, 10.5, 1.9, { arrow: true, w: 4 });
    D.line(s, 11.64, 2.4, 11.64, 2.85, { arrow: true, w: 4 });
    box(s, 'A reward that explains the answers', '', 8.6, 2.9, 4.13, 0.85, X.T, { fs: 17 });
    D.line(s, 8.55, 3.32, 8.05, 3.32, { arrow: true, w: 4 });
    box(s, 'The robot practises', '', 5.7, 2.9, 2.3, 0.85, X.G, { fs: 16 });
    D.line(s, 6.75, 2.85, 6.75, 2.4, { arrow: true, w: 4 });
    D.txt(s, 'The usual rule for the fit:', { x: 5.7, y: 4.0, w: 7.03, h: 0.38, fontSize: 16 });
    D.table(
      s,
      [
        ['Points of A minus points of B', '0', '1', '3'],
        ['The person says “A”', '50%', '73%', '95%'],
      ],
      { x: 5.7, y: 4.5, w: 7.03, colW: [3.58, 1.15, 1.15, 1.15], fs: 17, rowH: [0.6, 0.65], align: ['left', 'center', 'center', 'center'] },
    );
  }
  src(s, `${cites('christiano2017')}. Rule: ${cites('bradley1952')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G3', 'The formula');

  s = D.slide(
    'Text left',
    'Fifty answers teach most weak arms to stand',
    [
      'We tried it with our arm. A judge compared two films of one second each: in which one is the weight higher on average?',
      'From the answers a program guessed a reward for every angle. Then the arm practised with the guessed reward.',
      'After 10 answers 27 of 50 arms learn to stand, after 50 answers 41. More answers help only a little.',
      'With the reward that the judge itself uses it is 49.',
    ],
    `PREFERENCES, MEASURED (3 min)
THE EXPERIMENT: the judge was a small program, not a person. It sees the angle in steps of 10 degrees and prefers the film with the higher mean height of these steps. So two films that are nearly equal can come in the wrong order: in our check about 60 of 10,000 pairs, all of them less than 1 cm apart. Films of one second with random pushes from random starting points. A reward with 36 numbers (one per 10 degrees) was fitted to the answers with the rule of the last slide. Neighbouring angles were asked to have similar numbers (details in D2.G3). Then 100 minutes of practice with this reward. 50 repetitions for each number of answers.

RESULTS, arms that have learned it: 0 answers: 0. 5: 17. 10: 27. 20: 34. 50: 41. 100: 43. 200: 47. "True reward" is the height in the same steps of 10 degrees, the rule of the judge: 49.

WHY DO SO FEW ANSWERS WORK? The arm does not need the exact reward. A rough one, with more points for most of the higher places, is often enough.

LIMIT: a real person gives more wrong answers, sometimes another answer to the same question, and gets tired. Our judge always gives the same answer.`,
  );
  {
    const k = ['5', '10', '20', '50', '100', '200'];
    bar(s, [...k, 'true reward'], [...k.map((q) => CMP.pref[q].good), CMP.pref['-1'].good], ['5B51B8'], 5.7, 1.35, 7.03, 4.0, 'How many of 50 arms have learned to stand?', 'Bar chart: with 5 answers 17 arms, 10: 27, 20: 34, 50: 41, 100: 43, 200: 47, with the true reward 49', { dir: 'col', lf: 15, max: 58, xt: 'number of answers' });
  }
  key(s, 'Comparing is easier than writing a formula, for people and for this program.', 5.7, 5.5, 7.03, 0.9);
  src(s, `${OWN} The judge was a program. True reward: height in steps of 10°.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'A language model can write the reward',
    null,
    `REWARD BY LANGUAGE MODEL (3 min)
Follow the circle: a person describes the task in one sentence. A language model writes the reward as a small Python function, 16 versions at once. All of them are tried in the simulator. The results (numbers, no films) go back to the language model, and it writes better versions. After five rounds the best one stays.

SOURCE: Y. J. Ma and others, "Eureka: Human-level reward design via coding large language models", 2024. Language model: GPT-4. In 29 simulated tasks the written rewards were better than those of human experts in 83 percent of the tasks. This is the result of the authors in their own tests.

WHY CAN IT WORK? The language model has read much code, also rewards. And writing many versions is patient work.

WHAT IT DOES NOT SOLVE: somebody must define success. If the measure of success is wrong, the loop finds loopholes faster than you.

Ask: "Which part of the circle would you check yourself?" The definition of success, and the films.

A GOOD PROJECT for students: a simulator, a language model, a loop. No robot needed.`,
  );
  {
    const Q = [
      ['A person', '“Turn the pen in the hand.”', 0.6, X.INK, 2.7],
      ['Language model', 'writes 16 rewards in Python', 3.9, X.T, 2.7],
      ['Simulator', 'trains 16 robots', 7.2, X.A, 2.4],
      ['Numbers', 'success, size of each term', 10.2, X.S, 2.53],
    ];
    Q.forEach((p, i) => {
      box(s, p[0], p[1], p[2], 1.6, p[4], 1.35, p[3], { fs: 20, fs2: 15 });
      if (i < 3) D.line(s, p[2] + p[4] + 0.06, 2.27, Q[i + 1][2] - 0.06, 2.27, { arrow: true, w: 4 });
    });
    D.line(s, 11.46, 3.0, 11.46, 3.6, { w: 4, color: X.S });
    D.line(s, 11.46, 3.6, 5.25, 3.6, { w: 4, color: X.S });
    D.line(s, 5.25, 3.6, 5.25, 3.02, { arrow: true, w: 4, color: X.S });
    D.txt(s, '“Term 2 was always zero. Write better ones.”', { x: 5.4, y: 3.7, w: 6.0, h: 0.4, fontSize: 17, color: X.G, align: 'center' });
    [
      ['29 tasks', 'in simulation, from walking to turning a pen', X.T],
      ['83%', 'of them: more success than with the reward of a human expert', X.OK],
      ['1 decision', 'stays with a person: what is success?', X.A],
    ].forEach((r, i) => big(s, 0.6 + i * 4.11, 4.5, 3.91, r[0], r[1], r[2], 1.6));
  }
  src(s, `Numbers: ${cites('ma2024')}, tests of the authors. The sentence in the middle is an example.`, 0.6, 6.5);

  s = D.slide(
    'Text left',
    'Old recordings: what was never tried looks good',
    [
      'A company has recorded its robot for a year. Can it train a better program from these recordings, without one new try? This is called **offline learning**.',
      'We recorded a trained arm for five minutes. It visited only a small part of the table.',
      'The actions that it never tried keep their start value. It is too high, and no experience corrects it. The learner takes the largest number, so it chooses exactly these actions.',
    ],
    `OLD RECORDINGS (4 min)
THE PICTURE: each cell that the recorded arm visited has a colour. White: never visited. In this recording 906 of the 2,700 pairs of cell and action occur; the middle one of 50 recordings has 785.

COMPARE WITH D2.1: there high start values were good, because the arm could try and find out. Here it cannot try. The same high value stays wrong for ever.

"The largest of several guesses" is dangerous whenever no experience checks it. The maximum finds the one guess that is wrong in the good direction.

THE GENERAL NAME: distribution shift or distribution mismatch. The learner is asked about situations and actions that are not in its data. It returns in part 2, when the robot copies a person.

WHERE IT MATTERS: medicine and traffic. There you have old recordings, and trying is not allowed.`,
  );
  await fig(s, A + P + 'topic7_offline.png', 'Map of the recorded data: only some cells were visited, mostly with a single action', {
    cap: 'Five minutes of a trained arm. White cells were never visited.',
    key: 'High start values help a learner that can try. They mislead a learner that cannot.',
  });

  s = D.slide(
    'Text left',
    'A careful learner can use old recordings',
    [
      'We learned from recordings of 50 different trained arms, five minutes each, 10% random moves.',
      '**Normal rule:** none of 50 arms stands.',
      '**Careful rule:** what is not in the recordings gets the worst possible value, −20. 37 of 50 stand.',
      '**Copying** the most frequent action: 47 of 50. If the recorded arm is already good, copying is enough. Careful learning is worth more if the recorded arm was weak.',
    ],
    `CAREFUL LEARNING, MEASURED (4 min)
THE EXPERIMENT: 50 trained arms, each recorded for 5 minutes (6,000 decisions) with 10 percent random moves. The same table and the same rule, only no new tries.
- normal rule: 0 of 50. It promises -0.5 points from the start. A good arm really gets about -12.7.
- careful rule: 37 of 50.
- copying: 47 of 50.

LONGER RECORDINGS (25 minutes): careful 28, copying 50. With 30 percent random moves and 25 minutes: careful 49, copying 50. Variety helps the careful learner.

FROM WEAK ARMS: recordings of arms that reach the top but cannot stay there (they are up for 25 percent of the time). Careful learning from 5, 25 and 100 minutes: 13, 27 and 35 of 50 stand. Copying: 1, 0, 0. This is the advantage of offline learning: it can put good parts of bad runs together.

ONLY RANDOM MOVES in the recording: nothing works, because the top almost never appears.

NAMES for the interested: conservative Q-learning (CQL), implicit Q-learning (IQL). D2.G9.`,
  );
  {
    const o = CMP.off['10% random|6000'],
      w = DEEP.stitch['25'];
    const chart = (title, v, y, alt) => bar(s, ['normal rule', 'careful rule', 'copying'].slice(3 - v.length), v, v.length === 3 ? ['E4572E', '2E9E5B', '5F6E7B'] : ['2E9E5B', '5F6E7B'], 5.7, y, 7.03, v.length === 3 ? 2.6 : 2.0, title, alt, { max: 60, lf: 15 });
    chart('Recordings of good arms, 5 minutes: how many of 50 stand?', [o.normal[1], o.careful[1], o.copy[1]], 1.35, 'Bar chart: normal rule 0, careful rule 37, copying 47 of 50 arms');
    chart('Recordings of weak arms, 25 minutes: how many of 50 stand?', [w.careful[1], w.copy[1]], 4.05, 'Bar chart: careful rule 27, copying 0 of 50 arms');
  }
  src(s, `${OWN} Weak arms: they reach the top but cannot stay there.`, 5.7, 6.5, 7.03);
  D.deeper(s, 'D2.G9', 'Offline learning');

  // ════════════════ D2.8
  D.section('D2.8 Learning a model', 'D2.8');

  s = opener(
    'D2.8',
    'Practise in imagination',
    ['Before each move, the arm calculates many possible futures. It takes the best one, makes one small step, and calculates again.'],
    'About 23 minutes',
    `TRANSITION (1 min)
Violet: possible futures. Amber: the best one. The arm does only the first 50 ms of it, then the futures are calculated again.

People do something similar. You do not drop a glass a thousand times to learn that it breaks. You can imagine it.

The question of this topic: where do the futures come from? In lecture C2 we wrote the simulator by hand. Now the robot learns its simulator from its own experience.

(This is the planner of this topic with its learned model. At every step it compares 400 plans; the picture shows 26 of them and the best one, each for the first 0.65 seconds.)`,
  );
  await D.fit(s, G + P + 'topic8_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a fan of possible futures moves with the arm while it swings up');

  s = D.slide(
    'Text left',
    'Learn how the world answers',
    [
      'Until now the arm learned what is **good**. Now it learns what **happens**: “I am here, I push like this. Where will I be in 50 milliseconds?”',
      'This is learning from examples. Every moment is one example, and the right answer comes by itself, 50 milliseconds later.',
      'The result is a **learned model** f, a small simulator. It can be asked again and again: the arm imagines one step after the other.',
    ],
    `THE MODEL (4 min)
THE ANIMATION: the grey arm is the real one, the violet arm is imagined by a network. Both start together and get the same pushes. On the left the network has learned from 3 seconds of random movement, on the right from 10 seconds.

READ THE FORMULA: f is the network. It takes the state and the action and gives the next state.

NAMES: dynamics model, forward model, world model.

Ask: "Which knowledge can be used again if I want something else from the arm tomorrow, for example to stay near 20 degrees from the bottom?" The model. It does not depend on the reward. The Q table must be learned again.

IS THE NEW GOAL POSSIBLE? To hold the arm still at 20 degrees needs 1.2 Nm, but our arm has only -2, 0 and +2 Nm. So it cannot stand still there. It stays near 20 degrees by changing between the pushes, and you must allow an error, for example 5 degrees. We tried it with the table: 20 of 20 arms learned it and stayed between 18 and 23 degrees. To stand still at 45 degrees needs 2.5 Nm, and no model gives the motor more than 2.

WE GAVE A HINT: the formula already says that the angle changes with the speed. The network learns two corrections: how the speed changes, and a small one for the angle.`,
  );
  await fig(s, G + P + 'topic8_imagined.gif', 'Animation: a real arm and an imagined arm start together; after 3 seconds of practice they separate, after 10 seconds they stay together', {
    cap: 'One example. Grey: the real arm. Violet: the arm imagined by the network.',
  });
  D.card(s, 5.7, 5.5, 7.03, 1.0);
  D.eq(s, P + 'eq_model', 5.95, 5.5, { fs: 25, w: 6.5, h: 1.0 });

  s = D.slide(
    'Text left',
    'Ten seconds of practice give a useful model',
    [
      'We let the arm move at random for only 10 seconds. This gives 200 examples for the network.',
      'After one imagined second the angle is typically wrong by **1.3 degrees**. With only 3 seconds of practice it is 5.4 degrees.',
      'The error grows, because every imagined step starts from the last imagined one. You know this from wheel odometry in lecture B1.',
    ],
    `HOW GOOD IS THE MODEL? (3 min)
MEASURED: a network with two layers of 48 neurons (2,690 weights), 30 trainings with different random numbers for each amount of practice, 30 tests of each network from new starting points with random plans. The curves show the middle one of these 900 tests.

Middle error after 0.5, 1 and 2 imagined seconds:
3 s of practice: 4.1, 5.4, 8.1 degrees.
10 s: 0.9, 1.3, 2.4 degrees.
20 s: 0.4, 0.6, 1.0 degrees.

THE MIDDLE HIDES SOMETHING: one test in ten is much worse. With 10 s of practice the error after one second is above 31 degrees in 10 percent of the tests. These are starts near the top, where a tiny difference decides to which side the arm falls. D2.G13 shows why.

SMALL ERRORS ADD UP: the same as in odometry (B1) and with the gyroscope (A3).`,
  );
  {
    const t = Array.from({ length: 41 }, (_, i) => i * 0.05),
      e = (k) => [0, ...MOD[k].err];
    lines(s, t, [['3 s of practice', e('3'), 'a'], ['10 s of practice', e('10'), 't'], ['20 s of practice', e('20'), 's']], 5.7, 1.35, 7.03, 4.15, {
      title: 'Error of the imagined angle (degrees), middle one of all tests',
      xt: 'imagined seconds',
      xu: 0.5,
      x1: 2,
      lo: 0,
      hi: 10,
      unit: 2,
      alt: 'Line chart: with 3 seconds of practice the error grows to about 8 degrees after two seconds, with 10 seconds to about 2.4 and with 20 seconds to about 1 degree',
    });
  }
  key(s, 'A model is good for a short look ahead, not for a long one.', 5.7, 5.65, 7.03, 0.8);
  src(s, `${OWN} For each curve 30 trainings with 30 tests each.`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D2.G13', 'How errors grow');

  s = D.slide(
    'Text left',
    'Plan, make one step, plan again',
    [
      'Now the arm uses its model. It invents 400 plans for the next 1.8 seconds, calculates all of them and counts the points.',
      'It takes the best plan and does **only the first step** of it. 50 milliseconds later it looks where it really is and plans again.',
      'So a wrong prediction does little harm.',
      'You know this principle from walking robots (B1): **model predictive control**. Only the model is learned here.',
    ],
    `PLANNING (4 min)
The animation: left the real arm, right its imagination: 24 of the 400 plans (violet) and the best one (orange). Height over time. The violet plans are drawn by chance from the 400 that were really compared. The best plan goes away and down first and then up, as in the animation at the beginning of the lecture.

MEASURED: 30 arms, each with its own 10 seconds of random movement and its own network. All 30 go up at the first planned try and stand. The top is reached after 1.35 to 1.75 seconds. Also with 3, 5 or 20 seconds of practice: 30 of 30.

COMPUTING: 400 plans of 36 steps, twenty times per second: 288,000 calls of the network per second. The table needs one lookup per decision. The arm needs less practice and more computing.

HOW LONG MUST A PLAN BE? Tested with 30 arms each: plans of 0.2 seconds or less: none stands. 0.4 seconds is already enough here, because the best short plan always gains height, and this pumps the swing. 3 seconds: 28 of 30, because the far end of the prediction is poor and 400 plans are few for such a long time. More in D2.G13.

VARIANT: train an actor inside the model, with millions of imagined steps, and use only the actor on the robot. The program Dreamer works like this.`,
  );
  await fig(s, G + P + 'topic8_mpc.gif', 'Animation: the arm on the left, on the right many imagined futures and the best plan in orange', {});
  [
    ['10 s', 'of practice', X.T],
    ['30 of 30', 'arms stand at the first planned try', X.OK],
    ['288,000', 'imagined steps per second', X.A],
  ].forEach((r, i) => big(s, 5.7 + i * 2.39, 5.1, 2.25, r[0], r[1], r[2], 1.4));
  src(s, OWN, 5.7, 6.6, 7.03);
  D.deeper(s, 'D2.G13', 'Length of a plan');

  s = D.slide(
    'Title only',
    'How much practice each method needs',
    null,
    `ALL TOGETHER (4 min)
The same arm, the same goal, five methods of this lecture. Practice until the arm is up for more than half of a 10-second exam, middle one of 30 arms (table: 50).

PPO 34 minutes, table 28, DQN 5.4, SAC 2.9. The last line is measured in another way: ten seconds (0.17 minutes) of random movement were fixed before, then the arm was tested once, and 30 of 30 stood. With only 3 seconds it was also 30 of 30.

READ IT FROM TOP TO BOTTOM:
- PPO throws experience away.
- The table keeps knowledge but does not share it between places.
- DQN and SAC share it and use each experience many times.
- The model learns how the world answers, and calculates the rest.

COMPUTING while the arm acts: one lookup for the table, one pass through a network for PPO, DQN and SAC, 14,400 network calls for each decision of the planner.

LIMITS: this arm has two numbers in its state and smooth physics. Its model is easy to learn. For a hand that folds a towel the model is much more difficult. Methods without a model are then often better. The settings of each method were chosen without a long search.

Ask: "You have a real robot and one afternoon. Which one?" (Model or SAC, with demonstrations.) "You have a simulator and a graphics card?" (PPO.)`,
  );
  bar(
    s,
    ['PPO: throws old experience away', 'Table: learns every place alone', 'DQN: a network and a memory', 'SAC: a network, a memory, varied tries', 'Learned model: 10 s of practice, then planning'],
    [33.6, 28, 5.4, 2.9, 0.17],
    ['E4572E', '5F6E7B', '0B8A8F', '5B51B8', '2E9E5B'],
    0.6,
    1.3,
    12.13,
    4.3,
    'Minutes of practice until the weak arm passes its exam',
    'Bar chart: PPO 33.6 minutes, table 28, DQN 5.4, SAC 2.9, learned model 0.17',
    { fmt: '0.0', max: 39, lf: 16 },
  );
  D.txt(s, ['**Less practice on the robot, more computing in the computer.** This is the general direction.', 'Our arm is an easy case: two numbers, smooth movement. A model of a wet towel is much harder to learn.'], { x: 0.6, y: 5.6, w: 12.1, h: 0.85, fontSize: 18, paraSpaceAfter: 3 });
  src(s, `${OWN} Middle one of 30 arms, table: 50. Learned model: practice fixed before, then 30 of 30 arms pass.`, 0.6, 6.55);

  s = D.slide(
    'Title only',
    'Learning on the real robot takes hours, not days',
    null,
    `REAL ROBOTS (4 min)
Two studies on real robots, and the simulator study of D2.2 for comparison. All numbers are from the authors.

DAYDREAMER (P. Wu and others, 2023): the four-legged robot Unitree A1 starts on its back. Without a simulator it learns in about one hour to turn over, stand up and walk. It learns a model from its own experience and practises inside it. When the researchers push it, it adapts within 10 minutes.

HIL-SERL (J. Luo and others, 2025): robot arms learn precise tasks, for example putting parts into a computer or turning a pan. 1 to 2.5 hours of practice for most tasks; the timing belt needed 6. One graphics card (RTX 4090). A person watches and corrects with a small 3D mouse. Tests: 100 tries for most tasks, 100 percent success in almost all of them.

THE COMPARISON IN THIS STUDY: copying with corrections by a person (the method HG-DAgger, with the same number of episodes) reached 49.7 percent on average and needed 9.6 seconds per try. Learning by trying reached 100 percent and 5.4 seconds. Attention: 49.7 percent is not plain copying. In ten of the twelve tasks of this average it is copying WITH corrections; only for two (whipping a Jenga block, flipping an object) the authors used plain copying of 50 and 200 demonstrations. More about it in part 2.

COMMON TO BOTH: few tries, and each of them is used many times.

Ask: "Which boring problem do you have when a robot practises alone for one hour?" Somebody must put everything back after each try, the battery is empty, a screw gets loose, and the robot must recognise whether it was successful.`,
  );
  {
    const c = [
      ['A dog on its back', 'DayDreamer, real robot', '1 hour', 'until it stands up and walks', 'Learns a **model** and practises inside it. After pushes it adapts within 10 minutes.', X.T],
      ['Arms and small parts', 'HIL-SERL, real robot', '1 to 2.5 hours', 'for most of its tasks', 'A **memory**, demonstrations, and a person who corrects. 100 of 100 in most tasks.', X.S],
      ['A dog on stairs', 'for comparison: a simulator', '34 days', 'of practice in 20 minutes', '**4,096 copies** and PPO. Then copied to the real robot.', X.A],
    ];
    c.forEach((r, i) => {
      const x = 0.6 + i * 4.11;
      D.card(s, x, 1.35, 3.91, 4.75);
      D.txt(s, r[0], { x: x + 0.25, y: 1.5, w: 3.45, h: 0.45, fontSize: 21, bold: true });
      D.txt(s, r[1], { x: x + 0.25, y: 1.95, w: 3.45, h: 0.35, fontSize: 15, color: X.G });
      D.txt(s, r[2], { x: x + 0.25, y: 2.45, w: 3.45, h: 0.7, fontSize: 33, bold: true, color: r[5], valign: 'middle' });
      D.txt(s, r[3], { x: x + 0.25, y: 3.2, w: 3.45, h: 0.4, fontSize: 16.5, color: X.G });
      D.txt(s, r[4], { x: x + 0.25, y: 3.95, w: 3.45, h: 1.95, fontSize: 18.5 });
    });
  }
  src(s, `${cites('wu2023', 'luo2025', 'rudin2022')}. Results of the authors.`, 0.6, 6.35);

  s = D.slide(
    'Title only',
    'With or without a model?',
    null,
    `COMPARISON (3 min)
Let the students fill the columns in their minds before you show them: which one for a chess program? The model is perfect (the rules), so plan.

THE ROW "A NEW GOAL" is the strongest argument for models: the physics does not change when the wish changes.

THE ROW "WHEN IT GOES WRONG": a planner uses every mistake of the model, as the learner in lecture C2 used the mistakes of the simulator. Therefore people often train several models and look where they disagree (D2.G13).

LARGE "WORLD MODELS" that predict whole videos are a topic of D3. The idea is the same as in our ten seconds: predict what happens next.`,
  );
  D.table(
    s,
    [
      ['', 'Without a model', 'With a learned model'],
      ['**It learns**', 'what is good, or what to do', 'what happens next'],
      ['**Practice**', 'much', 'little'],
      ['**Computing while acting**', 'little: one lookup or one pass through a network', 'a planner: much. An actor that practised inside the model: little'],
      ['**A new goal**', 'learn again', 'keep the model. A planner only needs the new reward'],
      ['**When it goes wrong**', 'it learns slowly or gets stuck', 'it trusts a wrong prediction'],
      ['**Examples**', 'table, DQN, PPO, SAC', 'our planner; DayDreamer (with an actor)'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 4.6, 4.63], fs: 17.5, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.txt(s, 'Both ways can be combined: the model imagines, and an actor practises inside it.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18 });

  // ════════════════ wrap-up
  D.section('Exercise and wrap-up', '');

  s = D.slide(
    'Text left',
    'This week in simulation: too weak',
    [
      'The arm of lecture A2 gets a motor with only 2 Nm. It has to find out by itself how to stand up.',
      '**1.** Guess first, on paper: how many rounds of six seconds will it need, 20, 200 or 1,000? Which way will it take to the top?',
      '**2.** Open **D2_1_too_weak**, file **worlds/too_weak.wbt**, in Webots. The first run starts by itself: 1,000 rounds in its own small simulator, about one second. Then the arm of Webots moves.',
      '**3.** A **control panel** opens in your browser. Choose an experiment there, or change a number at the top of **swing_up.py**.',
      'The exercise is not collected and not graded.',
    ],
    `THE EXERCISE (3 min)
THE GUESS COMES FIRST, because the first run starts as soon as the world is open. (If Webots is paused, press play.)

The animation is a recording of the exercise in slow motion. Left: Webots. Right: the display of the program with the learned policy map and the exam curve. The black square moves through the map.

Point out: the arm learns in one simulator (ten lines of physics) and works in another one (Webots). This is a small transfer, as in lecture C2.

THE COMPLETE LEARNING is in the file practice.py, 79 lines of plain Python.

A STORY FROM THE PREPARATION: the first version measured the speed as the average over the last 50 ms. This value is 25 ms old. With one of five random numbers the arm then ran through the top again and again, although the same table worked in its own simulator. The repair was one line: measure the speed over the last 2 ms. A small gap between two simulators can be enough.

Please open the exercise once on your own computer before the lecture.`,
  );
  await D.fit(s, G + P + 'exercise.gif', 5.7, 1.35, 7.03, 3.65, 'Recording: the weak arm swings up in Webots, next to it the learned map and the learning curve');
  D.code(
    s,
    `ROUNDS = 1000        # of 6 seconds each
CURIOSITY = 0.1      # share of random moves
PATIENCE = 0.95      # gamma
REWARD = "height"    # "height", "top" or "speed"
FIRST_GUESS = 0.0    # start value of the table`,
    5.7,
    5.1,
    7.03,
    1.6,
    14,
  );

  // picture: D2_shared_panel_pictures.py D2_1
  s = D.slide(
    'Text left',
    'The control panel: look into the table',
    [
      'Open an experiment, choose what you expect, and press **Run**. First the panel counts the rounds of practice, and the arm hangs still.',
      'Then you see the **learned table** as a map. Across: the angle. Upwards: the speed. The colours say what the arm does there: push to one side, push to the other side, or let go.',
      'The dark line is the way of the arm in Webots: first a swing to one side, then up on the other side.',
      'Every run becomes a line in a table, so you can compare.',
    ],
    `THE PANEL (3 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. The picture shows the run as delivered.

READ THE MAP TOGETHER: orange is +2 Nm, violet -2 Nm, grey lets go. In empty cells the arm has learned nothing yet: all three moves still look the same. In the middle row the speed is 0; the last rows also hold everything that is faster than 11 rad/s. The left and the right edge of the map are the same place: the arm hangs down. The way begins there. The arm swings to one side (the curve on the left), comes back through the bottom (the line leaves the map on the left and comes in again on the right), and arrives at the top, in the middle, with speed near 0.

THE SAME MAP is on the display in the 3D view of Webots, together with the exams of the practice. A black square is the arm at this moment.

THE SETTINGS stand at the top of swing_up.py, with the same names. Two of them are not on the last slide: BELIEVED_MASS, the weight of the arm in the practice, and SEED, the start of the random numbers.`,
  );
  await D.fit(s, A + P + 'exercise_panel_map.png', 5.7, 1.35, 7.03, 5.35, 'Control panel after the first run: time at the top 93%. A map with angle and speed shows the learned table in three colours, and a dark line, the way of the arm, that ends in the middle at the top');

  s = D.slide(
    'Title only',
    'Seven experiments: predict first',
    null,
    `PREDICT FIRST (4 min)
Let the students write their predictions down before they press Run. The results are on the next slide; show them in the next lecture, or at the end of the exercise.

The values stand at the top of swing_up.py; the control panel shows the same experiments as a list. If you change the program, set the other values back after each experiment. The buttons of the experiments do this by themselves: for everything that they do not name they take the values of the program as delivered, also if you have changed swing_up.py. For your own values there is the part "Your own values".

QUESTIONS that belong to the experiments:
1. What does it learn first: to arrive at the top, or to stay there?
2. Does an impatient arm find the swing?
3. Does it need random moves? What happens if it makes only random moves?
4. The table now says that everything unknown is bad. What will the arm do?
5. You ask for something else. What do you get?
6. It practised with a wrong arm. How wrong may its simulator be?
7. The same program with other random moves. Will every arm stand?`,
  );
  D.table(
    s,
    [
      ['Experiment', 'In the program', 'Predict first'],
      ['**1**  Little practice', 'ROUNDS = 100, then 300', 'Which comes first: arriving at the top, or staying there?'],
      ['**2**  Impatient', 'PATIENCE = 0.3', 'Does it reach the top within 20 seconds?'],
      ['**3**  Random moves', 'CURIOSITY = 0, then 1', 'Does it need random moves?'],
      ['**4**  Low start values', 'FIRST_GUESS = -20, also CURIOSITY = 0', 'What does it do if new things look bad?'],
      ['**5**  Another reward', 'REWARD = "speed", then "top"', 'What do you get?'],
      ['**6**  A wrong arm', 'BELIEVED_MASS = 0.6, then 2.0', 'It practised with a wrong weight. Does it still stand?'],
      ['**7**  Other random moves', 'SEED = 1, 2, then 10', 'Will every arm stand?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.8, 3.35, 5.98], fs: 17, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, 'Write your predictions down. Then run the experiments, one after the other.', { x: 0.6, y: 6.2, w: 12.1, h: 0.45, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Seven experiments: what we measured',
    null,
    `RESULTS (4 min)
All values measured in Webots R2027a with the exercise world, SEED = 5, 20 seconds each, repeated in December 2026.

STANDARD: up after 1.4 s, for 93 percent of the time. With twelve different seeds: eleven arms are up for 87 to 93 percent, one (seed 10) runs through the top 26 times and is up for 20 percent.

1. 100 rounds: never up. 300 rounds: up after 3.1 s but it cannot stay, 47 percent and 4.4 turns. (Turns: how far the arm has turned from the start to the end, divided by 360 degrees.) This run is very sensitive: with a start that differs by hundredths of a second we also got 29 percent and 15.5 turns. Twelve seeds: 0 to 86 percent, middle 33.
2. Never up.
3. CURIOSITY 0: 90 percent, because of the high start values; ten of twelve seeds 89 to 92. CURIOSITY 1: 48 turns.
4. Never up.
5. "speed": 43.7 turns; eleven of twelve arms spin, one never gets up. "top": 89 percent; ten of twelve arms 85 to 90.
6. 0.6 kg, half of the truth: 90 percent. With twelve seeds: eleven arms 84 to 92 percent, one (seed 3) never up. The arm looks at the world 20 times per second and chooses again each time; this probably helps, but we did not test it separately. 2.0 kg: 24 percent and 22 turns. This line changes much with the seed: 21 to 93 percent.
7. SEED 10 is the bad one of the twelve, although its last exam in the practice was good (86 percent). The reason: the lowest point is the border between two cells of the table. The exam of the practice begins on one side of it, and Webots, 0.0002 degrees away, on the other side. There the first move is another one, and so is the whole way. When we started Webots 0.006 degrees on the other side, this arm stood for 93 percent of the time. A table does not know that two neighbouring cells are nearly the same place. One run is only one run. Let some groups use another seed and compare.

Ask at the start of the next lecture: "Who found a reward that makes the arm do something strange?"`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Result in 20 seconds', 'What we read from it'],
      ['**1**  100, then 300 rounds', 'never up; then up for 47%, it falls again', 'arriving comes before staying'],
      ['**2**  PATIENCE 0.3', 'never up', 'the swing needs patience'],
      ['**3**  CURIOSITY 0, then 1', 'up for 90%; then 48 turns', 'here the start values make it try'],
      ['**4**  FIRST_GUESS −20', 'never up', 'with low start values it tries little'],
      ['**5**  "speed", then "top"', '44 turns; then up for 89%', 'you get what you ask for'],
      ['**6**  0.6 kg, then 2.0 kg', 'up for 90%; then 22 turns', 'a wrong weight makes it less certain'],
      ['**7**  SEED 1, 2, then 10', 'up for 93%, 92%, then 20%', 'one arm is only one arm'],
    ],
    { x: 0.6, y: 1.3, w: 12.13, colW: [3.5, 4.4, 4.23], fs: 17, rowH: [0.46, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, 'Standard: up after **1.4 seconds**, and up for **93%** of the time. Of twelve arms (SEED 1 to 12) eleven stand like this.', { x: 0.6, y: 6.0, w: 12.1, h: 0.45, fontSize: 18 });
  src(s, 'Measured with the exercise in Webots R2027a, SEED = 5, December 2026.', 0.6, 6.55);

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the numbers and ask five students to complete the sentences.

If only one sentence stays: a machine that learns by trying does what you reward.

NEXT, part 2: what if somebody can show it? We copy a person, see why this goes wrong after a few seconds, and learn how to repair it.`,
  );
  takeaway(
    s,
    [
      ['D2.1', 'State, action, reward. After every step the robot compares what it expected with what happened.', 'B9770E'],
      ['D2.2', 'Walking robots practise in thousands of simulated copies, in varied worlds. Then one real robot walks.', X.A],
      ['D2.6', 'Tables become networks. If a try is cheap: PPO. If a try is expensive: SAC, with a memory.', X.T],
      ['D2.7', 'You get what you ask for. Watch the robot, not only the curve. Old recordings need a careful learner.', X.G],
      ['D2.8', 'A robot that has learned how the world answers can plan with it and needs far less practice.', X.S],
    ],
    0.92,
    1.05,
  );

  const quizNotes = (where) => `CHECK YOURSELF (4 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are on the ${where}. Readers without a teacher: write your answers down first.`;
  H.quiz(
    [
      {
        name: 'trying and values',
        notes: quizNotes('slide after the next one'),
        ask: [
          'A weight of 0.5 kg sits 40 cm from the joint. The motor can do 1.5 Nm. Can it hold the arm level? Where does a steady push end?',
          'The table says −5, the reward is −1, the best next value −4. With γ = 0.9 and α = 0.5: what is the new number?',
          'A robot decides every 20 ms with γ = 0.98. About how far does it look into the future?',
          'Why does a learner without any random moves still try new actions, if its table starts with zeros and no reward is above zero?',
        ],
      },
      {
        name: 'robots and rewards',
        notes: quizNotes('next slide'),
        ask: [
          '2,048 robots practise. Each one makes 24 decisions of 20 ms in every round of learning. How much practice is in 10 rounds?',
          'Why does PPO need so much more practice than SAC? Why is it used for walking robots anyway?',
          'A walking robot gets one point for every second in which it has not fallen. What will it learn?',
          'A program learns from old recordings only. Why is it dangerous to take the action with the largest number?',
        ],
      },
    ],
    [
      'No: level needs 0.5 × 9.81 × 0.40 = 1.96 Nm. The push ends at about 50° from the bottom, because 1.5 / 1.96 = 0.76.',
      '−1 + 0.9 × (−4) = −4.6. New number: −5 + 0.5 × (−4.6 + 5) = −4.8.',
      '1 / (1 − 0.98) = 50 steps. 50 × 20 ms = 1 second.',
      'Every minus point makes a tried action look worse than zero. So untried actions look best, and it tries them.',
      '10 × 2,048 × 24 × 0.02 s = 9,830 s, about 2.7 hours.',
      'PPO improves with fresh experience only and throws it away. SAC keeps it in a memory. In a fast simulator fresh experience is cheap.',
      'Probably to stand still: this already gives all the points. It also needs points for moving.',
      'Actions that are not in the recordings keep a wrong, high number. No experience corrects it, and the largest number wins.',
    ],
    `ANSWERS (4 min)
1. 0.5 x 9.81 x 0.40 = 1.962 Nm to hold it level. 1.5 Nm is not enough. sin(angle) = 1.5 / 1.962 = 0.765, so the angle is 49.9 degrees from the bottom. Same calculation as for our arm.
2. What happened: -1 + 0.9 x (-4) = -4.6. Difference to the table: +0.4. Half of it: +0.2. New number -4.8.
3. The rule of thumb is 1 / (1 - gamma) steps. 1 / 0.02 = 50 steps of 0.02 s.
4. The name is optimistic start values. (If a reward and the next value are both exactly zero, the number stays zero and nothing pulls the learner to the untried actions.) If the table started with -20, the learner would stay with what it knows.
5. One round: 2,048 x 24 = 49,152 decisions = 983 s. Ten rounds 9,830 s = 2.7 hours.
6. The two words are on-policy and off-policy.
7. Standing still, or lying down if lying does not count as a fall. This is a loophole: the number says "not fallen", the wish was "walk".
8. A careful rule helps: numbers without data count as very bad.`,
  );

  D.terms(
    [
      ['Reinforcement learning', 'Learning by trying. The learner gets a grade for what it does, but not the right answer.', 'D2.1'],
      ['State', 'All numbers from the past and present that matter for the future. For our arm: angle and speed.', 'D2.1'],
      ['Action', 'What the robot decides to do in one step, for example a torque.', 'D2.1'],
      ['Reward', 'One number after each step. It says how good the step was.', 'D2.1'],
      ['Discount γ', 'A number below 1. Each later reward is multiplied by it once more. It says how far the learner looks ahead.', 'D2.1'],
      ['Value', 'The sum of rewards that the learner expects from here on, later ones with less weight.', 'D2.1'],
      ['Q-value', 'The value of one action in one state: if I do this here, how many points will follow?', 'D2.1'],
      ['Q-learning', 'A rule that corrects one Q-value after each step, with the reward and the best value of the next state.', 'D2.1'],
      ['Learning rate α', 'How far a number moves towards the news in one correction.', 'D2.1'],
      ['Exploration', 'To try actions that do not look best. The opposite, using what one knows, is exploitation.', 'D2.1'],
      ['Policy', 'The rule that says what to do in every state. A table, a formula or a network.', 'D2.1'],
      ['Markov property', 'The state contains everything that matters. The way to it can be forgotten.', 'D2.1'],
      ['Curriculum', 'The task becomes harder step by step, so that the learner practises at the border of its ability.', 'D2.2'],
      ['Domain randomisation', 'Every simulated copy gets a slightly different world, so that the policy does not rely on one of them.', 'D2.2'],
      ['Teacher and student', 'The teacher learns with hidden knowledge of the simulator. The student copies it with real sensors.', 'D2.2'],
      ['Neural network', 'A long calculation with many adjustable numbers, the weights, built from layers of neurons. Training changes them until the outputs fit.', 'D2.6'],
      ['Gradient', 'The direction in which a quantity grows fastest. Training goes against it to make an error smaller.', 'D2.6'],
      ['DQN', 'Q-learning with a network instead of a table, with a memory and a slow copy.', 'D2.6'],
      ['Policy gradient', 'Make actions more frequent that were better than usual, and others less frequent.', 'D2.6'],
      ['Actor and critic', 'The actor decides what to do. The critic says how many points are usual in this state.', 'D2.6'],
      ['Advantage', 'How much better an action was than usual in this state.', 'D2.6'],
      ['PPO', 'A policy gradient method that takes away the gain of too large steps. It learns from fresh experience only.', 'D2.6'],
      ['SAC', 'An actor-critic method with a memory. It also gives points for staying undecided.', 'D2.6'],
      ['On-policy, off-policy', 'On-policy: the learner improves the policy that collects the experience. Off-policy: experience from another policy is allowed, too.', 'D2.6'],
      ['Reward hacking', 'The learner gets many points in a way that people did not want. Also: specification gaming.', 'D2.7'],
      ['Goodhart’s law', 'As soon as a number becomes the goal, it says less about what we wanted.', 'D2.7'],
      ['Learning from preferences', 'People compare two films. A program finds a reward that explains their answers.', 'D2.7'],
      ['Offline learning', 'Learning from recordings only, without one new try.', 'D2.7'],
      ['Learned model', 'A network that predicts the next state from the state and the action. Also: world model.', 'D2.8'],
      ['Model predictive control', 'Calculate many plans, take the best one, do only its first step, and plan again.', 'D2.8'],
    ],
    `WORDS OF THIS LECTURE (for reading at home)
All words that were explained in this lecture, with the topic where they appear first. The glossary of the book contains them, too, with the Turkish terms.`,
  );

  D.sources(
    [
      { head: 'Studies with numbers on the main slides', ids: ['rudin2022', 'lee2020', 'hu2026humanoid', 'openai2016', 'krakovna2020', 'openai2017', 'christiano2017', 'ma2024', 'wu2023', 'luo2025', 'strathern1997', 'nsf2025turing'] },
      { head: 'The methods', ids: ['watkins1989', 'watkins1992', 'williams1992', 'mnih2015', 'schulman2017', 'haarnoja2018', 'bradley1952'] },
      {
        head: 'Go deeper',
        ids: ['bellman1957', 'sutton1988', 'vanhasselt2010', 'vanhasselt2016', 'ng1999', 'wiewiora2003', 'sutton1999pg', 'schulman2016gae', 'engstrom2020', 'haarnoja2018apps', 'levine2020offline', 'kumar2020cql', 'kostrikov2022iql', 'pinto2018', 'mania2018', 'kelly2019', 'chua2018', 'hafner2025', 'henderson2018', 'agarwal2021'],
      },
      { head: 'To read and try next', ids: [['sutton2018', 'Free on the page of the authors. Chapters 1, 3 and 6 fit to D2.1'], ['spinningup', 'Explanations and short programs'], 'raffin2021', 'huang2022'] },
      {
        head: 'Made for this course',
        lines: [
          'Learning results of the weak arm and the half dog: own programs, 12 to 50 runs, December 2026. Single examples are marked',
          'The maps, films and learning curves are results of these programs. The 4,096 coloured points, the boat and the hand are drawings',
        ],
      },
      { head: 'Robot model and icons', ids: [['menagerie', 'Unitree Go2, BSD-3-Clause licence'], 'material_icons'] },
    ],
    `SOURCES
Figures and animations without a source line were drawn, simulated or rendered for this course. You may change and reuse our own drawings and charts. The model of the robot (Unitree Go2, BSD-3-Clause) and the icons (Material Design icons, Apache 2.0) keep their own licences.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════ Go deeper
  s = D.deepOpener(
    [],
    `GO DEEPER
Fourteen items for readers who want the formulas, the limits and the literature. They need derivatives, probability and the notation of the main slides (A0, A3).

The measured values come from the same programs as the main slides: source/D2/D2_part1_deeper_numbers.py, D2_part1_deep_rl.py and D2_part1_comparisons_and_offline.py.`,
  );
  [
    ['D2.G1', 'The Bellman equation', 'Definition, sweeps, convergence'],
    ['D2.G2', 'Temporal differences', 'Many steps, SARSA, double Q-learning'],
    ['D2.G3', 'Rewards in detail', 'Constants, signposts, comparisons'],
    ['D2.G4', 'DQN in detail', 'Loss, causes of divergence, settings'],
    ['D2.G5', 'The policy gradient', 'Derivation, baseline, spread'],
    ['D2.G6', 'How good was one action?', 'Generalised advantage estimation'],
    ['D2.G7', 'PPO: four cases', 'Both signs, size of the limit'],
    ['D2.G8', 'SAC in detail', 'Entropy, two critics, temperature'],
    ['D2.G9', 'Offline learning', 'Distribution mismatch, CQL, IQL'],
    ['D2.G10', 'Walking: rewards and noise', 'Weights of nine terms, ranges'],
    ['D2.G11', 'Teacher and student', 'Two ways to use hidden knowledge'],
    ['D2.G12', 'Random search', 'How our half dog learned'],
    ['D2.G13', 'Learned models', 'Errors, length of a plan, research'],
    ['D2.G14', 'How many runs?', 'Intervals, what five runs can hide'],
  ].forEach((q, i) =>
    s.addText(
      [
        { text: q[0] + '   ', options: { bold: true, color: X.P, fontSize: 15 } },
        { text: q[1], options: { bold: true, color: X.W, fontSize: 15, breakLine: true } },
        { text: q[2], options: { color: 'C9D2DA', fontSize: 14 } },
      ],
      { x: i < 7 ? 5.2 : 9.2, y: 0.75 + (i % 7) * 0.82, w: 3.9, h: 0.7, margin: 0, valign: 'middle', isTextBox: true, objectName: 'goto:' + q[0] },
    ),
  );
  const wide = (s, eq, y, h, fs = 22) => {
    D.card(s, 0.6, y, 12.13, h);
    D.eq(s, P + 'eq_' + eq, 0.85, y, { fs, w: 11.6, h });
  };
  const body = (s, t, y, h, o = {}) => D.txt(s, t, { x: 0.6, y, w: 12.13, h, fontSize: 17, paraSpaceAfter: 7, ...o });

  // ---- G1
  s = D.deep(
    'D2.G1',
    'Title only',
    'The Bellman equation: the best value explains itself',
    null,
    `BELLMAN EQUATION
P(s'|s,a) is the probability of the next state. The physics of our arm has no chance in it: exact angle, exact speed and torque give exactly one next state.

THE TABLE IS NOT THE ARM. A cell of 10 degrees hides a part of the state. Two starts in the same cell (1 and 9.8 degrees, at rest, +2 Nm) end after 50 ms in two different cells. So for the 2,700 pairs of the table P is not 0 or 1, and it depends on how the arm came into the cell. The equation holds exactly for the arm; for our table it is an approximation.

WHY IT IS AN EQUATION: the unknown Q* stands on both sides. With a finite number of pairs there are as many equations as unknowns, not linear because of the maximum.

Q-LEARNING replaces the sum over s' by one real sample and moves a small step towards it. In the average it moves towards the right side of this equation. Therefore it needs no P: it is model-free.

HISTORY: Richard Bellman, Dynamic Programming, 1957.`,
  );
  wide(s, 'G1_v', 1.35, 1.35, 25);
  D.table(
    s,
    [
      ['Symbol', 'Meaning'],
      ['[[k|Q*(s, a)]]', 'value of action a in state s, if every later action is the best one'],
      ['P(s′ | s, a)', 'probability of the next state s′'],
      ['[[p|r(s, a, s′)]]', 'reward of the step'],
      ['[[t|γ]]', 'discount, 0 ≤ γ < 1'],
    ],
    { x: 0.6, y: 2.9, w: 12.13, colW: [2.6, 9.53], fs: 16.5, rowH: [0.42, 0.44, 0.44, 0.44, 0.44] },
  );
  body(s, ['In words: the value of an action is its reward plus the discounted value of the best next action.', 'The best policy follows: in every state take an action with the largest Q*. For a finite number of states and actions one policy is best in all states at once.'], 5.3, 1.35);
  src(s, cites('bellman1957', 'sutton2018'), 0.6, 6.62);

  s = D.deep(
    'D2.G1',
    'Text left',
    'Solving it: sweeps over the whole grid',
    [
      'If the physics is known, no trying is needed. Put a fine grid over all states, start with zeros, calculate the right side at every point, and repeat: **value iteration**.',
      'Every sweep shrinks the largest error at least by the factor γ. So there is exactly one solution.',
      'Our arm: the value of hanging still goes to −11.95. The coarse tables of the main slides promise −11.13.',
      '**Q-learning** finds the solution of a finite table with probability 1, if every pair is tried again and again and the learning rate falls neither too fast nor too slowly.',
    ],
    `VALUE ITERATION
MEASURED on the arm, three grids: 180 x 121, 360 x 241 and 720 x 481 points, speeds up to 12 rad/s. The next state is calculated from each grid point with the exact physics, and its value is interpolated between the four grid points around it. Value of hanging still: -11.99, -11.96, -11.95. The picture uses the coarsest of the three. Late in the calculation each sweep shrinks the change by the factor 0.947; the bound is 0.95.

THE CONDITIONS on the learning rate for every pair (s, a): the sum of all alphas is infinite (it can still get everywhere), the sum of their squares is finite (the noise dies out). alpha = 1/n fulfils both. A constant alpha does not; it keeps following the news. Watkins and Dayan (1992) proved convergence for tables with bounded rewards.

OUR EXERCISE violates the conditions: 1,000 rounds, alpha from 0.35 to 0.05, and cells that hide a part of the state. A cell of 10 degrees is no Markov state. Therefore the skill sometimes falls back.`,
  );
  await fig(s, A + P + 'G1_sweeps.png', 'Four maps of the best value after 1, 10, 20 and 100 sweeps; the light band of good states grows from the top', { cap: 'Light: high value. The knowledge spreads from the top, sweep by sweep.' });
  D.card(s, 5.7, 5.45, 7.03, 0.95);
  D.eq(s, P + 'eq_G1_contr', 5.82, 5.45, { fs: 18, w: 3.95, h: 0.95 });
  D.line(s, 9.95, 5.6, 9.95, 6.25, { w: 1.5, color: X.G });
  D.eq(s, P + 'eq_G1_rate', 10.12, 5.45, { fs: 14, w: 2.45, h: 0.95 });
  src(s, `Convergence of Q-learning: ${cites('watkins1992')}`, 5.7, 6.5, 7.03);

  // ---- G2
  s = D.deep(
    'D2.G2',
    'Title only',
    'After how many steps should the learner guess?',
    null,
    `TEMPORAL DIFFERENCES
The surprise "reward + gamma x next value - present value" is called temporal difference error, TD error. Sutton (1988) described the family of methods.

MEASURED on the arm: a good policy with 10 percent random moves, starting from hanging, 4,000 rounds. The table shows mean and standard deviation of the target for the first state. The means agree, because the values V were learned carefully before. In a real training V is wrong at first, then a target with few steps has a systematic error (bias), and one with many steps has noise (variance).

THE WEIGHT OF THE GUESS: with gamma = 0.95 the guess after 5 steps still counts 77 percent, after 20 steps 36 percent (0.95^20), after 200 steps almost nothing. The last row adds up 200 real rewards (10 s) and leaves the guess out.

WHAT IS THE TARGET OF? Of the value V of the start state, for this policy with its 10 percent random moves. Q-learning asks for the best next action instead. With several real steps its target is only right if these steps were the best ones, too.

THE SMALL SPREAD OF ONE STEP comes from the start angle (+-6 degrees) and the first random move only.

TD(lambda) takes a weighted mixture of all numbers of steps. The same mixture returns in D2.G6 for the advantage.`,
  );
  wide(s, 'G2_n', 1.35, 1.0, 23);
  body(s, ['Q-learning looks **one** step ahead and then takes the number from the table. It can also add up n real rewards first and guess later. Few steps: little noise, but the error of the guess comes in. Many steps: the guess counts less, but the chance of all later moves comes in.'], 2.55, 1.2);
  D.table(
    s,
    [
      ['Steps before the guess', 'Mean of the target', 'Spread (standard deviation)'],
      ['1', '−14.25', '**0.22**'],
      ['5', '−14.25', '0.55'],
      ['20', '−14.27', '1.20'],
      ['200, no guess', '−14.26', '**1.31**'],
    ],
    { x: 0.6, y: 3.75, w: 12.13, colW: [4.13, 4.0, 4.0], fs: 17, rowH: [0.42, 0.42, 0.42, 0.42, 0.42], align: ['center', 'center', 'center'] },
  );
  body(s, 'Measured for the start state (hanging) and a policy with 10% random moves: 200 steps are six times as noisy as one step.', 6.0, 0.6, { fontSize: 16 });
  src(s, `${cites('sutton1988')}. ${OWN}`, 0.6, 6.62);

  s = D.deep(
    'D2.G2',
    'Title only',
    'SARSA and double Q-learning change one term',
    null,
    `TWO RELATIVES OF Q-LEARNING
SARSA (state, action, reward, state, action) uses the action a' that the learner really takes next, also when it is a random one. It learns the value of its own policy, on-policy. Near a cliff it stays away from the edge, because its random moves could make it fall. Q-learning walks along the edge.

OVERESTIMATION: E[max] >= max E. If three guesses are all correct in the average but noisy, the largest of them is on average too high. With DOUBLE Q-LEARNING one table chooses the action and the other one gives its value. After each step a coin decides which table is corrected.

MEASURED, 50 arms each, 1,000 rounds: learned / middle first exam / promised value of hanging / really collected (without random moves):
Q-learning 49 / 28 min / -11.13 / -12.64.
SARSA 49 / 28 min / -11.19 / -12.42.
Double 38 / 49 min / -11.58 / -15.07.
(These are 50 new arms with other random numbers than on the main slides. There 48 of 50 learned it.)

WHY IS DOUBLE WORSE HERE? Each table gets only half of the experience, and optimistic values are useful for trying. Overestimation is not always harmful. With large networks it often is; van Hasselt and others (2016) showed it for DQN on Atari games.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 0.9);
  D.eq(s, P + 'eq_G2_sarsa', 0.85, 1.35, { fs: 21, w: 11.6, h: 0.9 });
  D.card(s, 0.6, 2.4, 12.13, 1.05);
  D.eq(s, P + 'eq_G2_double', 0.85, 2.4, { fs: 21, w: 11.6, h: 1.05 });
  body(s, ['**SARSA** takes the action a′ that really comes next, also a random one. **Double Q-learning** has two tables: one chooses, the other one gives the value. This removes the error that the largest of several noisy guesses is on average too high.'], 3.65, 1.15);
  D.table(
    s,
    [
      ['50 new arms for each rule', 'Q-learning', 'SARSA', 'Double Q-learning'],
      ['Arms that learned the swing', '49', '49', '38'],
      ['First good exam', '28 min', '28 min', '49 min'],
      ['Points that the table promises', '−11.13', '−11.19', '−11.58'],
      ['Points that the arm collects', '−12.64', '−12.42', '−15.07'],
    ],
    { x: 0.6, y: 4.82, w: 12.13, colW: [4.63, 2.5, 2.5, 2.5], fs: 15.5, rowH: [0.35, 0.35, 0.35, 0.35, 0.35], align: ['left', 'center', 'center', 'center'] },
  );
  src(s, `${cites('vanhasselt2010', 'vanhasselt2016')}. ${OWN}`, 0.6, 6.68);

  // ---- G3
  s = D.deep(
    'D2.G3',
    'Title only',
    'A constant changes every value, but not the best policy',
    null,
    `A CONSTANT
Without an end of the round, adding c to every reward adds c + gamma c + gamma^2 c + ... = c / (1 - gamma) to every value. All actions move by the same amount, so the best action stays the best. Our program treats the end of a round as a pause, not as an end; it never sets the next value to zero there.

ATTENTION with real ends: if a round ends at a fall and the later value is zero, a constant DOES change the task. A positive constant rewards long rounds, a negative one rewards a quick end. Known accident: a robot with only negative rewards learns to fall down quickly.

FOR THE LEARNER the start of the table matters: start value v0 with reward r is the same as start value v0 + c/(1-gamma) with reward r + c. So "reward 0 to 1 with zeros" equals "reward -1 to 0 with -20". Measured: 0 of 50 in both cases.`,
  );
  wide(s, 'G3_shift', 1.35, 1.15, 24);
  body(s, ['Add the same number c to every reward. If the task has no end, all values move by the same amount, and the best action stays the best.', 'But the **learner** notices it, because the table starts with fixed numbers. “Reward 0 to 1, table of zeros” is the same as “reward −1 to 0, table of −20”.'], 2.7, 1.5);
  D.table(
    s,
    [
      ['Reward (height)', 'Start value', 'New things look', 'Learned'],
      ['−1 to 0, best possible value 0', '0', 'good', { t: '**48 of 50**', color: X.OK }],
      ['0 to 1, best possible value 20', '0', 'bad', { t: '**0 of 50**', color: X.A }],
      ['−1 to 0, best possible value 0', '−20', 'bad', { t: '**0 of 50**', color: X.A }],
    ],
    { x: 0.6, y: 4.3, w: 12.13, colW: [5.03, 2.2, 2.6, 2.3], fs: 17, rowH: [0.45, 0.48, 0.48, 0.48], align: ['left', 'center', 'center', 'center'] },
  );
  src(s, OWN, 0.6, 6.55);

  s = D.deep(
    'D2.G3',
    'Title only',
    'Signposts that do not change the goal',
    null,
    `POTENTIAL-BASED SHAPING
Phi(s) is any bounded function of the state. Added up with the discount over N steps, the extra rewards gamma Phi(s') - Phi(s) give exactly -Phi(first state) + gamma^N Phi(last state): everything between cancels. For a long way the second part goes to zero, and the first part is the same for every way that begins here. So no way collects extra points, also no circle. (One single circle does not give exactly zero, because of gamma.) Ng, Harada and Russell (1999) proved that only extra rewards of this form are safe for every possible task. For tasks with an end, Phi must be 0 in the end states.

EXAMPLE: Phi = distance already covered. A robot that goes forward and back again gains nothing.

MEASURED, reward "top", Phi = k x (height - 1) with a height from 0 to 1, so Phi lies between -k and 0. 50 arms each: without 44 of 50, 30 minutes. k = 1: 45, 26 minutes. k = 5: 50, 18 minutes. With start value -20: 0 of 50 for k = 0, 1 and 10. The step from 44 to 45 is chance.

THE ZERO POINT OF PHI matters for the learner, although it does not change the best policy. With Phi = k x height, the same signposts plus a constant, k = 5 is slower than no signposts: 33 of 50 arms, 40 minutes (a second experiment with other random numbers). It works like start values that are far too high: the arm tries for a longer time.

WHY DOES IT NOT HELP THE LAST CASE? Wiewiora (2003) showed: for Q-learning, shaping with Phi is the same as starting the table with the old start values plus Phi(s). At the start it adds the same amount to all three actions of a cell, so it changes no order there. (Exact if Phi has one value for each cell. Ours is calculated from the exact angle, so for our table it is an approximation.) What happens later depends on the place. An arm that hangs still gets -1 from the reward "top". With the start value -20 a tried action goes to -1 + 0.95 x (-20) = -20: no change, a tie. With k = 1 it goes to -19.95, a little better than the untried ones, so nothing pulls the arm to new actions. But an arm that falls fast from half height goes to about -20.1, and there the untried actions look better. So this is no law for every problem. What we know is the measurement: 0 of 50 arms.`,
  );
  wide(s, 'G3_shape', 1.35, 1.0, 23);
  body(s, ['Points on the way often create loopholes. One form is safe: the extra reward for a step is the difference of a **potential** Φ, for example of the height. Added up over a long way, everything cancels except −Φ at the start. So no detour brings extra points.', 'For Q-learning it is the same as other start values: at first all three actions of a cell get the same extra. It can speed up the learning. With −20 it did not help.'], 2.55, 1.9);
  D.table(
    s,
    [
      ['Reward “top”, Φ = k × (height − 1)', 'k = 0', 'k = 1', 'k = 5'],
      ['Start value 0: learned, first good exam', '44 of 50, 30 min', '45 of 50, 26 min', '**50 of 50, 18 min**'],
      ['Start value −20: learned', '0 of 50', '0 of 50', 'not tested; k = 10: 0 of 50'],
    ],
    { x: 0.6, y: 4.6, w: 12.13, colW: [4.63, 2.3, 2.3, 2.9], fs: 16.5, rowH: [0.45, 0.55, 0.55], align: ['left', 'center', 'center', 'center'] },
  );
  src(s, `${cites('ng1999', 'wiewiora2003')}. ${OWN}`, 0.6, 6.55);

  s = D.deep(
    'D2.G3',
    'Title only',
    'A reward from comparisons: the formula',
    null,
    `A REWARD FROM COMPARISONS
R_A and R_B are the sums of the guessed rewards in film A and in film B. e = 2.718... The function 1/(1 + e^-x) turns any difference into a probability: 0 gives 50 percent, 1 gives 73, 3 gives 95, -3 gives 5.

FITTING: the reward is changed until the probability of all given answers together is as large as possible (maximum likelihood). With networks one uses gradient steps, as in training from examples.

OUR PROGRAM (D2_part1_comparisons_and_offline.py): the reward has 36 numbers, one for each 10 degrees. R is four times the mean of these numbers over the 20 moments of a film. Two costs are added to the fit: neighbouring angles should have similar numbers (weight 0.02), and all numbers should stay small (0.002). Without them the angles that no film shows would stay undecided. At the end the reward is shifted and scaled to the range -1 to 0, so that zeros in the table are good start values.

THE JUDGE sees the angle in the same steps of 10 degrees as the reward and prefers the film with the higher mean height of these steps. It always gives the same answer to the same question. Compared with the exact heights about 60 of 10,000 pairs came in the wrong order, all of them nearly equal (less than 1 cm apart).

WHAT IS NOT GUARANTEED: a reward that puts the heights in the right order is not always enough. Rewards are added up over time, and with another scale a long time in the middle can beat a short time at the top.`,
  );
  wide(s, 'pref', 1.35, 1.35, 25);
  body(s, ['R is the sum of the guessed points of a film, once for film [[a|A]] and once for film [[s|B]]. Only the difference counts: 0 gives 50%, one point more gives 73%, three points more 95%.', '**Fitting:** change the guessed reward until the answers that were really given become as probable as possible.'], 2.9, 1.3);
  cards(
    s,
    [
      ['Our reward', '36 numbers, one for each 10 degrees of the angle.', X.T],
      ['Two extra costs', 'Neighbouring angles get similar numbers, and all numbers stay small.', X.S],
      ['Our judge', 'A program. It compares the mean heights of the films, in steps of 10°.', X.A],
    ],
    0.6,
    4.4,
    12.13,
    1.45,
    { f1: 18, f2: 16 },
  );
  src(s, `${cites('bradley1952', 'christiano2017')}. Settings: own program, December 2026.`, 0.6, 6.55);

  // ---- G4
  s = D.deep(
    'D2.G4',
    'Title only',
    'The loss of DQN, and why it can diverge',
    null,
    `DQN: LOSS AND DIVERGENCE
w are the weights of the learner, w-bar those of the slow copy. The gradient goes only through Q_w(s,a), not through the target. Therefore it is called a semi-gradient. As long as the target stands still, it is an ordinary gradient of an ordinary squared error. But the target moves with the network and the memory changes, so the whole learning does not go down one fixed error.

THE THREE THINGS are known as the deadly triad (Sutton and Barto, chapter 11): function approximation, bootstrapping, off-policy data. Each pair is harmless in the known counterexamples; all three together can diverge, even with linear functions and exact expectations.

DOUBLE DQN (2016): the learner chooses the best next action, the slow copy gives its value. One line of code.

OTHER ADDITIONS in use: prioritised memory, n-step targets, separate heads for value and advantage, distributions instead of mean values.`,
  );
  wide(s, 'G4_loss', 1.35, 1.1, 21);
  cards(
    s,
    [
      ['A network', 'A change for one state also changes all others.', X.T],
      ['A guess in the target', 'The network learns from its own output. Errors can feed themselves.', X.A],
      ['Old experience', 'The data do not come from the present policy. States that it now visits may be missing.', X.S],
    ],
    0.6,
    2.65,
    12.13,
    1.6,
    { f1: 19, f2: 16.5 },
  );
  body(s, ['Any two of the three are usually harmless. **All three together can diverge**, and DQN has all three. The memory and the slow copy make this less likely. They do not exclude it.', '**Double DQN** lets the learner choose the next action and the slow copy give its value. This reduces the overestimation of D2.G2.'], 4.5, 1.7);
  src(s, `${cites('mnih2015', 'vanhasselt2016')}; ${D.cite('sutton2018')}, chapter 11`, 0.6, 6.55);

  s = D.deep(
    'D2.G4',
    'Text left',
    'Settings of our three programs',
    [
      'Every network has two hidden layers with 64 neurons, tanh, and the optimiser Adam. DQN has one that learns, PPO two (actor, critic), SAC three (actor, two critics).',
      'The three programs use experience in different ways: DQN makes one gradient step for every 4 decisions, SAC one for every 2, PPO 80 for every 1,920.',
      'So each decision is used about 16 times by DQN, 32 times by SAC and 10 times by PPO (10 **epochs**), by PPO only immediately after it was collected.',
    ],
    `SETTINGS
All programs are in source/D2/D2_part1_deep_rl.py, about 40 lines for each method, written in JAX.

REUSE: DQN 64 samples per 4 new decisions = 16. SAC 64 per 2 = 32. PPO: 10 rounds (epochs) over the same 1,920 decisions = 10. (A round of training, an epoch, goes once through all collected decisions. It is not a round of practice of 6 seconds.)

PRACTICE PER EXAM: DQN and SAC have an exam every 500 decisions (25 s), PPO after every update of 1,920 decisions (96 s). The time of the first good exam is not more precise than that.

RANDOM MOVES of DQN: 100 percent at the beginning, falling to 5 percent within 8,000 decisions. SAC: the first 1,000 decisions completely random. PPO: initial standard deviation 0.74 before the tanh, learned with the policy.

THE FORMULA of the last slide is what the program calculates: the plain squared error, no limit on large errors. (Many programs use a Huber loss, which grows more slowly for large errors.)

WEIGHTS: the numbers in the table count everything that learns, without the slow copies. The three methods differ in size, in the kind of actions and in the reuse of experience. So the comparison does not isolate one cause.

NO SEARCH: we did not tune the three methods against each other. A comparison of methods for a paper would need this, with the same effort for each.`,
  );
  D.table(
    s,
    [
      ['', 'DQN', 'SAC', 'PPO'],
      ['Actions', '−2, 0, +2 Nm', '−2 to 2 Nm', '−2 to 2 Nm'],
      ['Arms at once', '4', '2', '16'],
      ['Memory (decisions)', '60,000', '30,000', '1,920, then deleted'],
      ['Samples per gradient step', '64', '64', '240'],
      ['Learning rate', '0.001', '0.002 critics, 0.001 actor', '0.003'],
      ['Slow copy, per step', '1%', '1%', 'none'],
      ['Weights that learn', '4,611', '13,636', '8,963'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.25, 1.45, 1.75, 1.58], fs: 15, rowH: [0.42, 0.5, 0.48, 0.6, 0.55, 0.65, 0.5, 0.5] },
  );
  D.txt(s, 'γ = 0.95 for all three. SAC: temperature 0.05. PPO: limit 20%, λ = 0.95.', { x: 5.7, y: 5.8, w: 7.03, h: 0.5, fontSize: 15.5 });
  src(s, OWN, 5.7, 6.5, 7.03);

  // ---- G5
  s = D.deep(
    'D2.G5',
    'Title only',
    'The policy gradient needs no model of the world',
    null,
    `DERIVATION
tau is one complete round (trajectory), R(tau) its sum of discounted rewards, p_theta(tau) its probability under the policy with weights theta.

LINE 1 uses grad p = p x grad ln p.

LINE 2: ln p(tau) = ln p(s0) + sum of ln P(s'|s,a) + sum of ln pi(a|s). Only the last sum depends on theta. The physics P disappears. That is why the robot can learn without knowing it.

A SECOND STEP: a reward that came BEFORE an action cannot depend on it, so these rewards drop out. What remains of R(tau) after time t is gamma^t G_t, where G_t is the sum of the rewards after time t, discounted from t on. This gives the factor gamma^t in the second formula. Without a discount (gamma = 1) it is 1.

IN PRACTICE most programs, ours too, leave the factor gamma^t out. Late actions then count as much as early ones. This is not exactly the gradient of J.

Sutton, McAllester, Singh and Mansour (1999) proved the general version with Q instead of G, and showed under which conditions a learned critic may be used.`,
  );
  wide(s, 'G5_a', 1.35, 1.15, 23);
  body(s, ['J is the expected discounted sum of rewards R of a round τ. The step in the middle uses ∇p = p ∇ln p. So the gradient becomes an **average over rounds**, and we can estimate it by trying.'], 2.65, 0.8);
  wide(s, 'G5_b', 3.55, 1.15, 23);
  body(s, ['The probability of a round is a product of the physics and the policy. Only the policy depends on the weights θ. The physics drops out: **the robot does not have to know it**.', '[[p|G]] is the discounted sum of the rewards after the action. [[g|b]] is the “usual result”, any function of the state (next slide). Most programs leave out the factor γ with the exponent t.'], 4.9, 1.5);
  src(s, `${cites('williams1992', 'sutton1999pg')}`, 0.6, 6.55);

  s = D.deep(
    'D2.G5',
    'Text left',
    '“Minus the usual result” removes noise, not signal',
    [
      'A baseline b(s) adds zero in the average, because all probabilities together are always 1.',
      'For a bell curve of fixed width σ the gradient of ln π is (a − μ)/σ². In the rule with the throws 1/σ² is part of α.',
      'We calculated the exact gradient for the ball, 0.550, and estimated it 200,000 times from eight throws each.',
      'All versions are right **in the average**. They differ in the noise.',
    ],
    `BASELINE, MEASURED
The throw: strength from a bell curve with middle 3.8 m/s and width 0.45 m/s, points exp(-((distance - 4.2 m)/0.8 m)^2), eight throws per estimate, 200,000 estimates.

Mean and standard deviation of the estimate, and how often it points in the wrong direction:
exact: 0.550.
without a baseline: 0.548 +- 0.402, wrong sign 4.4 percent.
with the true mean as a baseline: 0.548 +- 0.252, never wrong in 200,000.
baseline = mean of the other seven throws: 0.548 +- 0.273, never wrong.
all results + 10 points, no baseline: 0.554 +- 8.18, wrong sign 47 percent.

ATTENTION: if the baseline is the mean of ALL eight throws, including the present one, the estimate becomes smaller by the factor 7/8. For large batches it does not matter. The animation of the main slides does this, and it also divides by the spread of the results and makes the curve narrower by a fixed rule. So it shows the idea, not this exact estimate.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.1);
  D.eq(s, P + 'eq_G5_c', 5.85, 1.35, { fs: 17, w: 6.73, h: 1.1 });
  D.table(
    s,
    [
      ['Estimate from 8 throws', 'Mean ± spread', 'Wrong direction'],
      ['no baseline', '0.55 ± 0.40', '4%'],
      ['minus the usual result', '0.55 ± **0.25**', '0%'],
      ['minus the mean of the other seven', '0.55 ± 0.27', '0%'],
      ['all results + 10 points, no baseline', '0.55 ± **8.2**', '47%'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [3.33, 1.9, 1.8], fs: 16.5, rowH: [0.5, 0.58, 0.58, 0.6, 0.6], align: ['left', 'center', 'center'] },
  );
  key(s, 'If all results are large and positive, the direction is almost a coin toss without a baseline.', 5.7, 5.75, 7.03, 0.7, 16.5);
  src(s, OWN, 5.7, 6.55, 7.03);

  // ---- G6
  s = D.deep(
    'D2.G6',
    'Text left',
    'How good was one action? Mix all lengths',
    [
      'The exact advantage is A(s, a) = Q(s, a) − V(s): this action, compared with the usual result. We can only estimate it. The main slides use **one** real step and then the critic. If the critic is wrong, the estimate is wrong.',
      'With many real steps the critic hardly matters, but the noise grows (D2.G2).',
      '**Generalised advantage estimation** mixes all lengths. λ = 0: one step. λ = 1: all steps.',
      'The authors found the best results for λ between 0.92 and 0.99. In our test 0 is clearly the worst value.',
    ],
    `GENERALISED ADVANTAGE ESTIMATION (GAE)
delta_t is the surprise of the critic at time t. A_t adds all later surprises with the weight (gamma lambda)^k. In a program it is one loop from the end of the recording to the beginning: A = delta + gamma lambda A_next.

lambda = 0: A = delta, low noise, full bias of the critic. lambda = 1: A = real sum of rewards minus V(s), full noise. The critic then has no influence on the sum, except at the end of the recording: what comes after it is still guessed by the critic. Only with complete rounds this error is gone.

THE PAPER: Schulman and others (2016), best values gamma 0.96 to 0.99 and lambda 0.92 to 0.99 for the pole on a cart.

MEASURED with our PPO, 30 arms each. First exam above one half (middle one) and arms that stand at the end:
lambda 0: only 16 of 30 ever pass; 5 at the end.
0.5: 27 min; 16. 0.8: 41 min; 19. 0.95: 34 min; 23. 1.0: 32 min; 23.
The differences between 19 and 23 are within chance (D2.G14). Our recordings are short, six seconds, so the noise of lambda = 1 does little harm here.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.6);
  D.eq(s, P + 'eq_G6_delta', 5.95, 1.42, { fs: 20, w: 6.5, h: 0.7 });
  D.eq(s, P + 'eq_G6_gae', 5.95, 2.15, { fs: 20, w: 6.5, h: 0.7 });
  bar(s, ['0', '0.5', '0.8', '0.95', '1'], ['0.0', '0.5', '0.8'].map((q) => NET['ppo_lambda_' + q].end_ok).concat([NET.ppo.end_ok, NET['ppo_lambda_1.0'].end_ok]), ['5B51B8'], 5.7, 3.1, 7.03, 3.3, 'PPO with different λ: how many of 30 arms stand at the end?', 'Bar chart: lambda 0: 5 arms, 0.5: 16, 0.8: 19, 0.95: 23, 1: 23', { dir: 'col', max: 30, lf: 15, xt: 'λ' });
  src(s, `${cites('schulman2016gae')}. ${OWN}`, 5.7, 6.55, 7.03);

  // ---- G7
  s = D.deep(
    'D2.G7',
    'Title only',
    'PPO: four cases, and only two of them are limited',
    null,
    `CLIPPING, ALL CASES
rho is the ratio of the probabilities, 1 at the beginning of each update. A is the advantage, epsilon the limit, for example 0.2.

For A > 0 the formula gives min(rho, 1 + epsilon) A. For A < 0 it gives max(rho, 1 - epsilon) A, because A is negative and the minimum chooses the more negative product.

THE LAST LINE is the reason for the minimum: if an earlier small step has made a bad action MORE frequent by mistake, clipping alone would give a gradient of zero and the mistake would stay. The minimum keeps the gradient alive. The same for the second line.

EXAMPLES with |A| = 1, epsilon 0.2: A = +1: rho 0.5 gives 0.5; rho 1.5 gives 1.2. A = -1: rho 0.5 gives -0.8; rho 1.5 gives -1.5.

THE LIMIT IS SOFT: clipping only removes the gradient of single samples. Other samples still move the network, so rho can leave the interval. Therefore many programs also watch how much the old and the new policy differ (measured as KL divergence). The walking study makes the learning rate 1.5 times smaller when this number is above 0.02, and 1.5 times larger when it is below 0.005.`,
  );
  wide(s, 'G7_clip', 1.35, 1.1, 20);
  D.table(
    s,
    [
      ['Advantage A', 'Ratio ρ', 'Gain', 'Effect on the learner'],
      ['A > 0, good action', 'ρ > 1 + ε, already more frequent', '(1 + ε) A', { t: '**flat:** no reason to go further', color: X.S }],
      ['A > 0, good action', 'ρ < 1 − ε, became rarer by mistake', 'ρ A', 'full gradient: make it more frequent'],
      ['A < 0, bad action', 'ρ < 1 − ε, already rarer', '(1 − ε) A', { t: '**flat:** no reason to go further', color: X.S }],
      ['A < 0, bad action', 'ρ > 1 + ε, became more frequent by mistake', 'ρ A', 'full gradient: make it rarer'],
    ],
    { x: 0.6, y: 2.65, w: 12.13, colW: [2.5, 4.4, 1.5, 3.73], fs: 16.5, rowH: [0.45, 0.55, 0.55, 0.55, 0.55], align: ['left', 'left', 'center', 'left'] },
  );
  body(s, ['Between 1 − ε and 1 + ε the gain is ρ A. The minimum makes the gain a **careful** estimate: the clipped version counts only when it is smaller.'], 5.6, 0.75);
  src(s, cites('schulman2017'), 0.6, 6.55);

  s = D.deep(
    'D2.G7',
    'Text left',
    'How large should the limit be? Test it',
    [
      'The authors compared three limits on seven simulated tasks. 0.2 had the best average score (0.82), before 0.1 (0.76) and 0.3 (0.70).',
      'On our arm a small limit is slow but steady. A large one is not faster and forgets the skill again. Without a limit no arm passes a single exam.',
      'A later study found that details of the programs explain a large part of the success of PPO: scaling of rewards, falling learning rate, start values of the network.',
    ],
    `LIMIT, MEASURED
30 arms each, 400,000 decisions (333 minutes). Middle first exam, arms that stand at the end:
0.05: 62 min, 28 of 30.
0.1: 43 min, 25.
0.2: 34 min, 23.
0.4: 50 min, 6 (29 arms passed at some moment).
none: no arm ever passed.

We kept 10 rounds (epochs) over the same data and a high learning rate (0.003). With fewer epochs a version without a limit may work.

SETTINGS OF THE WALKING STUDY (Rudin and others 2022): 4,096 robots, 24 decisions each (0.48 s), 98,304 per update, mini-batches of 24,576, 5 epochs, limit 0.2, gamma 0.99, lambda 0.95, entropy 0.01, learning rate adapted to a KL target of 0.01.
Our PPO: 16 arms, 120 decisions, mini-batches of 240, 10 epochs.

A SHORT ROLLOUT of 24 steps works because the critic replaces the rest. When a round ends only because the time is over, the value of the last state must be added; in the study this gave 10 to 20 percent more reward.

LITERATURE: Engstrom and others (2020).`,
  );
  {
    const k = ['ppo_clip_0.05', 'ppo_clip_0.1', 'ppo', 'ppo_clip_0.4', 'ppo_clip_1000000000.0'];
    bar(s, ['5%', '10%', '20%', '40%', 'no limit'], k.map((q) => NET[q].end_ok), ['5B51B8'], 5.7, 1.35, 7.03, 3.7, 'How many of 30 arms stand at the end?', 'Bar chart: limit 5 percent: 28 arms, 10 percent: 25, 20 percent: 23, 40 percent: 6, no limit: 0', { dir: 'col', max: 34, lf: 15, xt: 'limit ε' });
  }
  key(s, 'First good exam of the middle arm: **62 minutes** (5%), **43** (10%), **34** (20%), **50** (40%), never (no limit).', 5.7, 5.2, 7.03, 1.05, 16.5);
  src(s, `${cites('schulman2017', 'engstrom2020')}. ${OWN}`, 5.7, 6.5, 7.03);

  // ---- G8
  s = D.deep(
    'D2.G8',
    'Title only',
    'SAC: the goal contains the entropy of the policy',
    null,
    `SOFT ACTOR-CRITIC
H is the entropy, the average of -ln pi. For a bell curve it is ln(sigma) + 1.42. A wide curve has a high entropy.

THE TARGET y is used for both critics. It contains three ideas:
1. a' is drawn from the present policy, not taken from the memory. So old experience can be used: off-policy.
2. The minimum of two slow copies works against overestimation.
3. -alpha ln pi(a'|s') is the reward for staying undecided in the next state.

THE ACTOR is trained by moving a = tanh(mu + sigma x noise) uphill on the critic: maximise min Q(s, a) - alpha ln pi(a|s). The gradient goes through the action (reparametrisation).

THE BEST POLICY for a given Q is pi proportional to exp(Q / alpha), the Boltzmann distribution of the main slide.

THE TANH keeps the action a between -1 and 1. The torque is 2 Nm x a. The correction term is needed because tanh squeezes the bell curve; without it the entropy is wrong near the limits. (The entropy here belongs to a. For the torque itself ln 2 would be added for each motor; this constant changes nothing for the learner as long as the wanted entropy is meant in the same way.)`,
  );
  wide(s, 'G8_obj', 1.35, 1.1, 22);
  body(s, '[[a|α]] is the temperature. H is the **entropy**: large if the policy is undecided, small if it is sure.', 2.6, 0.45);
  wide(s, 'G8_target', 3.15, 1.1, 22);
  body(s, 'The target y for both critics takes the **smaller** of two slow copies. This works against overestimation. The action a′ is drawn from the present policy, so old experience from the memory can be used.', 4.4, 0.85);
  D.card(s, 0.6, 5.4, 12.13, 0.8);
  D.eq(s, P + 'eq_G8_tanh', 0.85, 5.4, { fs: 20, w: 11.6, h: 0.8 });
  body(s, 'a is the torque divided by 2 Nm. The tanh keeps it between −1 and 1. The last term corrects the probability.', 6.27, 0.35, { fontSize: 15 });
  src(s, `${cites('haarnoja2018')} and arXiv:1812.05905`, 0.6, 6.65);

  s = D.deep(
    'D2.G8',
    'Text left',
    'The temperature must fit the size of the rewards',
    [
      'The temperature is measured in points. If all rewards are ten times as large, it must be ten times as large, too.',
      'On our arm, with rewards from −1 to 0, values from 0.01 to 0.2 work for all 30 arms. At 0 the arm decides too early, at 0.5 staying undecided pays more than standing.',
      'Newer versions adjust α by themselves. The user gives a **wanted entropy** H̄, usually minus the number of motors. If the policy is too sure, α rises.',
    ],
    `TEMPERATURE, MEASURED
30 arms each, 25 minutes of practice. Arms that stand at the end, middle first exam:
0: 1 of 30.
0.01: 30, 3.8 min.
0.05: 30, 2.9 min (the setting of the main slides).
0.2: 30, 4.2 min.
0.5: 0. 1.0: 0.

With temperature 0 nothing rewards trying any more after the random start (1,000 decisions). The program still draws every push from the curve, and the curve keeps a smallest width (standard deviation 0.018 before the tanh). So the trying does not stop completely, but it can become very small, and only 1 of 30 arms stands.

AUTOMATIC TEMPERATURE (Haarnoja and others, "Soft actor-critic algorithms and applications", 2018): minimise J(alpha). Its gradient is entropy minus wanted entropy. The wanted value of the paper is minus the number of action dimensions, for example -6 for six motors. (Entropies of continuous variables can be negative.)

REAL ROBOTS in the same paper: a small four-legged robot learned to walk in about 2 hours of real training. A three-finger hand learned to turn a valve from camera pictures in 20 hours.`,
  );
  bar(s, ['0', '0.01', '0.05', '0.2', '0.5', '1'], [NET['sac_temperature_0.0'].end_ok, NET['sac_temperature_0.01'].end_ok, NET.sac.end_ok, NET['sac_temperature_0.2'].end_ok, NET['sac_temperature_0.5'].end_ok, NET['sac_temperature_1.0'].end_ok], ['5B51B8'], 5.7, 1.35, 7.03, 3.7, 'How many of 30 arms stand at the end?', 'Bar chart: temperature 0: 1 arm, 0.01: 30, 0.05: 30, 0.2: 30, 0.5: 0, 1: 0', { dir: 'col', max: 36, lf: 15, xt: 'temperature α' });
  D.card(s, 5.7, 5.3, 7.03, 1.0);
  D.eq(s, P + 'eq_G8_temp', 5.95, 5.3, { fs: 21, w: 6.5, h: 1.0 });
  src(s, `${cites('haarnoja2018apps')}, arXiv:1812.05905. ${OWN}`, 5.7, 6.5, 7.03);

  // ---- G9
  s = D.deep(
    'D2.G9',
    'Text left',
    'Distribution mismatch: asked about places without data',
    [
      'The recordings come from an old policy β. The new policy wants to act differently. It needs values of actions that are not in the data.',
      'The maximum over the actions chooses the values that are too high by mistake, and each step of learning carries the error further.',
      'Here the normal rule promises **−0.5** points from hanging. A good arm collects about **−12.7**.',
    ],
    `DISTRIBUTION MISMATCH
The survey of Levine and others (2020) calls distribution shift the central difficulty of offline reinforcement learning. Two parts:
- wrong actions: the target asks for max Q(s', a') with actions that beta never took in s'.
- wrong states: the new policy drifts to states that are not in the data. The same happens with copying, see part 2.

More data of the same policy do not help much: the missing actions stay missing.

WITH A LEARNER THAT CAN TRY, the error repairs itself: it tries the action, and the number falls. Offline it cannot.

TWO WAYS OUT: make the values of unseen actions small on purpose (CQL), or never ask for them (IQL). Next slide.

NUMBERS of the table: recordings with 10 percent random moves, 5 minutes. Pairs of cell and action in the data: 785 of 2,700 (middle of 50 recordings), with 25 minutes 1,414.`,
  );
  {
    const o = CMP.off,
      row = (n, k) => [n, ...['careful', 'copy'].map((q) => ({ t: String(o[k][q][1]) })), Math.round(o[k].seen).toLocaleString('en-US')];
    D.table(
      s,
      [
        ['Recording (good arms)', 'Careful', 'Copy', 'Pairs seen'],
        row('no random moves, 5 min', 'no random|6000'),
        row('10% random, 5 min', '10% random|6000'),
        row('10% random, 25 min', '10% random|30000'),
        row('30% random, 25 min', '30% random|30000'),
        row('half random, 25 min', 'half random|30000'),
        row('only random, 25 min', 'all random|30000'),
      ],
      { x: 5.7, y: 1.35, w: 7.03, colW: [3.13, 1.25, 1.15, 1.5], fs: 16, rowH: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5], align: ['left', 'center', 'center', 'center'] },
    );
    D.txt(s, 'Arms that stand, of 50. The normal rule: never more than 2. There are 2,700 pairs of cell and action.', { x: 5.7, y: 4.95, w: 7.03, h: 0.6, fontSize: 15, color: X.G });
  }
  key(s, 'More data help only if they contain other actions.', 5.7, 5.65, 7.03, 0.75);
  src(s, `${cites('levine2020offline')}. ${OWN}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D2.G9',
    'Title only',
    'Two careful methods: CQL and IQL',
    null,
    `CQL AND IQL
CONSERVATIVE Q-LEARNING (Kumar and others 2020). The first expectation pushes down the values of all actions (the logarithm of the sum is a soft maximum), the second one pushes up the values of the actions in the data. kappa says how careful. With a sufficiently large factor the learned value is, in expectation, a lower bound of the true value of the policy. Our careful rule for the table is related, but it is not CQL: it sets every unseen pair to -20, the worst value that this arm can have. CQL has no such floor. It pushes a value down as long as the policy likes the action.

IMPLICIT Q-LEARNING (Kostrikov, Nair and Levine, 2022). It never asks for an action that is not in the data. V(s) is an expectile of Q over the actions in the data: with tau = 0.5 it is the mean, with tau near 1 it comes close to the maximum of the actions that were really seen. The paper uses tau = 0.7 for walking tasks and 0.9 for the maze tasks. THE COMPLETE METHOD has three parts: V learns from Q with the formula of the slide; Q learns from the real next state, target r + gamma V(s'); the actor copies the actions of the data, weighted with exp(beta x advantage). None of the three asks for an action that is not in the data.

ONE STEP LATER in practice: first learn offline, then continue on the robot with few new tries. Both papers discuss it.`,
  );
  wide(s, 'G9_cql', 1.35, 1.1, 22);
  body(s, '**CQL** adds a cost to the usual error: values of all actions are pushed down, values of the actions in the data are pushed up. κ says how careful the learner is. What was not seen usually ends low.', 2.6, 0.85);
  wide(s, 'G9_iql', 3.6, 1.1, 22);
  body(s, '**IQL** never asks for an action outside the data. V is an average over the seen actions that gives more weight to the good ones, with τ near 1 almost only to the best. Q learns from r + γV(s′), and the actor copies the better actions.', 4.85, 0.85);
  key(s, 'CQL: pessimistic about the unknown. IQL: does not ask about the unknown.', 0.6, 5.8, 12.13, 0.65, 17);
  src(s, cites('kumar2020cql', 'kostrikov2022iql'), 0.6, 6.6);

  s = D.deep(
    'D2.G9',
    'Text left',
    'When is offline learning better than copying?',
    [
      'If the recorded arm is good, copying is as good and much simpler.',
      'We recorded 50 arms after only 30 minutes of practice. They reach the top but do not stay: up for 25% of the time.',
      'Copying repeats this behaviour. Careful learning combines good parts of different bad rounds. This is called **stitching**.',
      'With 100 minutes of recordings 35 of 50 arms stand, although the recorded arms do not.',
    ],
    `STITCHING, MEASURED
The recorded arms stopped their training after 300 rounds. Each one passed the top but was up for less than half of its exam. Recordings with 10 percent random moves.

Arms that stand (up for more than half of the exam), of 50:
5 minutes: careful 13, copying 1.
25 minutes: careful 27, copying 0.
100 minutes: careful 35, copying 0.
Average time at the top, 100 minutes: careful 64 percent, copying 25 percent, recorded arms 25 percent.

WHY DOES IT WORK? One round contains a good way up and then a mistake. Another round contains a good moment of balancing. The rule of learning connects the two at a common cell.

COPYING here takes the most frequent action of each cell. This can remove single mistakes of the recorded arm.

BETTER THAN THE RECORDED ARM, by any amount, of 50: careful 41, 45 and 46; copying 13, 3 and 1. So 17 of 150 copies were better than their recording, but only one of them passed the exam. 115 of the 150 copies got exactly the same result as the recorded arm. As a rule copying repeats what it saw.

DECISION: good recordings, one clear way: copy (part 2). Mixed recordings with rewards: offline learning.`,
  );
  {
    const k = ['5', '25', '100'];
    s.addChart(
      pres.charts.BAR,
      [
        { name: 'careful learning', labels: k.map((q) => q + ' min'), values: k.map((q) => DEEP.stitch[q].careful[1]) },
        { name: 'copying', labels: k.map((q) => q + ' min'), values: k.map((q) => DEEP.stitch[q].copy[1]) },
      ],
      { x: 5.7, y: 1.35, w: 7.03, h: 4.0, barDir: 'col', barGrouping: 'clustered', chartColors: ['2E9E5B', '5F6E7B'], barGapWidthPct: 60, ...D.chartFonts, catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 42, valGridLine: { style: 'none' }, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0', dataLabelFontSize: 16, dataLabelFontBold: true, showLegend: true, legendPos: 'b', legendFontSize: 14, showTitle: true, title: 'Recordings of weak arms: how many of 50 learners stand?', titleFontSize: 15, titleColor: X.INK, altText: 'Bar chart: careful learning 13, 27 and 35 arms after 5, 25 and 100 minutes of recordings, copying 1, 0 and 0', objectName: 'Stitching' },
    );
  }
  key(s, 'Better than the recorded arm: 132 of 150 careful learners, but only 17 of 150 copies.', 5.7, 5.5, 7.03, 0.9, 17);
  src(s, OWN, 5.7, 6.55, 7.03);

  // ---- G10
  s = D.deep(
    'D2.G10',
    'Title only',
    'The nine terms of the walking study, with weights',
    null,
    `NINE TERMS
From Rudin and others (2022), table in the appendix. dt is the time of one decision, 0.02 s. All terms are added.

phi turns an error into points: error 0 gives 1, an error of 0.5 m/s gives exp(-1) = 0.37.

FEET AIR TIME: for each foot that touches the ground, (time in the air - 0.5 s). Shorter steps than half a second cost points, longer ones give points. The user must ask for a movement at the same time, otherwise the robot would step on the spot.

READ THE SIZES: following the speed can give at most 1 x dt per decision. A vertical speed of 0.5 m/s costs 4 x 0.25 = 1 x dt. So hopping eats all points.

THE TORQUE TERM looks tiny, but torques are large numbers: twelve motors with 30 Nm cost 12 x 900 x 0.00002 = 0.22 x dt. This is a fifth of the most that following the speed can give (1 x dt = 0.02 points per decision).

The weights belong to this robot (ANYmal, about 50 kg). For another robot they must be chosen again.`,
  );
  D.table(
    s,
    [
      ['Gives points', 'Weight'],
      ['follow the wanted speed, φ(error)', '+1'],
      ['follow the wanted turn, φ(error)', '+0.5'],
      ['time of the feet in the air, minus 0.5 s', '+2'],
    ],
    { x: 0.6, y: 1.4, w: 5.95, colW: [4.55, 1.4], fs: 16, rowH: [0.45, 0.5, 0.5, 0.5], align: ['left', 'center'] },
  );
  D.table(
    s,
    [
      ['Costs points', 'Weight'],
      ['vertical speed²', '−4'],
      ['roll and pitch speed²', '−0.05'],
      ['joint accelerations² and speeds²', '−0.001'],
      ['torques²', '−0.00002'],
      ['change of the command²', '−0.25'],
      ['number of collisions', '−0.001'],
    ],
    { x: 6.78, y: 1.4, w: 5.95, colW: [4.35, 1.6], fs: 16, rowH: [0.45, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46], align: ['left', 'center'] },
  );
  formula(s, P + 'eq_G10_track', ['φ turns an error into points. No error: 1. An error of 0.5 m/s: 0.37.', 'All weights are multiplied by the time of one decision, 0.02 s.'], 0.6, 4.85, 12.13, 1.4, { fs: 23, split: 4.2, size: 17 });
  src(s, `${cites('rudin2022')}, appendix`, 0.6, 6.5);

  s = D.deep(
    'D2.G10',
    'Text left',
    'What is varied, and how much noise is added',
    [
      'In every decision each measured value gets a random error. The sizes come from measurements on the real robot.',
      'Friction is chosen once for each robot. Every 10 seconds a push changes the speed of the body.',
      'The real robot was limited to 0.6 m/s on stairs, because its height map was less exact than the one in the training.',
      'A round that ends only because the time is over is not a failure. If this is treated correctly, the reward is 10 to 20% higher.',
    ],
    `NOISE AND RANGES
From Rudin and others (2022): uniform noise with the given limits. Friction coefficient uniform in 0.5 to 1.25. Pushes: up to +-1 m/s in both horizontal directions.

LEVELS: a robot moves up when it leaves its 8 m field, and down when it covered less than half of the distance that the command asked for. At the highest level it goes to a random one.

TIME-OUT: when a round is cut after 20 seconds, the critic must be asked for the value of the last state (bootstrapping). Otherwise the learner believes that something bad happened.

THE HUMANOID STUDY (Hu and others 2026): friction 0.8 to 1.2, a push every 1 to 3 seconds, delay 0 to 25 ms, 78 inputs, 23 joints moved by the policy, 16,384 copies, policy at 50 Hz, motor bus at 200 Hz. The authors built the measured motors and the measured delay into the simulator. They say openly that they did not test on the real robot how much the delay alone brings.`,
  );
  D.table(
    s,
    [
      ['Measured value', 'Noise, uniform'],
      ['Joint angles', '± 0.01 rad (0.6°)'],
      ['Joint speeds', '± 1.5 rad/s'],
      ['Speed of the body', '± 0.01 m/s'],
      ['Turning speed of the body', '± 0.2 rad/s'],
      ['Direction of gravity', '± 0.05'],
      ['Heights of the ground', '± 0.1 m'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.9, 3.13], fs: 17.5, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  src(s, `${cites('rudin2022')}, appendix`, 5.7, 6.5, 7.03);

  // ---- G11
  s = D.deep(
    'D2.G11',
    'Title only',
    'Two ways to use hidden knowledge of the simulator',
    null,
    `HIDDEN (PRIVILEGED) KNOWLEDGE
TEACHER AND STUDENT (Lee and others 2020). The teacher gets friction, contact forces and the shape of the ground. The student gets only joint sensors and the inertial sensor, with a history. A temporal convolutional network reads this history. The student is trained to give the same actions and the same inner description of the world as the teacher. It walks in the simulator itself while the teacher comments (DAgger, part 2), so its own mistakes are in the data.

In tests outside: mud, snow, rubble, thick plants, water. The simulator contained only rigid ground.

ASYMMETRIC ACTOR-CRITIC (Pinto and others 2018): one training instead of two. The critic is used only in the simulator, so it may see everything.

LIMIT OF BOTH: if the robot has to ACT differently for different hidden values, these values must leave traces in what its sensors feel. A student cannot copy a teacher that avoids a hole which the student cannot perceive.

WITHOUT A TRACE a critic with hidden knowledge can still help the training: it knows why some rounds gave fewer points, so its judgement has less noise. But the actor then learns one behaviour for all hidden values, the one that is best on average.`,
  );
  D.table(
    s,
    [
      ['', 'Teacher and student', 'Critic with hidden knowledge'],
      ['**Trainings**', 'two: first trying, then copying', 'one'],
      ['**Sees everything**', 'the teacher', 'only the critic'],
      ['**Real sensors, memory**', 'the student', 'the actor'],
      ['**Goes onto the robot**', 'the student', 'the actor'],
      ['**Strong because**', 'copying a good teacher is easy', 'simple, no second training'],
      ['**Weak because**', 'the teacher may do things that the student cannot know', 'the actor must still find everything by trying'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 4.6, 4.63], fs: 17, rowH: [0.45, 0.6, 0.6, 0.6, 0.6, 0.6, 0.8] },
  );
  body(s, 'The robot can **act** differently only if the hidden value leaves a trace in its sensors. Friction does: the foot slips. A hole that it cannot feel or see does not.', 5.75, 0.75);
  src(s, cites('lee2020', 'pinto2018'), 0.6, 6.55);

  // ---- G12
  s = D.deep(
    'D2.G12',
    'Text left',
    'Random search: how our half dog learned',
    [
      'The policy is linear. For each leg: 2 changes of the target angles = 2 rows of W × 11 inputs. The front legs share two rows, the hind legs the other two.',
      '100 rounds: draw 12 random changes Δ. Test W + νΔ and W − νΔ. Keep the 6 pairs with the best single result, and move W with the formula.',
      'No critic, no gradient, no memory: only the rewards of a run.',
      'On standard walking tasks it can compete with network methods (study, 2018).',
    ],
    `AUGMENTED RANDOM SEARCH
Mania, Guy and Recht (2018). R+ and R- are the rewards of the two tests of a pair. The pairs are sorted by the larger of the two. sigma_R is the standard deviation of the 12 rewards of the used pairs (plus 0.000001, so that we never divide by zero). Ours: 12 directions, best 6, nu = 0.08, alpha = 0.06, runs of 4 s.

The authors reported at least 15 times less computing than the fastest competing method without a model, and they tested with 100 random seeds. Their conclusion was also a warning: the standard walking tasks are easier than people thought, and few seeds hide a large spread.

THE CLOCK: two of the 11 inputs are sine and cosine of a phase with 2 turns per second. The front left and the hind right leg get the same phase, the other two are half a turn later. Without the clock the policy is a pure function of the present state, and a linear one has difficulty in making a rhythm. Result: 12 of 12 against 0 of 12. The outputs are limited to -1 to 1, multiplied by 0.6 rad and added to the angles of the resting pose (hip 0.75, knee -1.45 rad). A simple controller at each joint then pulls it to this target angle.

WHEN TO USE IT: few parameters (below some thousands), fast simulator, reward only at the end of a run. With 4,611 or more weights gradients are much better.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.5);
  D.eq(s, P + 'eq_G12_ars', 5.95, 1.35, { fs: 24, w: 6.5, h: 1.5 });
  D.table(
    s,
    [
      ['Symbol', 'Meaning', 'Half dog'],
      ['b', 'number of best pairs', '6 of 12'],
      ['ν', 'size of the random changes', '0.08'],
      ['[[a|α]]', 'step size', '0.06'],
      ['σ with index R', 'spread of the rewards of these pairs', 'measured'],
    ],
    { x: 5.7, y: 3.1, w: 7.03, colW: [1.8, 3.73, 1.5], fs: 16.5, rowH: [0.45, 0.5, 0.5, 0.5, 0.5] },
  );
  key(s, 'A good first test if there are few numbers and a fast simulator.', 5.7, 5.7, 7.03, 0.75, 16.5);
  src(s, cites('mania2018'), 5.7, 6.55, 7.03);

  // ---- G13
  s = D.deep(
    'D2.G13',
    'Text left',
    'Why imagined futures drift away',
    [
      'ε is the error of the model in one step. L says how strongly the system itself pulls two neighbouring states apart in one step.',
      'This is an upper limit. If L < 1, old errors fade. If L = 1, they add up to at most n ε. If L > 1, they can grow like compound interest.',
      'Near the top our arm is such a case: a small difference decides to which side it falls. So the **middle** error is small, but one test in ten is very wrong.',
      'Therefore: short plans, and look again after every step.',
    ],
    `GROWTH OF ERRORS
The formula follows from e(n+1) <= L e(n) + epsilon, with e(0) = 0. L is a Lipschitz constant of the learned model, for the same actions in both and one fixed way to measure distances between states; epsilon is the largest one-step error on the way. It is a worst case; real errors can also cancel. For L = 1 the fraction is replaced by n.

NUMBERS FOR THE ARM near the top: the linearised pendulum has the eigenvalue lambda = -b/(2I) + sqrt((b/2I)^2 + m g l / I) = -0.39 + sqrt(0.15 + 27.6) = 4.88 per second. In 50 ms this part of a difference grows by exp(4.88 x 0.05) = 1.28, in one second about 130 times. A difference of the angle alone, with equal speeds, grows about 70 times in one second (the rest of it dies out). So 0.1 degrees become 7 degrees.

MEASURED (30 trainings with 30 tests each, 10 s of practice): middle error 0.9, 1.3, 2.4 degrees after 0.5, 1, 2 s. 90 percent of the tests are below 17.8, 31.4 and 77.8 degrees.

WHY PLANNING STILL WORKS: after 50 ms the arm measures its true state, so n starts again at zero.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.15);
  D.eq(s, P + 'eq_G13_err', 5.95, 1.35, { fs: 23, w: 6.5, h: 1.15 });
  {
    const t = Array.from({ length: 41 }, (_, i) => i * 0.05);
    lines(s, t, [['middle test', [0, ...MOD['10'].err], 't'], ['one test in ten is worse than this', [0, ...MOD['10'].q90], 'a']], 5.7, 2.65, 7.03, 3.75, {
      title: 'Error of the imagined angle (degrees), 10 s of practice',
      xt: 'imagined seconds',
      xu: 0.5,
      x1: 2,
      lo: 0,
      hi: 80,
      unit: 20,
      alt: 'Line chart: the middle error stays below 3 degrees for two seconds, the 90 percent line rises to about 78 degrees',
    });
  }
  src(s, OWN, 5.7, 6.55, 7.03);

  s = D.deep(
    'D2.G13',
    'Text left',
    'How long must a plan be, and how many plans?',
    [
      'The planner needs a plan long enough to see the gain of a swing. We tested 30 arms for each length, with 400 plans.',
      'Up to 0.2 seconds no arm stands. 0.4 seconds is already enough. It is much shorter than the way to the top (1.4 seconds): the arm pumps the swing step by step.',
      'With too few plans the good one is not found. This happens with the learned model earlier than with the exact physics.',
    ],
    `LENGTH AND NUMBER OF PLANS
Random plans, each push held for 0.2 s, the best plan of the last step is kept as one candidate (random shooting with memory). Model from 10 s of practice.

LENGTH with 400 plans, arms that stand (learned model / exact physics): 0.05, 0.1, 0.15, 0.2 s: 0 / 0. 0.4 to 1.8 s: 30 / 30. 3.0 s: 28 / 29.

NUMBER with 1.8 s: 20 plans: 14 / 30. 50: 26 / 30. 100: 30 / 30. 400: 30 / 30.
So with the exact physics 20 plans are enough, with the learned model 100 are needed. A planner chooses the plan with the best prediction, and among wrong predictions the too good ones win. More plans also mean more chances to find a good one again in the next step.

THE LIMIT between 0.2 and 0.4 s belongs to this arm and this reward (height counts at every moment). With the reward "top" the plan must reach the top.

BETTER SEARCH: draw new plans around the best ones (cross-entropy method, MPPI) instead of completely random ones. C7 is about it.`,
  );
  {
    const k = ['1', '2', '4', '8', '16', '36', '60'];
    bar(s, k.map((q) => String(+(q * 0.05).toFixed(2))), k.map((q) => DEEP.plan[`${q}|400`].learned), ['5B51B8'], 5.7, 1.35, 7.03, 2.85, 'Length of the plan (seconds): how many of 30 arms stand?', 'Bar chart: 0.05, 0.1 and 0.2 seconds: 0 arms; 0.4, 0.8 and 1.8 seconds: 30 arms; 3 seconds: 28 arms', { dir: 'col', max: 37, lf: 15 });
    D.table(
      s,
      [
        ['Number of plans (1.8 s)', 'Learned model', 'Exact physics'],
        ...['20', '50', '100', '400'].map((q) => [q, String(DEEP.plan[`36|${q}`].learned), String(DEEP.plan[`36|${q}`].exact)]),
      ],
      { x: 5.7, y: 4.35, w: 7.03, colW: [2.83, 2.1, 2.1], fs: 16, rowH: [0.42, 0.4, 0.4, 0.4, 0.4], align: ['center', 'center', 'center'] },
    );
  }
  src(s, `${OWN} Arms that stand, 30 for each value.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D2.G13',
    'Title only',
    'Two directions of research with learned models',
    null,
    `LITERATURE
ENSEMBLES (Chua and others 2018, PETS): several networks learn from the same experience with different random samples. Where data are missing, they disagree. The planner calculates each plan with all of them and takes the average of the points. So the uncertainty goes into the result, but an uncertain plan is not forbidden: 0 and 10 points still beat 4 and 4. Some later methods add an extra cost where the models disagree. On the simulated half-cheetah the method needed about 8 times fewer samples than SAC and 125 times fewer than PPO for the same result (numbers of the authors).

IMAGINED PRACTICE (Dreamer; Hafner and others 2025, Nature): an encoder turns pictures into a small inner state, the model predicts this state, and an actor-critic practises in the predicted world. The same settings worked on more than 150 tasks. DayDreamer (Wu and others 2023) is the version on real robots of the main slides.

THE SAME DANGER in both: the learner exploits mistakes of the model. In C2 a learner exploited mistakes of the simulator. Protection: disagreement as a warning, short imagined paths, always new real experience.

LARGE VIDEO MODELS as world models are part of D3.`,
  );
  D.table(
    s,
    [
      ['', 'Several models that vote', 'An actor that practises inside the model'],
      ['**Idea**', 'train 5 networks; where they disagree, data are missing; average their points', 'predict a small inner state instead of pictures'],
      ['**Decision**', 'plan again at every step', 'one pass through the actor, fast'],
      ['**Example**', 'PETS, 2018', 'Dreamer, 2025; DayDreamer on real robots, 2023'],
      ['**Reported**', 'about 8 times less practice than SAC on a simulated runner', 'the same settings for more than 150 tasks'],
      ['**Danger**', 'much computing while the robot acts', 'the actor uses mistakes of the model'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [1.8, 5.0, 5.33], fs: 17, rowH: [0.5, 0.75, 0.7, 0.7, 0.75, 0.7] },
  );
  body(s, 'Common protection: imagine only short paths, start from real states, and add new real experience all the time.', 5.8, 0.5);
  src(s, `${cites('chua2018', 'hafner2025', 'wu2023')}. Numbers of the authors.`, 0.6, 6.55);

  // ---- G14
  s = D.deep(
    'D2.G14',
    'Text left',
    'Five good runs do not prove much',
    [
      'At the end 23 of our 30 PPO arms stand, 7 do not. Suppose we had trained only five.',
      'With probability 0.26 all five are good, and we would write “PPO always works here”.',
      'The table shows which true success rates fit to a result (95% interval). After 5 of 5 good runs the true rate can still be 57%.',
      'To see a difference between 70% and 90% you need far more than ten runs.',
    ],
    `HOW MANY RUNS
Intervals of Wilson for a proportion, 95 percent. Calculated in D2_part1_numbers.py.

(23/30)^5 = 0.265. At least four of five good: 0.67. At most two of five good: 0.09.

HOW MANY RUNS to distinguish 70 from 90 percent with 80 percent power at the 5 percent level: about 60 runs for each method.

A CLASSIC (Henderson and others 2018): ten runs of the same program with the same settings, divided into two groups of five, gave two average curves that looked like two different methods.

WHAT IS RANDOM IN A RUN: start values of the network, start states, random moves, the order of the data, on graphics cards also the order of additions.

THE SAME QUESTION for tests on a real robot is topic D2.9 in part 2.`,
  );
  D.table(
    s,
    [
      ['Result', 'Share', 'The true rate can be'],
      ['5 of 5', '100%', '57% to 100%'],
      ['4 of 5', '80%', '38% to 96%'],
      ['8 of 10', '80%', '49% to 94%'],
      ['24 of 30', '80%', '63% to 90%'],
      ['80 of 100', '80%', '71% to 87%'],
      ['30 of 30', '100%', '89% to 100%'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.1, 1.7, 3.23], fs: 17.5, rowH: [0.48, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5], align: ['left', 'center', 'center'] },
  );
  formula(s, P + 'eq_G14_five', 'All five of five runs are good, although the true rate is only 23 of 30.', 5.7, 5.2, 7.03, 1.15, { fs: 23, split: 2.6, size: 16.5 });
  src(s, `${cites('henderson2018')}. ${OWN}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'D2.G14',
    'Title only',
    'How to report a comparison of learners',
    null,
    `REPORTING
Agarwal and others (2021, "Deep reinforcement learning at the edge of the statistical precipice") looked at published comparisons: 3 to 10 runs are common because each one is expensive. They recommend intervals instead of single numbers, the interquartile mean (the average of the middle half of all runs), and curves that show the whole distribution. Their program library is called rliable.

FIRST OR LAST? "Time until the first good exam" and "good at the end" can give another order. Our PPO: all 30 arms pass an exam at some moment, 23 stand at the end. Say before the test which one counts.

THE BEST OF MANY SETTINGS: if you try 50 settings with one run each and report the best, you report luck. Choose the settings with one group of seeds and test with another one.

OUR OWN NUMBERS: 50 arms for tables, 30 for networks and models, 12 half dogs. The settings were chosen with fewer runs and were not optimised for each method.`,
  );
  rows(
    s,
    [
      ['Decide before', 'Number of runs, time of practice, and what counts: the first good exam or the end.', X.S],
      ['Show the spread', 'An interval or all curves. The average alone hides the runs that failed.', X.T],
      ['Same effort for all', 'Search settings for every method equally long, also for the old one.', X.A],
      ['New random numbers', 'Choose the settings with one group of runs, and test with another group.', 'B9770E'],
      ['Name the computer', 'Practice of the robot, computing time, and the machine are three different facts.', X.G],
    ],
    0.6,
    1.4,
    12.13,
    0.86,
    0.14,
    3.4,
    { f1: 19, f2: 17 },
  );
  src(s, cites('henderson2018', 'agarwal2021'), 0.6, 6.55);

  await D.save(path.join(__dirname, '../decks/D2_1_Learning_by_Trying.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
