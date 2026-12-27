// Lecture E7 "Does it really help?", one deck.   node E7/E7_deck.js   ->  decks/E7_Does_It_Really_Help.pptx
// Order: opening, E7.1 to E7.6, exercise, wrap-up, Go deeper (E7.G1 to E7.G10).
// Numbers: E7/E7_numbers.py, E7_deeper_numbers.py; exercise: E7_webots_experiments.py. Pictures: README.md in this folder.
const fs = require('fs'),
  path = require('path');
const NAME = 'Does it really help?';
const H = require('../lib/head.js')('E7', NAME, 0, 'E7_title_picture.jpg');
const { D, pres, X, A, G, S, W, src, cap, lines, cites } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const WB = rd('E7_webots.json'),
  N = rd('E7_numbers.json'),
  N2 = rd('E7_deeper_numbers.json');
const AMBER = 'B9770E',
  GRN = '1E7A44',
  RED = 'B5301A'; // text colours that are dark enough on white
const E = 'E7_eq_';
// results of the exercise in Webots: mean of the five runs, written the same way everywhere
const mean = (n, k = 'change') => { const v = Object.values(WB[n]).map((r) => r[k]); return v.reduce((a, b) => a + b, 0) / v.length; };
const all = (n, k = 'change') => Object.values(WB[n]).map((r) => r[k]);
const f0 = (v, d = 0) => (v < 0 ? '−' : '') + Math.abs(v).toFixed(d);
const pc = (n, k = 'change') => { const v = Math.round(mean(n, k)); return (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v) + '%'; };
const by = (n, k = 'change') => Math.abs(Math.round(mean(n, k))) + '%';
const sp = (n, k = 'change', u = '%') => { const v = all(n, k).map((x) => Math.round(x)); return `${f0(Math.min(...v))} to ${f0(Math.max(...v))}${u}`; };
const m0 = (n, k, d = 0) => mean(n, k).toFixed(d);
const tot = (n, k) => all(n, k).reduce((a, b) => a + b, 0); // sum over the five runs
const least = (n) => Math.abs(Math.max(...all(n, 'worst'))); // the smallest gain of a single person
const groupBoxes = (n) => Object.values(WB[n]).map((r) => Math.round(12 * r.boxes)).join(', '); // twelve people with twelve boxes each, group 1 to 5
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
    catAxisLabelFontSize: 14, valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: o.lo ?? 0, valAxisMaxVal: o.hi, showLegend: false,
    showTitle: true, title: o.title, titleFontSize: 15, titleColor: X.INK, altText: o.alt || o.title, objectName: o.title,
    ...(o.xt ? { showCatAxisTitle: true, catAxisTitle: o.xt, catAxisTitleFontSize: 13, catAxisTitleColor: X.G } : {}),
  });
const OWN = 'Own model of a person and a sleeve; no medical data.';
const WEB = 'Own runs in Webots, mean of five; model person.';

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

// A topic opener whose title has fewer than 27 letters and still needs two lines
const openerLong = (no, title, lines, time, notes) => {
  const q = D.slide('Topic opener', title, lines, notes);
  D.txt(q, no, { x: 0.75, y: 1.35, w: 4, h: 0.8, fontSize: 44, bold: true, color: X.P });
  D.txt(q, time, { x: 0.75, y: 6.45, w: 5, h: 0.35, fontSize: 14, color: X.LT });
};

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture E7', 'Machines on, in and beside the body', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (1 min)
Today a machine is fastened to a person, or it works inside a person, with a person leading it. Two questions go through the whole lecture. How can such a machine know what I want? And how do we find out that it really helps?

HOW E7 IS DIVIDED
Six topics, E7.1 to E7.6. Each starts with a question. Then the exercise, and the pages for reading.

TWO LAYERS
The slides up to "Sources" are for everybody. The violet slides after "Go deeper" (E7.G1 to E7.G10) are for readers who want equations, loops, statistics and the classes of medical devices. A violet button at the bottom of a slide jumps there, another one brings you back.

WHAT THIS LECTURE IS NOT
It is engineering. It gives no medical advice and no legal advice. Whoever thinks about a device for a real person asks the doctors, therapists and authorities who are responsible, and first of all the person.
Some students in the room may use a device, or care for somebody who does. Speak about people with a device, never about "cases".

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  // FIGURE E7_opening_three_arms.gif | E7/E7_animations.py two_arms
  s = D.slide(
    'Text left',
    'Twelve boxes, and a motor at the elbow',
    [
      'If your arm and shoulder are well, take a large bottle of water. Lift it with bent elbow to your shoulder, twelve times. You feel it.',
      'A person does the same with boxes of 2 kg. One arm wears a **sleeve with a motor**, the other arm works alone.',
      'The sleeve feels the muscle and pulls **as strongly as the muscle**.',
      'Then we change one number in the program: the help comes **0.6 seconds later**.',
      'Watch the two bars below each person. Which of the three arms would you like to have?',
    ],
    `TWELVE BOXES (3 min)
Bring a bottle of 1.5 litres. One student lifts it twelve times while you talk. Ask for a volunteer without pain in arm or shoulder, and stop when it is no longer comfortable.
Then start the animation. Arm A: bare. Arm B: the sleeve helps in time. Arm C: the same program, but the help comes 0.6 s late. The bars show how strongly muscles and motor pull at this moment.
Ask: "Which arm would you like to have, and why?" Collect the answers and write them on the board. Do not solve it: in E7.3 the class votes with numbers, and then sees the result.
The curves come from our own model of a person. It is a model, not a measurement on people: a plan, a habit, corrections 0.1 s late, tired muscles. Slide "The person in the exercise is a model" says what is missing.
We compare with the bare arm of the same person, in the same work. This choice is a topic of its own (E7.5).`,
  );
  await H.fig(s, G + 'E7_opening_three_arms.gif', 'Animation: a person lifts a box three times: with the bare arm, with the sleeve that helps in time, and with help that comes 0.6 seconds later. Bars show how strongly muscles and motor pull', {
    key: 'Can help make the work **harder**? Wait for E7.3.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (2 min)
Read the six questions aloud.
MINUTES: opening 11, then 22 + 31 + 33 + 29 + 34 + 25 for the topics, exercise and end 31, together 216 minutes. The minutes in the notes are for speaking. Plan about 240 with questions.
Suggested split: two sessions of two hours, the first up to the end of E7.3.
THE EXERCISE: if you can, let the students do experiments 1 to 3 before E7.3. Then their guesses are real guesses, because the lecture explains the results.
SHORT VERSION (2 hours): slides 2 and 3; from E7.1 the sleeve, the skin and who leads; from E7.2 the timeline, the noisy signal and the same movement with two wishes; from E7.3 the late help and "as much as needed"; from E7.4 one hole, and calmer and later; from E7.5 compared with what, twelve people, and the large trial; from E7.6 the cupboard and the seven questions.
WHERE IT CONNECTS: E2 asks how people and robots share space and control. A6 explains why late corrections are dangerous. E3 is about risk and law.`,
  );
  H.roadmap(
    s,
    [
      ['E7.1', 'What does it do, and how is it fastened to you?', 'Four places for a machine; weight, skin, and a hidden axis', '22 min', X.INK],
      ['E7.2', 'How does it know what you want?', 'Buttons, movements, muscle signals, and two kinds of mistakes', '31 min', X.S],
      ['E7.3', 'How much help, and when?', 'What half the help saves, and what happens when it comes late', '33 min', X.A],
      ['E7.4', 'What changes when the hand is far from the tip?', 'Surgery through a small hole, with a robot between hand and tip', '29 min', X.T],
      ['E7.5', 'How do we know that it really helps?', 'The right comparison, different people, large trials', '34 min', X.INK],
      ['E7.6', 'Why does it stay in the cupboard?', 'Weight, habit, rules, money, and the people who use it', '25 min', AMBER],
    ],
    12.13,
    0.8,
    0.89,
    1.35,
  );

  D.courseMap(
    'E7',
    `COURSE MAP (1 min)
E7 belongs to the part about people, risk and responsibility. It needs E2 (people and robots, sharing control), A3 (noise and filters) and A6 (delay and stability).
It uses B1_2 (how walking works) and D0 (data of different people).`,
  );

  s = D.slide(
    'Title only',
    'What you know already, and what this lecture is not',
    null,
    `WHAT YOU BRING (4 min)
E2.4: person and computer share the steering of a wheelchair. E2.5: a robot arm that helps somebody to eat, and the four steps before a robot touches a person.
A3.3: a filter makes a signal calm and late. A6.3: late corrections can feed a swing.
B1_2: walking is a repeated fall that is caught. D0: a program that was learned from some people can fail for others.
If a word is missing, go back for a minute. Nothing here needs more than school mathematics.
THE LAST LINE IS SERIOUS. We show how engineers think about such machines. The numbers of the exercise belong to a simulated person. Do not take any force, torque or time from this lecture as a limit for a real person.`,
  );
  H.rows(
    s,
    [
      ['E2', 'Person and computer **share the control**. A robot asks before it touches.', X.S],
      ['A3', 'A filter makes a noisy signal **calm, and late**.', X.S],
      ['A6', 'A correction that comes **late** can make a swing larger.', X.A],
      ['B1', 'Walking repeats itself in **phases**, step after step.', X.A],
      ['D0', 'What a program learned from ten people may fail for **the eleventh**.', X.T],
    ],
    0.6, 1.4, 12.13, 0.72, 0.12, 1.3, { f1: 22, f2: 18 },
  );
  wide(s, 'This is **engineering, not medical advice**. No number of our model is a limit for a real person.', 5.75, 0.85, 20);

  // ═════════════════════════════ E7.1
  D.section('E7.1 What does it do, and how is it fastened to you?', 'E7.1');
  H.opener(
    'E7.1',
    'What does it do, and how is it fastened to you?',
    [
      'Four places for a machine: on you, instead of a part of you, inside you, beside you',
      'A sleeve for the elbow: motor, two cuffs, battery',
      'What it costs you before it helps',
      'Who leads, you or the machine?',
    ],
    'about 22 minutes',
    `E7.1 (1 min)
A machine that is fastened to a body has two connections: one for forces (cuffs, belts, a socket) and one for information (sensors). This topic is about the first one, E7.2 about the second.
Our example for the whole lecture is a sleeve for the elbow. It is small enough to calculate everything, and everybody can feel the task with a bottle of water.`,
  );

  // FIGURE E7_topic1_four_places.png | E7/E7_pictures.py four_places
  s = D.slide(
    'Text left',
    'Four places for a machine',
    [
      '**On the body.** An exoskeleton is worn like clothes. It works together with your own muscles.',
      '**Instead of a part.** A prosthesis replaces a hand or a leg. There are no muscles below it that could help.',
      '**Inside the body.** An instrument goes through a small hole. The surgeon sits or stands outside.',
      '**Beside the body.** A robot arm on a wheelchair, or a training robot. That was lecture E2.',
    ],
    `FOUR PLACES (3 min)
Go around the four drawings. Ask for examples from the family or from the news.
EXOSKELETON: "exo" is outside, a skeleton outside the body. Many have no motor at all, only springs.
PROSTHESIS: a replacement for a part that is missing. An orthosis supports a part that is there.
INSIDE: the instrument is moved by a robot arm, and the arm is moved by a surgeon. The number of medical robots sold is in A1.
BESIDE: E2.4 (wheelchair) and E2.5 (help with eating).
The same questions return in all four places: what does it know about my wish, how much does it do, what happens when it is wrong?`,
  );
  await H.fig(s, A + 'E7_topic1_four_places.png', 'Four drawings: a leg with an exoskeleton, an arm with an artificial hand, an instrument through a small hole held by a robot arm, and a wheelchair with a robot arm', {
    key: 'The closer the machine is to the body, the less time there is to **step away** from it.',
  });

  // FIGURE E7_topic1_sleeve.png | E7/E7_pictures.py sleeve
  s = D.slide(
    'Text left',
    'Our example: a sleeve for the elbow',
    [
      'A **motor** sits beside the elbow. Two bars carry its torque to two **cuffs**, one on the upper arm, one on the forearm.',
      '**Sensors** measure the angle of the elbow and the signal of the muscle.',
      'A small **computer** decides how strongly the motor pulls. A **battery** feeds both.',
      'Everything together weighs 0.6 kg on the forearm. We invented this sleeve for the lecture. You cannot buy it.',
    ],
    `OUR SLEEVE (3 min)
Point at each part and say what it does: sensing teal, thinking violet, acting orange, energy amber. These are the colours of the whole course.
The sleeve is an invention for this lecture. Its numbers are chosen so that the calculation is easy, not copied from a product.
0.6 kg is the part that hangs on the forearm. The model puts this mass 15 cm from the elbow.
The motor can give 10 Nm at most.
What is missing in the drawing, and matters in real life: cables, a switch that stops everything, a way to take it off with one hand. Ask the students to find these three.`,
  );
  await H.fig(s, A + 'E7_topic1_sleeve.png', 'The sleeve with labels: motor at the elbow, two cuffs, sensor for the angle, sensor for the muscle signal, computer and battery', {
    key: 'The motor cannot push against the air. It pushes against **your skin**, twice.',
  });

  // FIGURE E7_topic1_lever.png | E7/E7_pictures.py lever
  s = D.slide(
    'Text left',
    'What does your elbow have to do?',
    [
      'Hold the forearm level. Two weights pull it down.',
      'The forearm with the hand: 1.5 kg, so **14.7 N**, 16 cm from the elbow.',
      'The box: 2 kg, so **19.6 N**, 33 cm from the elbow.',
      'Force times distance is a **torque**. The box is only a third heavier than the arm, but it needs almost three times the torque, because it is far out.',
    ],
    `THE TORQUE AT THE ELBOW (3 min)
One newton is the weight of about 100 g. 1 kg weighs 9.8 N.
14.7 N x 0.16 m = 2.35 Nm. 19.6 N x 0.33 m = 6.47 Nm. Together 8.8 Nm.
Let them feel it: hold the bottle at the hand, then push it back to the wrist, then to the middle of the forearm.
Muscles have an even harder job: the biceps pulls only a few centimetres from the axis of the elbow, so its force must be several times the weight of the box.
These masses and distances are the ones of our model person. Real people differ.`,
  );
  await H.fig(s, A + 'E7_topic1_lever.png', 'A level forearm with two arrows down: 14.7 newton at 16 centimetres and 19.6 newton at 33 centimetres from the elbow');
  H.formula(s, E + 'elbow', 'arm + box', 5.7, 5.85, 7.03, 0.85, { fs: 22, split: 5.4, size: 16 });

  s = D.slide(
    'Text left',
    'Before it helps, it is a load',
    [
      'Switch the motor off and lift the boxes again. Now the arm carries its own weight, the box **and the sleeve**.',
      `We measure the **effort**: the average size of the muscle torque in a lift, pushing down included. It is **${by('off')} larger** than that of the bare arm.`,
      'So every machine that you wear must first make up for its own weight.',
      'So “less effort than with the motor off” is a weak promise. Ask for the comparison with **nothing at all**.',
    ],
    `IT IS A LOAD FIRST (3 min)
EFFORT is our word. For each lift, from its start to the end of the pause after it, we take the average SIZE of the torque of the muscles at the elbow. Size means without the sign: pushing the arm down counts as well. Then we take the average of the twelve lifts, and each lift counts the same. It is a simple measure. It is not the work (torque times angle, in joules) and not the energy that the body uses.
Webots: ${m0('off', 'bare', 2)} Nm with the bare arm, ${m0('off', 'effort', 2)} Nm with the sleeve switched off.
At the level forearm the sleeve needs 0.6 x 9.8 x 0.15 = 0.88 Nm, 10 per cent of the 8.8 Nm of arm and box. Over the whole work it is more than 10 per cent: the sleeve stays on the arm when the box is already on the shelf, it has friction, and tired muscles do the rest.
Remember this bar. In E7.5 we meet a study in which the comparison with "switched off" gives 17 per cent and the comparison with "without the device" gives 6 per cent.`,
  );
  bars(s, ['Bare arm', 'Sleeve on, motor off'], [+m0('off', 'bare', 2), +m0('off', 'effort', 2)], 5.7, 1.3, 7.03, 4.3, { title: 'Effort: average size of the muscle torque (Nm)', colors: ['5F6E7B', 'F2A93B'], fmt: '0.00', hi: 5, alt: 'Two bars: the muscles of the arm with the switched-off sleeve work harder than those of the bare arm' });
  key(s, 'A device that saves 10% and costs 10% **helps nobody**.', 5.75, 0.75);
  src(s, WEB, 5.7, 6.55, 7.03);

  // FIGURE E7_topic1_skin.png | E7/E7_pictures.py skin_force
  s = D.slide(
    'Text left',
    'The motor pulls on your skin',
    [
      'The motor takes half of the 9.7 Nm that arm, box and sleeve need: **4.9 Nm**. The cuff turns this torque into a force on the forearm.',
      'With the cuff 20 cm from the elbow the force is **24 N**. At 10 cm it is **49 N**, twice as much.',
      'A long lever needs less force. But it also makes the sleeve longer, and you want to turn your hand.',
      '24 N is the weight of a full 2.5-litre bottle.',
    ],
    `FORCE ON THE SKIN (3 min)
Torque divided by distance is force: half of 9.71 Nm is 4.86 Nm; 4.86 / 0.20 = 24 N, 4.86 / 0.10 = 49 N. This is the force that the motor makes. The weight of the sleeve and the tight belt come on top.
The skin does not feel newtons, it feels force for each square centimetre, plus rubbing, heat and sweat, plus time. So a cuff is wide, soft, and it must not slide.
We give no limit here on purpose. Which pressure a person tolerates depends on the place, the time and the person, for example on whether this person feels pain in the arm. This belongs into tests with people, led by those who are responsible for them.
Where does the other force go? The cuff at the upper arm gets the opposite pushes. Nothing comes for free.`,
  );
  await H.fig(s, A + 'E7_topic1_skin.png', 'The same torque with a cuff 20 centimetres from the elbow, 24 newton, and 10 centimetres from the elbow, 49 newton');
  H.formula(s, E + 'skin', 'force = torque ÷ distance', 5.7, 5.85, 7.03, 0.85, { fs: 22, split: 3.5, size: 16 });

  // FIGURE E7_topic1_cuff.gif | E7/E7_animations.py cuff
  s = D.slide(
    'Text left',
    'Where is the axis of your elbow?',
    [
      'Put a finger on your elbow and bend the arm. Where does it turn? You cannot see it, because the axis is inside.',
      'A motor axis is easy to see. In the animation it sits 2 cm in front of the axis of the elbow, and 1 cm above.',
      'While the arm bends, the cuff slides along the forearm by **2 cm**.',
      'If the cuff holds tight, it cannot slide. Then it pulls at the skin and at the joint.',
    ],
    `THE HIDDEN AXIS (3 min)
Calculated for this lecture (E7_numbers.py slide): axis of the motor 20 mm in front and 10 mm above the axis of the elbow, bending from 35 to 115 degrees: the cuff slides by 20.3 mm, and the angle of the motor differs from the angle of the elbow by 6.2 degrees.
The knee is harder: its axis moves while the knee bends. The shoulder is harder still.
What engineers do: adjustable lengths, soft parts, extra joints without a motor that let the cuff follow. Item E7.G8 calculates the sliding.
A soft suit without bars has no axis that could be wrong. It pays with forces along the limb.
Fit is therefore no detail for the end. A device that fits one person can hurt the next one.`,
  );
  await H.fig(s, G + 'E7_topic1_cuff.gif', 'Animation: the forearm bends, and because the axis of the motor lies beside the axis of the elbow the cuff slides along the forearm', {
    key: 'A machine for the body must fit **this** body, not the average one.',
    src: 'Own calculation (E7_numbers.py).',
  });
  D.deeper(s, 'E7.G8', 'Where is the axis?');

  // FIGURE E7_topic1_who_leads.png | E7/E7_pictures.py who_leads
  s = D.slide(
    'Text left',
    'Who leads: you or the machine?',
    [
      '**The person leads.** The machine follows, and it may add force. It should never push in a way that you do not want. Our sleeve works like this.',
      '**Both lead.** Each one gives a part. Or you are free inside a tunnel and feel a soft wall at its border.',
      '**The machine leads.** A training robot moves the legs in a fixed pattern. Your muscles could rest.',
      'Each of the three can be right. It depends on the person and on the goal.',
    ],
    `WHO LEADS? (3 min)
Same question as in E2.4, where person and computer share the steering of a wheelchair. There it was information, here it is force.
Person leads: harder than it sounds. Motor and gear have friction and mass, so a machine that only follows needs force sensors or very light drives (A4). The surgical robots of E7.4 belong here, too.
Both lead: the open question is always who may overrule whom, and how the person notices it. A tunnel with soft walls is the "virtual wall" of E2, item E2.G11.
Machine leads: useful at the very beginning, when a person cannot start the movement. Danger: the person stops trying (E7.3).
Ask: "Which of the three would you want on your first day after an operation? And after three months?"`,
  );
  await H.fig(s, A + 'E7_topic1_who_leads.png', 'Three rows with a bar that shows who decides where the movement goes: the person leads, both lead, the machine leads, each with examples', {
    key: 'Write down who leads **before** you choose a motor.',
  });

  // ═════════════════════════════ E7.2
  D.section('E7.2 How does it know what you want?', 'E7.2');
  H.opener(
    'E7.2',
    'How does it know what you want?',
    [
      'Four ways to tell a machine what you want',
      'The signal of the muscle is early, and full of noise',
      'The same movement can have two meanings',
      'A machine can be wrong in two ways',
    ],
    'about 31 minutes',
    `E7.2 (1 min)
Nobody wants to press a button for every step. So the machine has to guess the wish from something it can measure.
In this topic we follow a wish on its way: from the muscle to the skin, to the electrode, through the filter, to a decision.`,
  );

  // FIGURE E7_topic2_four_ways.png | E7/E7_pictures.py four_ways
  s = D.slide(
    'Text left',
    'Four ways to tell a machine what you want',
    [
      'A **button** is clear. But the hand that should press it may carry a box.',
      'The **movement** is easy to measure. It comes last, when you have already done the hardest part, the start.',
      'The **force** between you and the machine works as long as you can push a little.',
      'When a muscle works, there is a small electrical voltage on the skin above it. Two electrodes pick up this **muscle signal**.',
    ],
    `FOUR WAYS (3 min)
Which one is the best? There is no best one. A device for walking often combines buttons (which mode), movement (which phase) and force.
BUTTON OR VOICE: also a way to say stop. An emergency stop is an additional measure and replaces no other protection (E3.1, E3.G3).
MUSCLE SIGNAL: the word in books is electromyography, EMG. "Myo" is muscle. It measures, it does not send anything into the body.
There is a fifth way, signals from nerves or from the brain. This needs surgery or a cap with electrodes, and belongs to research today. We leave it out.
Let the students feel a muscle: put a finger on the biceps and lift the bottle. The muscle becomes hard before the arm moves.`,
  );
  await H.fig(s, A + 'E7_topic2_four_ways.png', 'Four ways with a small drawing each: button or voice, movement, force at the cuff, and the signal of a muscle', {
    key: 'The earlier a signal comes, the harder it is to read.',
  });

  // FIGURE E7_topic2_timeline.png | E7/E7_pictures.py timeline
  s = D.slide(
    'Text left',
    'The muscle signal comes first',
    [
      'You want to lift. First the electrical signal of the muscle changes.',
      'About **50 milliseconds** later the muscle pulls. It takes this time to get ready.',
      'In our model, a motor that listens to the muscle pulls with 2 Nm after **60 milliseconds**.',
      'Another one waits until the elbow turns. Its 2 Nm are there after **170 milliseconds**.',
    ],
    `WHO KNOWS IT FIRST? (3 min)
A millisecond is a thousandth of a second.
50 ms between signal and force: Cavanagh and Komi measured 49.5 to 55.5 ms for the muscles that bend the elbow, 14 people, 1979. Other muscles and other methods give other values.
The other times come from our model person and our sleeve (E7_numbers.py onset): first lift, mean of five runs, counted from the start of the plan. The same question for both motors: when do they pull with 2 Nm? The rule "movement" waits until the elbow turns with 10 degrees per second; this is after about 130 ms. The motor needs some time, too: its first torque comes 10 ms later.
So the muscle signal gives a lead of about 110 ms. In the exercise this is worth something: ${pc('as delivered')} with the muscle signal, ${pc('movement')} with the movement. We need this time, because we will spend it again: the signal is noisy and must be smoothed.`,
  );
  await H.fig(s, A + 'E7_topic2_timeline.png', 'Five bars on a time axis: muscle signal at 0, the muscle pulls at 50, motor that listens to the muscle at 60, the elbow turns at 130, motor that waits for the movement at 170 milliseconds', {
    key: 'Here the muscle signal is about **110 milliseconds** earlier.',
    src: 'First 50 ms: ' + cites('cavanagh1979') + ', 14 people. The rest: own model.',
  });

  // FIGURE E7_topic2_signal.gif | E7/E7_animations.py signal
  s = D.slide(
    'Text left',
    'A signal full of noise',
    [
      'This is how a muscle signal looks (an invented one, with the same character). It is a fast trembling, up and down, and its average is zero.',
      'Only its **size** tells how strongly the muscle works.',
      'The program makes all values positive and then takes a **smooth average**.',
      'What comes out is a calm curve that rises when the muscle pulls. It rises a little late.',
    ],
    `NOISE AND A SMOOTH AVERAGE (3 min)
Start the animation. Top: the raw signal. Middle: all values positive. Bottom: the smooth average, the only thing that the motor sees.
Real muscle signals on the skin are in the range of millivolts or less. The signal here is invented with a random generator, so that we know the truth and can count mistakes.
Other sources of trouble in reality: a cable that moves, sweat, the electrode that slides, the muscle next to it.
A3.3 has the filter in detail; here it returns with a person attached to it.
Question: "Why not take a longer average, until the curve is perfectly smooth?" That is the next slide.`,
  );
  await H.fig(s, G + 'E7_topic2_signal.gif', 'Animation: a trembling muscle signal, the same signal with positive values only, and the smooth average that rises a little later', {
    key: 'Trembling in, calm curve out, and **a little time lost**.',
    src: 'Invented signal, own calculation.',
  });
  D.deeper(s, 'E7.G6', 'From the skin to a command');

  s = D.slide(
    'Text left',
    'Smoothing costs time',
    [
      'A short memory: the curve comes quickly, and it trembles. The motor trembles, too, and you feel it in the cuff.',
      'A long memory: the curve is calm, and it comes late.',
      'With the memory of our sleeve, 30 milliseconds and that twice, this curve reaches half its height after **50 milliseconds** and still trembles by 9%.',
      'There is no setting with both, calm and quick. Every filter must choose.',
    ],
    `SMOOTHING COSTS TIME (3 min)
Calculated with 200,000 values of an invented signal for each point (E7_numbers.py smoothing). Two equal smooth averages in a row. The lower axis of the chart is the time until the curve has half its height after a step.
Memory 10 ms: half height after 16 ms, trembling 16%. 30 ms: 50 ms and 9%. 100 ms: 167 ms and 5%. 200 ms: 335 ms and 3.5%.
Three times calmer, 5 and not 16 per cent, costs ten times the time.
These numbers belong to this picture: one value each millisecond, and strong noise. The program of the exercise has the same memory, but it works every 4 ms and its signal trembles less from value to value. There ${f0(N.exercise_filter.noise, 0)} per cent of trembling are left.
You know this from A3.3. New is who pays: here a person feels the trembling and also the delay.
A way out is a second source: movement and muscle signal together. Item E7.G6 shows windows and patterns.`,
  );
  {
    const q = N.smoothing;
    lines(s, q.map((r) => Math.round(r.half)), [['trembling that is left (%)', q.map((r) => +r.noise.toFixed(1)), 't']], 5.7, 1.3, 7.03, 4.3, {
      title: 'Trembling that is left (% of the value)', lo: 0, hi: 25, unit: 5, x0: 0, x1: 350, xu: 50, xf: '0', fmt: '0', xt: 'Time until half of the height (ms)', alt: 'A falling curve: the longer the time until half of the height, the less trembling is left, from 23 per cent at 8 milliseconds to 3.5 per cent at 335 milliseconds',
    });
  }
  key(s, 'Calm **or** quick. Choose, and say what you chose.', 5.75, 0.75);
  src(s, 'Own calculation with an invented signal.', 5.7, 6.55, 7.03);

  // FIGURE E7_topic2_twelve_signals.png | E7/E7_pictures.py twelve_signals
  s = D.slide(
    'Text left',
    'Twelve people, twelve signals',
    [
      'Twelve model people lift the same box. The program expects a signal of 1.',
      'It gets between **0.17** and **1.78**. Skin, fat, sweat and the place of the electrode change the signal, not the strength of the person.',
      'Person 10 gets help that is far too strong. Person 12 gets almost none.',
      'So the sleeve must be **fitted**: lift a known weight once, and tell the program what it sees.',
    ],
    `TWELVE PEOPLE (3 min)
The values are invented: drawn at random on a logarithmic scale, middle 0.7, limited to 0.10 to 1.8. The size of the spread is our assumption. That the signal differs strongly between people, and for one person between places of the electrode, is known since the first books about it (De Luca 1997).
Signal strength does not tell who is strong. Compare a person only with himself or herself: the signal now, divided by the signal at a known weight.
In the exercise this is the switch FITTED. It is an ideal fitting: nobody lifts a known weight, the program reads the factor from the model. A real factor is measured, so it has an error, and it changes from day to day. In E7.5 you see what fitting does for the group.
D0 has the same lesson for learned programs: ten people are not everybody.`,
  );
  await H.fig(s, A + 'E7_topic2_twelve_signals.png', 'Twelve bars from 0.17 to 1.78, the strength of the muscle signal of twelve people who lift the same box; a dashed line at 1 is what the program expects', {
    key: 'Without fitting, the same sleeve is **another machine** for each person.',
    src: 'Invented people; reasons for the differences: ' + cites('deluca1997') + '.',
  });

  // FIGURE E7_topic2_same_movement.png | E7/E7_pictures.py same_movement
  s = D.slide(
    'Text left',
    'The same movement, two wishes',
    [
      'The elbow bends. Is it a box, a greeting, or an itching nose?',
      'The sensors see nearly the same: the muscle works, the elbow bends.',
      'With the box, help is welcome. With the nose, a motor that adds force could hurt you.',
      'A machine can get more information: a sensor for the weight in the hand, a camera, the last few seconds. Or it can **ask**, with a button.',
    ],
    `THE SAME MOVEMENT (3 min)
Do it with the class: everybody bends the elbow, and each thinks of something else.
A sensor measures the body, not the wish. The wish is a guess.
What helps: context (where am I, what did I do before), a limit on force and speed near the face, a gentle start, and an easy way for the person to say no.
E2.4 has the same problem with a wheelchair: does the person want to go through the door or stop beside it?
Discussion: "What is worse, no help with the box or help with the nose?" This leads to the last slide of this topic.`,
  );
  await H.fig(s, A + 'E7_topic2_same_movement.png', 'Three people with the sleeve: one lifts a box, one greets with a raised hand, one touches the nose', {
    key: 'Sensors see **movements**. The wish is always a guess.',
  });

  // FIGURE E7_topic2_step.gif | E7/E7_animations.py step
  s = D.slide(
    'Text left',
    'Walking is easier to read',
    [
      'Walking repeats itself. Each leg goes through the same **phases**: heel down, foot flat, push, swing.',
      'A switch under the heel and an angle at the ankle are enough to know the phase.',
      'So the machine does not have to guess a new wish at each step. It has to know **where in the step** you are.',
      'It becomes difficult when something changes: stairs, a stop, a turn, a stumble.',
    ],
    `WALKING IN PHASES (3 min)
B1_2 has the step in detail. One full round of one leg, from heel to heel, is called a stride. In normal walking the foot is on the ground for about 60 per cent of it.
The phase is counted in per cent of the stride. Remember 43 per cent: we come back to it in E7.3.
An artificial leg works with the same idea: lock the knee when the foot is on the ground, let it go when the foot leaves.
For stairs and ramps the leg needs a change of mode. Many devices use a button or a special movement for this; research uses learned patterns with sensors in the leg and muscle signals (Hargrove and others, 2013, one person with a leg prosthesis).`,
  );
  await H.fig(s, G + 'E7_topic2_step.gif', 'Animation: two legs walk; a circle shows the phase of one leg: heel down, foot flat, push, swing', {
    key: 'The machine only needs to know the **moment in the step**.',
    src: 'Own drawing. Modes for stairs: ' + cites('hargrove2013') + '.',
  });
  D.deeper(s, 'E7.G7', 'Pushing at the ankle');

  // FIGURE E7_topic2_two_signals.png | E7/E7_pictures.py two_signals
  s = D.slide(
    'Text left',
    'A hand with two signals',
    [
      'A person without a hand still has the muscles of the forearm that moved it.',
      'Two electrodes listen: one to the muscle that bent the hand, one to the muscle that stretched it.',
      'Bend: the artificial hand closes. Stretch: it opens. Both at the same time: another grip.',
      'It works, but it needs a **clear thought for each movement**, one after the other. Your own hand does not ask you for this.',
    ],
    `TWO SIGNALS (3 min)
This is the classic way to control an electric hand, in use for decades. B2_2 has the hand itself.
Try it: hold your forearm with the other hand. Make a fist, then stretch the fingers. You feel two different groups of muscles.
What the user gets back: sight, sound of the motor, a little pressure in the socket. The hand itself does not feel. So the eyes have to watch every grip. This is one of the reasons why such hands stay at home (E7.6).
We say "a person without a hand". The reason, an accident, an illness, or born like this, is nobody's business in a lecture.`,
  );
  await H.fig(s, A + 'E7_topic2_two_signals.png', 'A forearm with two electrodes and an artificial hand; signal 1 closes the hand, signal 2 opens it, both together change the grip', {
    key: 'Two signals, many grips: the person must **switch**, and every switch takes time.',
  });

  // FIGURE E7_topic2_patterns.png | E7/E7_pictures.py patterns
  s = D.slide(
    'Text left',
    'Many electrodes: learned patterns',
    [
      'A ring of eight electrodes sees a **pattern**. Each grip makes another one, and a program learns them from examples.',
      'In a study with five people after a special operation, they finished **96%** of the movements of elbow and wrist within five seconds, and **87%** of those of the hand.',
      'The next day the ring sits a little turned, the arm sweats, and the patterns have changed.',
      'So the program must learn again: short, often, and in everyday life.',
    ],
    `LEARNED PATTERNS (3 min)
The drawing is invented. Left to right: three grips. Top: the day of learning. Bottom: the ring is turned a little.
Study: Kuiken and others, 2009. Five people whose nerves had been led to other muscles by an operation, compared with five people without an amputation: 96.3 and 86.9 per cent of the movements finished within 5 seconds, against 100 and 96.7 per cent. A person could correct during these seconds, so this is not the part of signals that the program reads rightly.
This number was measured in the laboratory, sitting, with a virtual arm.
87 of 100 sounds good. The other side: one time in eight the hand does not do in five seconds what the person wants.
The way of testing matters: a test on the same day looks better than a test on the next day. This is the leak of D0. Item E7.G6 calculates it with invented signals.`,
  );
  await H.fig(s, A + 'E7_topic2_patterns.png', 'Three star-shaped patterns of eight electrodes for the grips close, open and pinch; on the next day the same grips give changed patterns', {
    key: 'Ask on **which day** the program was tested.',
    src: 'Drawing: invented. Study: ' + cites('kuiken2009') + '.',
  });
  D.deeper(s, 'E7.G6', 'From the skin to a command');

  // FIGURE E7_topic2_two_mistakes.png | E7/E7_pictures.py two_mistakes
  s = D.slide(
    'Text left',
    'A machine can be wrong in two ways',
    [
      'It can help although you do **not** want to lift. Or it can **miss** your wish, or notice it late.',
      'The program needs a **threshold**: above this signal the help starts.',
      'A low threshold is quick, 56 ms, but in 32% of the cases the motor starts **before** the person wants to lift. A high one almost never does this, and needs 216 ms.',
      'You can only move along the curve. A better curve needs a better signal, or a second sensor.',
    ],
    `TWO KINDS OF MISTAKES (3 min)
Calculated with 2,000 invented lifts, one second of rest before each (E7_numbers.py guess). The signal is smoothed twice with 30 ms. In three of ten rests the person moves a little without wanting to lift. Thresholds from 1 to 4 on the scale of the signal; a lift goes up to 6. The two numbers are: part of the rests with a start that nobody wanted, and time until the start in the middle case (median).
Examples on the curve: 92 ms and 26%, 144 ms and 11%, 168 ms and 5%.
Which mistake is worse? For an elbow and a box: a missed wish costs effort. For a knee on the stairs, both can end in a fall. For the nose, a wrong start hurts.
The threshold is therefore not a question for the engineer alone. It is a decision about whose risk we take.
E3 has the same two mistakes for a safety stop: stopping too often, stopping too late.`,
  );
  await H.fig(s, A + 'E7_topic2_two_mistakes.png', 'A falling curve: starts before the wish in per cent over the time until the help starts, from 32 per cent at 56 milliseconds to almost zero at 216 milliseconds', {
    key: 'Quick **or** sure. Ask which mistake the person can live with.',
    src: 'Own calculation with an invented signal.',
  });

  // ═════════════════════════════ E7.3
  D.section('E7.3 How much help, and when?', 'E7.3');
  openerLong(
    'E7.3',
    'How much help, and when?',
    [
      'A share between 0 and 1',
      'Half the help: is it half the effort?',
      'The same help, a little later',
      'When practice is the goal, less can be more',
    ],
    'about 33 minutes',
    `E7.3 (1 min)
Now the sleeve knows that you want to lift. How much should it do?
We work with our model person and the sleeve. The charts come from the exercise in Webots; a dotted curve on the pictures is always the plan of the person.
If the students have done experiments 1 to 3, let them report before you show the slides.`,
  );

  // FIGURE E7_topic3_share.png | E7/E7_pictures.py share
  s = D.slide(
    'Text left',
    'One number: the share',
    [
      'The sleeve measures how strongly the muscle pulls. Then it adds its own part.',
      '**Share 0.5**: motor and muscle do half each. The motor pulls as strongly as the muscle.',
      '**Share 0.75**: the motor does three quarters, so it pulls 3 times as strongly as the muscle.',
      '**Share 0.9**: 9 times. Near 1 the number explodes, and so does every small tremble of the muscle.',
    ],
    `THE SHARE (3 min)
Share 0.5: 0.5 / 0.5 = 1. Share 0.75: 0.75 / 0.25 = 3. Share 0.9: 0.9 / 0.1 = 9.
The person stays the leader: no muscle signal, no help. The motor is a loudspeaker for the muscle.
And like a microphone in front of a loudspeaker it can whistle: the arm moves, the person corrects, the motor makes the correction 9 times stronger. Kazerooni wrote this in 1989 about the first machines of this kind: the more they amplify, the smaller the range in which they stay stable. E7.G4 calculates it.
The formula is the ideal case: a slow movement and a signal without mistakes. The real motor sees a noisy signal, smoothed and a little late, and it stops at 10 Nm.\nFormula: say it in words first, "how many times the muscle".`,
  );
  await H.fig(s, A + 'E7_topic3_share.png', 'Four columns, muscle below and motor above: share 0, share 0.5 with 1 times the muscle, share 0.75 with 3 times, share 0.9 with 9 times');
  H.formula(s, E + 'share', '', 5.7, 5.5, 7.03, 0.95, { fs: 22 });
  src(s, 'More amplification, less stability: ' + cites('kazerooni1989') + '.', 5.7, 6.55, 7.03);

  // FIGURE E7_topic3_per_lift.png | E7/E7_pictures.py per_lift
  s = D.slide(
    'Text left',
    'Half the help. Is it half the effort?',
    [
      'The motor takes half. So the effort of the muscles should fall by half, 50% less.',
      `Our exercise says **${by('as delivered')} less**. Where is the rest?`,
      `The sleeve must be lifted, too. Without help the arm needs ${100 + Math.round(mean('off'))}%, not 100%.`,
      `Half of ${100 + Math.round(mean('off'))} is ${Math.round((100 + mean('off')) / 2)}. That is **${100 - Math.round((100 + mean('off')) / 2)}% less** than the bare arm, and nearly what we see.`,
    ],
    `HALF THE HELP (3 min)
Let them say the 50 per cent themselves, then show the picture.
Webots, mean of five runs: ${pc('as delivered')} compared with the bare arm. On the way up and at the top the muscles do ${m0('as delivered', 'own')} per cent of the work (torque times angle), so the share is about right. But there is more to lift, and the muscles also correct.
The curves of the picture come from the same model without Webots: the effort in each of the twelve lifts.
The dotted line is half of the average of the bare arm. The arm with the sleeve does not get below it. Its first two lifts look like the cheapest ones. But in the first one the arm flies up and the box drops, see the next slide: a small effort alone says little.
The effort is a simple measure. It is not the energy that the body uses, which is measured from the breath (E7.5).`,
  );
  await H.fig(s, A + 'E7_topic3_per_lift.png', 'Effort in twelve lifts: the bare arm between 3.5 and 3.9 newton metres, the arm with the sleeve between 1.8 and 2.4, and a dotted line at half of the bare arm', {
    key: `The motor takes half of the load. **${Math.round(100 + mean('as delivered', 'change'))}%** of the effort is left.`,
    src: OWN,
  });

  // FIGURE E7_topic3_first_lift.gif | E7/E7_animations.py first_lift
  s = D.slide(
    'Text left',
    'In the first lift the arm flies up',
    [
      'You know this from a milk carton that you thought was full.',
      'The person prepares the force for a 2 kg box, and the motor adds the same again. The arm flies **46° past the plan**.',
      'The hand opens too high, and the box drops. After some lifts the person expects the help and pulls less. The largest error falls to 7°.',
      'When the motor goes off, the person is surprised again, in the other direction.',
    ],
    `THE FIRST LIFT (3 min)
In the first lift the arm is 22.7 degrees off the plan on average, 46 at the worst moment; in the twelfth 7 degrees at the worst moment (model without Webots).
The brain sends the force before the arm moves, because feedback from the arm comes about 0.1 s late in our model. This is a prediction, learned from earlier lifts. A6 calls it carrying the known part from the start.
Same effect in studies: people who walked with a driven ankle needed practice. In one study of 2021 the people walked for about 110 minutes with the device until they had the full benefit (Poggensee and Collins). With the same general setting the saving was 10 per cent before the training and 31 per cent after it, compared with the device switched off.
So a test after five minutes shows mostly how a person gets used to the device.`,
  );
  await H.fig(s, G + 'E7_topic3_first_lift.gif', 'Animation: in the first lift with the sleeve the arm goes far above the planned path, in the twelfth it follows the plan', {
    key: 'A person **learns** a machine. Test after practice.',
    src: OWN + ' Practice at the ankle: ' + cites('poggensee2021') + '.',
  });

  // FIGURE E7_topic3_share_curve.png | E7/E7_pictures.py curves
  s = D.slide(
    'Text left',
    'More help is better, up to a point',
    [
      `From share 0 to 0.65 each step makes the effort smaller, down to **${pc('help 0.65')}**.`,
      `Then it turns. With 0.75 the muscles save less, ${pc('help 0.75')}, and only ${m0('help 0.75', 'boxes')} of 12 boxes land on the shelf.`,
      'The motor now adds 3 times the pull of the muscle, also when the person only corrects a little. The arm swings, and the hand opens **too low or too high**.',
      'If we had measured only the effort, 0.9 would look as good as 0.5.',
    ],
    `MORE HELP (3 min)
Webots, mean of five runs each, range in brackets. Boxes with share 0.5: ${m0('as delivered', 'boxes', 1)} (${sp('as delivered', 'boxes', '')}), 0.65: ${m0('help 0.65', 'boxes', 1)} (${sp('help 0.65', 'boxes', '')}), 0.75: ${m0('help 0.75', 'boxes', 1)} (${sp('help 0.75', 'boxes', '')}), 0.9: ${m0('help 0.9', 'boxes', 1)} (${sp('help 0.9', 'boxes', '')}) of 12.
A box counts when the arm is less than 12 degrees away from the shelf at the moment when the hand opens. Too high: the box drops. Too low: it comes down again in the hand. With share 0.5 the first box is too high in all five runs, in one run also a second one.
Which way do the boxes get lost? Share 0.75: ${tot('help 0.75', 'low')} too low and ${tot('help 0.75', 'high')} too high, of 60. Share 0.9: ${tot('help 0.9', 'low')} too low and ${tot('help 0.9', 'high')} too high. Both come from the same swing.
The best share for the muscles is not the best share for the work. So always measure two things: what the person spends, and what gets done.
The next slide shows the swinging arm.`,
  );
  await H.fig(s, A + 'E7_topic3_share_curve.png', 'Effort of the muscles compared with the bare arm over the share of the motor, from plus 16 per cent at 0 to the lowest value near 0.65; below, the number of boxes on the shelf falls beyond 0.65', {
    key: 'Two numbers belong together: **effort** and **result**.',
    src: WEB,
  });

  // FIGURE E7_topic3_too_much.png | E7/E7_pictures.py too_much
  s = D.slide(
    'Text left',
    'Too much help: the arm swings',
    [
      'Green dots: the plan. With share 0.5 the arm follows it.',
      'With 0.75 it goes past the shelf. The person feels it a tenth of a second later and **pulls less**. The motor takes away 3 times as much.',
      'So the arm falls below the plan. The person pulls again, and it starts again.',
      'You know this from A6: a **late** correction that is made **stronger** feeds the swing.',
    ],
    `TOO MUCH HELP (3 min)
Lifts 8 and 9 of the average person, model without Webots.
The motor of our sleeve can only pull upwards, 0 to 10 Nm. It never pushes down. The arm comes down because of its weight, when muscle and motor pull less.
In A6 the late part was the sensor and the strong part was the controller. Here the late part is the PERSON (0.1 s, our assumption for the feedback of muscles and nerves), and the strong part is the MOTOR. Neither of them is wrong alone.
What helps: less share; a motor that adds nothing to quick corrections; damping near the target.
E7.G4 draws the map of share and delay.`,
  );
  await H.fig(s, A + 'E7_topic3_too_much.png', 'Angle of the elbow in two lifts: with share 0.5 it follows the plan, with share 0.75 it swings above and below the height of the shelf', {
    key: 'Person and motor are **one loop**. Test them together.',
    src: OWN,
  });
  D.deeper(s, 'E7.G4', 'Motor and person, one loop');

  s = D.slide(
    'Title only',
    'The same help, a little later: what do you expect?',
    null,
    `PREDICT FIRST (2 min)
Share 0.5 again, the good setting. Now the help comes 0.6 s later, for example because of a slow program or a radio link.
Let them vote with their hands, and write the numbers on the board. Ask one person of each group for the reason.
Do not show the next slide before the vote.
Most people say B. The argument is good: half the help is lost, half remains. What it forgets is the time after the lift.`,
  );
  [
    ['A', 'A little less good', 'The motor still does its part. The muscles save 30% and not 41%.', X.S],
    ['B', 'No help, no harm', 'What comes too late is lost. The muscles work as if the arm were bare.', X.T],
    ['C', 'Worse than no sleeve', 'The help arrives when nobody needs it, and the arm must fight it.', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.11;
    D.card(s, x, 1.9, 3.91, 2.9);
    D.txt(s, r[0], { x: x + 0.25, y: 2.05, w: 1, h: 0.7, fontSize: 36, bold: true, color: r[3] });
    D.txt(s, r[1], { x: x + 0.25, y: 2.8, w: 3.4, h: 0.5, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: x + 0.25, y: 3.35, w: 3.4, h: 1.25, fontSize: 17, valign: 'top' });
  });
  D.txt(s, 'The program and the share are the same as before. But the help comes **0.6 seconds later**.', { x: 0.6, y: 1.25, w: 12.1, h: 0.5, fontSize: 19 });
  wide(s, 'Vote now: A, B or C? Say **why**, before you see the next slide.', 5.3, 0.9, 22);

  // FIGURE E7_topic3_late_story.png | E7/E7_pictures.py late_story
  s = D.slide(
    'Text left',
    'Late help is a load',
    [
      'One lift takes about a second. Then the hand opens, and the arm goes back down, empty.',
      'The late motor does not know that. It still lifts, now an empty arm.',
      'The muscles must **push the arm down** against the motor. This is the part of the curve below zero.',
      `Together: **${pc('late 0.6')}** effort compared with the bare arm, and no box in its place. Answer C.`,
    ],
    `LATE HELP (3 min)
Top: help in time. The orange area (motor) and the teal curve (muscles) rise together.
Bottom: 0.6 s late. At first the muscles do everything alone, including the weight of the sleeve. When the box is gone, the motor pulls up and the muscles pull down.
Webots, five runs: ${pc('late 0.6')} (${sp('late 0.6')}). The model without Webots gives +28 per cent.
The motor does not do the same as before. On the way up and at the top the muscles now do ${m0('late 0.6', 'own')} per cent of the work and not ${m0('as delivered', 'own')}. But the battery gives nearly the same energy, ${m0('late 0.6', 'joule', 1)} and not ${m0('as delivered', 'joule', 1)} J for each lift.\nMuscles that pull against a motor are not only lost effort. Two sides that pull against each other also press the joint together.
Our model has one muscle that can pull both ways. A real elbow has muscles on both sides.`,
  );
  await H.fig(s, A + 'E7_topic3_late_story.png', 'Torque of motor and muscles during one lift: with help in time both rise together; with help 0.6 seconds late the motor pulls when the box is already gone and the muscles push against it', {
    key: 'Same program, same share. Only the **moment** has changed.',
    src: OWN,
  });

  // FIGURE E7_topic3_late_curve.png | E7/E7_pictures.py curves
  s = D.slide(
    'Text left',
    'How late is too late?',
    [
      `Look at the effort. Up to 0.2 seconds it hardly changes: ${pc('late 0.2')} instead of ${pc('as delivered')}. At 0.5 and 0.6 the help is a load.`,
      `Now look at the boxes. At 0.2 seconds only **${m0('late 0.2', 'boxes')} of 12** land on the shelf, at 0.3 none. The arm stops too high.`,
      'So the average effort can look fine while the work is no longer done.',
    ],
    `HOW LATE IS TOO LATE? (3 min)
Webots, mean of five runs. Boxes: ${m0('late 0.1', 'boxes')} of 12 at 0.1 s, ${m0('late 0.2', 'boxes', 1)} at 0.2 s (${sp('late 0.2', 'boxes', '')}), none from 0.3 s on: the late help arrives when the arm is already up and lifts it on. Every lost box was too high.
The hand opens in the last lift at ${m0('as delivered', 'open')} degrees with help in time, ${m0('late 0.1', 'open')} at 0.1 s, ${m0('late 0.2', 'open')} at 0.2 s, ${m0('late 0.3', 'open')} at 0.3 s and ${m0('late 0.4', 'open')} at 0.4 s. The shelf is at 115, the end of the elbow at 145.
These times belong to a slow movement of one second. A quick movement forgives less. For walking, one step takes about half a second, so everything must be faster.
What counts is the delay compared with the length of the movement. This is the same thought as in A6.3: a quarter of a swing is the worst moment.
The chart is the answer to experiment 3 of the exercise.`,
  );
  await H.fig(s, A + 'E7_topic3_late_curve.png', `Effort of the muscles compared with the bare arm over the delay of the help: about minus 40 per cent up to 0.2 seconds, ${pc('late 0.4')} at 0.4 and ${pc('late 0.6')} at 0.6 seconds; below, the boxes on the shelf fall from 11 to 0 at 0.3 seconds`, {
    key: 'Measure the delay **in parts of the movement**, not in seconds.',
    src: WEB,
  });

  // FIGURE E7_G7_ankle.png | E7/E7_deeper_pictures.py ankle
  s = D.slide(
    'Text left',
    'At the ankle, the moment decides, too',
    [
      'While you roll over your foot, the calf muscle and its tendon are stretched like a rubber band. At the end of the step they push you forward.',
      'Researchers built a shoe that pushes with compressed air and tried **five moments** with eight people.',
      'The best moment began at **43%** of the stride, shortly before the other heel touches the ground.',
      'Then walking cost 17% less than with the push switched off, and **6% less than without the device**.',
    ],
    `THE SAME AT THE ANKLE (3 min)
Malcolm, Derave, Galle and De Clercq, 2013. Eight people, walking on a treadmill, push from compressed air from outside. Start of the push at 13, 23, 34, 43 and 54 per cent of the stride. The other heel lands at 50 per cent.
Energy measured from the breath: 17 +/- 1 per cent less than switched off, 6 +/- 2 per cent less than without the device. The two comparisons differ by a factor of three. We come back to this in E7.5.
Later studies found larger savings with a search for the best push for each person (item E7.G7).
The curve is our own sketch of the shape, no measured data.`,
  );
  await H.fig(s, A + 'E7_G7_ankle.png', 'Sketch of the power at the ankle over one stride: first the tendon is stretched, then calf and tendon push the leg forward; a line at 43 per cent marks the best start in the study', {
    key: 'The push must come **together** with the muscle, not after it.',
    src: cites('malcolm2013') + ', 8 people. Curve: own sketch.',
  });
  D.deeper(s, 'E7.G7', 'Pushing at the ankle');

  // FIGURE E7_topic3_training.png | E7/E7_pictures.py training
  s = D.slide(
    'Text left',
    'When practice is the goal',
    [
      'A person with a weak arm wants to lift again **without** a machine. Now the sleeve is a trainer.',
      `With a strong share, 0.7, ${m0('training same', 'boxes')} of 12 boxes reach the shelf. The muscles do **${by('training same', 'own')}** of the lifting work.`,
      'People save effort where they can. If the motor does it, the muscle rests.',
      'For the warehouse this is success. For practice we must ask another question: how much does the **person** do?',
    ],
    `WHEN PRACTICE IS THE GOAL (3 min)
Our weak person has 8 Nm at the elbow (the average one 45 Nm) and lifts none of the twelve boxes alone.
Webots, share 0.7 all the time: own part of the lifting work ${m0('training same', 'own')} per cent (${sp('training same', 'own', '')} in the five runs), ${m0('training same', 'boxes', 1)} boxes (${sp('training same', 'boxes', '')}).
The model has no recovery inside. So it can show who does the work. It cannot show which kind of help makes an arm stronger.
That people do less when a robot does more is measured. Israel and others, 2006: 12 people with an incomplete injury of the spinal cord used less energy walking in a robot than with the help of therapists, when they were told to follow the movement of the robot. The difference became smaller when they were told to work as much as they could. Emken and others, 2007, describe how the nervous system slowly reduces effort as long as the error stays small.
We say "a person with a weak arm". Reasons can be a stroke, a long time in bed, or age.
Lifting boxes is not a therapy. It is our example.`,
  );
  await H.fig(s, A + 'E7_topic3_training.png', 'Own part of the lifting work and boxes on the shelf, for constant strong help and for help as needed', {
    key: 'Same machine, other goal: now watch **how much the person does**.',
    src: WEB + ' People do less with a robot: ' + cites('israel2006', 'emken2007') + '.',
  });

  // FIGURE E7_topic3_needed.gif | E7/E7_animations.py needed
  s = D.slide(
    'Text left',
    'As much as needed, not as much as possible',
    [
      'After each lift the program asks: how many degrees were missing to the shelf?',
      'Next time it gives a little less, 0.85 of the share. If **more than 10°** were missing, it adds a part again.',
      `The help fades. In our exercise the muscles do **${by('training needed', 'own')}** of the lifting work and not ${by('training same', 'own')}, with about as many boxes on the shelf.`,
      'In books this is called **assist as needed**.',
    ],
    `AS MUCH AS NEEDED (3 min)
The rule: next share = 0.85 x share + 0.02 x max(0, missing degrees - 10), and never more than 0.85. "max(0, ...)" says: if the bracket is negative, take zero. "min(0.85, ...)" is the upper limit. A share of 0 stays 0: then the motor is off.\nTry it with share 0.5: nothing missing gives 0.425; 11 degrees missing give 0.445, still less than before; exactly 13.75 degrees leave it at 0.5; only when more is missing does the help grow. A box counts up to 12 degrees, so this rule lets a box miss now and then. That is its price.\nThe 0.85 is the important part: the program FORGETS a little help each time. Without it the program would find a level where everything works, and stay there, and the person would rest (E7.G5).
Webots, five runs: own part ${m0('training needed', 'own')} per cent (${sp('training needed', 'own', '')}), ${m0('training needed', 'boxes', 1)} boxes (${sp('training needed', 'boxes', '')}); with constant help ${m0('training same', 'own')} per cent, ${m0('training same', 'boxes', 1)} boxes. The own part is larger in each of the five runs. For the boxes neither rule wins: sometimes the one has more, sometimes the other.
E2.5 shows the same idea over 40 days with another small model.
CARE: that this rule leads to better recovery of real people is NOT shown by our model. It has no recovery inside. A review of 2009 found that the evidence for such rules was thin, and the large trial in E7.5 will not make it easier.`,
  );
  await H.fig(s, G + 'E7_topic3_needed.gif', 'Animation: twelve lifts; with constant help the program always sets the same large share for the motor, with help as needed the share becomes smaller from lift to lift', {
    src: OWN + ' ' + cites('emken2007', 'wolbrecht2008') + '.',
  });
  H.formula(s, E + 'needed', '', 5.7, 5.72, 7.03, 0.75, { fs: 19 });
  D.deeper(s, 'E7.G5', 'As much as needed');

  // ═════════════════════════════ E7.4
  D.section('E7.4 What changes when the hand is far from the tip?', 'E7.4');
  H.opener(
    'E7.4',
    'What changes when the hand is far from the tip?',
    [
      'A surgeon leads, a robot follows',
      'Everything goes through one small hole',
      'Movements become smaller, calmer, and later',
      'What the hand no longer feels',
    ],
    'about 29 minutes',
    `E7.4 (1 min)
With the sleeve, motor and person hold the same arm. Now we pull them apart: the hand of the surgeon is at one place, the tip of the instrument at another, and a computer stands between them.
All drawings are simple and calm. There are no pictures of operations in this lecture.
We speak about the machine and the control. Whether an operation is right for a person is a medical question.`,
  );

  // FIGURE E7_topic4_console.png | E7/E7_pictures.py console
  s = D.slide(
    'Text left',
    'The surgeon leads, the robot follows',
    [
      'The surgeon sits at a console, sees a picture from inside and moves two handles. A robot arm moves the instrument in the same way.',
      'The robot does not decide. The authority of the USA writes that such a system “is **not actually a robot**”, because it cannot operate without direct human control.',
      'For us it is a robot: it senses, calculates and moves. But the **wish** comes from a person, at every moment.',
    ],
    `THE SURGEON LEADS (3 min)
The name in books is teleoperation: "tele" means far. B2.5 has it for robots in general. Here the distance is often three metres.
Quotation: FDA, page about computer-assisted surgical systems, dated 2 November 2026, seen in December 2026. It also says that no such device has an authorisation in the USA specifically for the prevention or treatment of cancer. Some were cleared for certain operations that are often done in people with cancer, for example taking out the prostate; these clearances were based on 30 days of follow-up.
Compare with E7.2: here the machine does not guess the wish. It copies a movement. The problem of the wish is gone, and new problems come: geometry, trembling, touch, delay.
Handles have motors, too. They can hold the weight of the hand or give a force back.`,
  );
  await H.fig(s, A + 'E7_topic4_console.png', 'On the left a surgeon at a console with a screen and a handle, on the right a robot arm that holds an instrument through a small hole; between them a computer passes movements one way and a picture the other way', {
    key: 'A computer between hand and tip can change **every movement**.',
    src: 'Quotation: ' + cites('fda2026ras') + '.',
  });

  // FIGURE E7_topic4_pivot.gif | E7/E7_animations.py pivot
  s = D.slide(
    'Text left',
    'One small hole: hand left, tip right',
    [
      'The instrument is a long stick through a small hole. The hole must stay where it is, so that the skin is not pulled.',
      'A stick through a fixed hole can do four things: tilt to two sides, slide in and out, turn.',
      'When the hand goes to the left, the tip goes to the **right**. It works like an oar.',
      'Without a robot the surgeon must learn this. With a robot the **program** turns it around.',
    ],
    `ONE SMALL HOLE (3 min)
Try it: hold a long pencil in the middle between two fingers of the left hand, and move its upper end with the right hand.
Operating through small holes instead of one long cut is called keyhole surgery. It was there before the robots.
The fixed point is called the "remote centre of motion": the robot turns around a point where it has no joint. Two ways to build it are in item E7.G1.
Careful with the names: in B3 there is a "remote centre of compliance". That is a soft tool for assembly, something else.
Four motions: two tilts, one slide, one turn.`,
  );
  await H.fig(s, G + 'E7_topic4_pivot.gif', 'Animation: an instrument through a hole; the hand above moves to the left and the tip below moves to the right', {
    key: 'The robot may turn the stick, but it must **never push the hole** sideways.',
    src: 'Remote centre: ' + cites('taylor1995', 'aksungur2015') + '.',
  });
  D.deeper(s, 'E7.G1', 'A fixed point in the skin');

  // FIGURE E7_topic4_mirror.png | E7/E7_pictures.py mirror
  s = D.slide(
    'Text left',
    'The lever changes with the depth',
    [
      'The instrument is 50 cm long. With 20 cm inside, 30 cm are outside.',
      'The hand moves 10 mm, the tip moves **6.7 mm**.',
      'With only 10 cm inside the same hand gives **2.5 mm**.',
      'So without a robot the same movement of the hand means something else at every depth. A program knows the depth and can keep the scale constant.',
    ],
    `THE LEVER (2 min)
Inside divided by outside: 200 / 300 = 0.67; 100 / 400 = 0.25.
The picture shows the angle larger than it is, so that one can see it.
Close to the hole the opposite happens: for a small sideways movement of the tip the instrument must turn far and fast. 50 mm per second at the tip need 14 degrees per second at a depth of 200 mm, and 143 degrees per second at 20 mm. Item E7.G1 has the numbers.`,
  );
  await H.fig(s, A + 'E7_topic4_mirror.png', 'Two depths: with 20 centimetres inside the tip moves 6.7 millimetres to the right when the hand moves 10 millimetres to the left, with 10 centimetres inside it moves 2.5 millimetres');
  H.formula(s, E + 'tip', '', 5.7, 5.85, 7.03, 0.85, { fs: 19 });

  // FIGURE E7_topic4_wrist.png | E7/E7_pictures.py wrist
  s = D.slide(
    'Text left',
    'A wrist behind the hole',
    [
      'With four motions the tip reaches many places, but it arrives from **one direction** only.',
      'Try to tie a shoe with two stiff sticks.',
      'Some robot instruments have a small **wrist** near the tip, driven by thin cables through the stick. It adds two motions.',
      'Four and two are six: now place **and** direction are free, as with your own hand.',
    ],
    `A WRIST BEHIND THE HOLE (2 min)
A2 has the rule: a body in space has six freedoms, three for the place, three for the direction. The hole takes two away, the wrist gives two back.
Such instruments with a wrist are described by Guthart and Salisbury (2000).
Opening and closing the gripper is one more motion, but it does not change place or direction.
The same wrists exist without a robot, moved by hand. They are harder to use, because the hand has to do all motions at once.`,
  );
  await H.fig(s, A + 'E7_topic4_wrist.png', 'Left: a stiff instrument reaches a place from one direction only. Right: an instrument with a small wrist near the tip reaches the same place from many directions', {
    key: 'The hole takes **two** freedoms away. The wrist gives them back.',
    src: cites('guthart2000') + '.',
  });

  // FIGURE E7_topic4_tremor.gif | E7/E7_animations.py tremor
  s = D.slide(
    'Text left',
    'Smaller, and calmer',
    [
      '**Smaller:** the hand moves 5 mm, the tip 1 mm. The hand works at its normal size, on something tiny.',
      '**Calmer:** every hand trembles a little, 6 to 16 times per second. Scaling makes this trembling five times smaller, too.',
      'A **filter** can take away more: the wish is slow, the tremor is fast.',
      'You know what comes next. A filter costs time.',
    ],
    `SMALLER AND CALMER (3 min)
Try it: stretch out your hand with a sheet of paper on it. The edge of the paper shows the tremor. Everybody has it.
6 to 16 Hz: band of the tremor in Riviere, Rader and Thakor, 1998, with hand movements recorded during simulated surgery. Their method took out 67 per cent of the trembling in this band and made the error against the wanted movement 30 per cent smaller.
In the animation the tremor is exaggerated, 0.55 mm, so that you can see it. In our calculations we use 9 Hz and 0.12 mm.
Scaling makes tremor and wish smaller by the same factor. It does not separate them. It helps because the task becomes large for the hand.`,
  );
  await H.fig(s, G + 'E7_topic4_tremor.gif', 'Animation: the trembling path of a hand, the same path five times smaller at the tip, and the path after a filter, smooth and later', {
    key: 'Scaling makes the tremor **smaller**. A filter takes it **out**.',
    src: 'Own drawing, tremor exaggerated. Frequencies: ' + cites('riviere1998') + '.',
  });

  // FIGURE E7_topic4_filter_price.png | E7/E7_pictures.py filter_price
  s = D.slide(
    'Text left',
    'Calmer, and later',
    [
      'We let a hand draw a slow curve, with scale 5:1 and filters of different strength.',
      'A filter of 8 or 4 Hz makes the shape **twice as exact**. A filter of 2 Hz makes it **worse** than no filter: it also takes away a part of the wish.',
      'And each filter comes later: 39, 78, 157 milliseconds.',
      'If the target moves, for example with the breath, the delay itself becomes an error.',
    ],
    `CALMER AND LATER (3 min)
Own calculation: the hand draws a curve of 40 x 20 mm in 6 s, tremor of 9 Hz with 0.12 mm, scale 5:1, two equal low-pass filters in a row.
Shape error (average distance from the wanted curve, root mean square), after the delay has been taken out: 24 micrometres without a filter, 11 with 8 Hz, 12 with 4 Hz, 43 with 2 Hz.
Delay: 39, 78, 157 ms.
If we do NOT take the delay out, the error grows: 0.16 mm with 8 Hz, 0.33 mm with 4 Hz, 0.65 mm with 2 Hz. The tip runs behind the hand.
Both numbers are right. They answer two questions: is the drawn line good? Is the tip where I want it NOW?
The surgeon sees the tip on the screen and slows down. So a part of the delay is paid with time.`,
  );
  await H.fig(s, A + 'E7_topic4_filter_price.png', 'Error of the shape and delay for no filter, 8, 4 and 2 hertz: 24, 11, 12 and 43 micrometres; 0, 39, 78 and 157 milliseconds', {
    key: 'Say which error you mean: the **line**, or the tip **now**.',
    src: 'Own calculation (E7_numbers.py tremor).',
  });
  D.deeper(s, 'E7.G2', 'Smaller, calmer, later');

  // FIGURE E7_topic4_feel.png | E7/E7_pictures.py feel
  s = D.slide(
    'Text left',
    'What the hand does not feel',
    [
      'With a scalpel in your hand you feel what is soft and what is hard. A long stick through a hole takes much of it away.',
      'With a robot in between nothing comes back by itself. Many systems show only a **picture**, and surgeons learn to see force: how tissue bends, how a thread stretches.',
      'A force sensor near the tip and motors in the handle can bring the feeling back.',
      'Then hand and tissue are connected **in both directions**, and delay becomes dangerous.',
    ],
    `WHAT THE HAND DOES NOT FEEL (3 min)
Does force feedback help? Bergholz and others, 2023, put 56 studies together: with force feedback people pressed less on average and at the peak, and worked more exactly. For force and time the gain was clear for people without experience. For experts there are few data and no clear gain. The tasks are small ones (gripping, pushing a needle in, feeling for a hard spot), not whole operations.
So: good evidence in the laboratory. For patients the evidence is much smaller.
Why is it not in every system? A sensor at the tip must be tiny, clean and safe after many hours in a machine that sterilises it; and a force that comes back late can make the handle shake. This is A6 with a person inside the loop.
Item E7.G3 calculates how hard a thing may be at a given delay.`,
  );
  await H.fig(s, A + 'E7_topic4_feel.png', 'Three drawings: a long instrument without a robot gives a little feeling, a robot without a force signal gives none, a robot with a force signal pushes the handle back', {
    key: 'A picture shows the place. It does not show **how hard** you press.',
    src: '56 studies: ' + cites('bergholz2023') + '.',
  });
  D.deeper(s, 'E7.G3', 'Feeling through the robot');

  // FIGURE E7_topic4_far.png | E7/E7_pictures.py far
  s = D.slide(
    'Text left',
    'If hand and tip are far apart, why not very far?',
    [
      'In 2001 surgeons in New York operated on a person in Strasbourg. The delay was **155 milliseconds** on average.',
      'In a simulator 16 students noticed little up to 200 ms. At 800 it became very difficult.',
      'In 2026 a trial with **72 people**, over 1,000 to 2,800 km, counted operations that **went as planned**. Far away was not worse than nearby by more than the 10 points of a hundred that were fixed before.',
      'And at the bed a team must stand ready: a cable can break.',
    ],
    `A LONG WAY (3 min)
2001: Marescaux and others, published 2002 in Annals of Surgery. Mean time lag of the transmission 155 ms, 14,000 km there and back.
Simulator: Xu and others, 2014. 16 medical students, delays from 0 to 1,000 ms. Up to 200 ms: mild effect. 300 ms: also suitable. 400 to 500 ms: tiring. 800 to 1,000 ms: quite difficult.
2026: a randomised trial, BMJ, 72 people, five hospitals in China, two kinds of operations (prostate, part of a kidney). The network needed 20 to 48 ms there and back.
What was counted: an operation is a success if it follows the planned steps, without an obvious injury of large vessels or organs next to it, without a change to another method, and without a delay because the system failed. The question was "not worse than from nearby by more than 0.10", fixed in advance. Difference in the probability of success 0.02, Bayesian 95 per cent credible interval from -0.03 to 0.15. (A credible interval is calculated in another way than the confidence interval of E7.5: given the model of the authors, the value lies in it with a probability of 95 per cent.)
It answers this one question about success in this sense, not about every result for the patient. Seventy-two people are too few to find rare problems.
Do not compare the three delays directly: 2026 is the way through the network and back, cameras and computers come on top; the simulator added a delay to its own.
Light in a glass fibre needs about 5 ms for 1,000 km, there and back 10. Most of the delay comes from the computers and the pictures.`,
  );
  await H.fig(s, A + 'E7_topic4_far.png', 'A scale of delay from 0 to 1000 milliseconds with four zones from little effect to very difficult, and two marks: 20 to 48 milliseconds in the network in 2026 and 155 milliseconds in 2001', {
    key: 'Ask two things: does it work, and who helps when it **stops**?',
    src: cites('marescaux2002', 'xu2014', 'wang2026tele') + '.',
  });

  // FIGURE E7_topic4_levels.png | E7/E7_pictures.py levels
  s = D.slide(
    'Text left',
    'Who decides? Five levels',
    [
      'Researchers sorted the surgical robots that were cleared in the USA from 2015 to 2023, **49 of them**.',
      '**42 help** the hand, 4 do a task that the surgeon has chosen, 3 propose a plan that the surgeon approves.',
      '**None** decides alone.',
      'In the laboratory it looks different: in 2025 a robot did 17 steps of an operation on eight **pig organs outside the body**, all eight with success.',
    ],
    `WHO DECIDES? (3 min)
Lee and others, 2024. "Cleared" means that the authority FDA has allowed the sale.
There are several lists of levels. This one starts at 1 for a robot that helps. The older list of Yang and others (2017), which is used in E5, starts at 0 for the same robots. So a "level 1" here is a "level 0" there. Always say which list.
A cutting robot for bones is a good example of level 2: the surgeon plans on a picture, the robot mills, the surgeon holds a stop button.
Laboratory: Kim and others, 2025. Eight gallbladders of pigs, 17 steps, no blood flow, no breathing. Eight of eight sounds like 100 per cent. With eight trials the failure rate could still be up to 31 per cent (E7.5, D2.9).`,
  );
  await H.fig(s, A + 'E7_topic4_levels.png', 'Five levels with the number of cleared robots: level 1 helps 42, level 2 does a chosen task 4, level 3 proposes a plan 3, levels 4 and 5 none', {
    key: 'A label like “autonomous” says little. Ask **who decides what**.',
    src: 'Counted by ' + cites('lee2024') + '. Laboratory: ' + cites('kim2025srth') + '.',
  });

  // FIGURE E7_topic4_conversion.png | E7/E7_pictures.py conversion
  s = D.slide(
    'Text left',
    'Is it better for the patient?',
    [
      'For this we need a comparison. A trial with **471 people** and 40 surgeons compared keyhole operations of the rectum, with and without a robot.',
      'How often did the team have to change to a large cut? **8.1%** with the robot, **12.2%** without.',
      'The difference is 4.1 points of a hundred, and chance alone can make such a difference. All values from −1.4 to 9.6 fit the data, **also zero**: no difference.',
      'The answer is therefore: not shown.',
    ],
    `IS IT BETTER FOR THE PATIENT? (3 min)
ROLARR, Jayne and others, JAMA 2017. 471 people, 29 hospitals, 10 countries. P = 0.16. The difference is "without robot minus with robot", in percentage points: 12.2 - 8.1 = 4.1. A plus is good for the robot, a minus is bad for it, zero is no difference.\nPaid with public money; several authors also trained surgeons for the maker of the robot.
"Not shown" does not mean "there is no difference". The trial was too small to be sure about 4 per cent.
It is about ONE operation and the state of some years ago. For other operations the answer can be another one.
What the surgeon gains, sitting instead of standing, a calm picture, is real, too. But it is another question.
The next topic is about this way of asking. An interval is a range of values that fit the data (E7.5).`,
  );
  await H.fig(s, A + 'E7_topic4_conversion.png', 'Two bars, 8.1 and 12.2 per cent, and below the difference of 4.1 per cent with an interval from minus 1.4 to 9.6 that contains zero', {
    key: 'A new machine is not better **because** it is a machine.',
    src: cites('jayne2017') + '.',
  });

  // ═════════════════════════════ E7.5
  D.section('E7.5 How do we know that it really helps?', 'E7.5');
  H.opener(
    'E7.5',
    'How do we know that it really helps?',
    [
      'Compared with what?',
      'One person is not enough, and twelve can mislead',
      'The order, the practice, the measure',
      'What large trials found',
    ],
    'about 34 minutes',
    `E7.5 (1 min)
This is the topic that gave the lecture its name. A film of a person who walks again is moving, and it proves nothing about the next person.
We use our twelve model people first, because there we know the truth. Then real studies.`,
  );

  // FIGURE E7_topic5_against_what.png | E7/E7_pictures.py against_what
  s = D.slide(
    'Text left',
    'Compared with what?',
    [
      'Three measurements of the same arm: bare, with the sleeve switched off, with the help of the sleeve.',
      `A seller writes: “**${Math.round(100 * (1 - mean('as delivered', 'effort') / mean('off', 'effort')))}% less effort**.” This is true, compared with the sleeve switched off.`,
      `Compared with the bare arm it is **${by('as delivered')}**.`,
      'Nobody wears a sleeve that is switched off. The second number is the one that counts for you.',
    ],
    `COMPARED WITH WHAT? (3 min)
Webots, mean of five runs: bare ${m0('as delivered', 'bare', 2)} Nm, switched off ${m0('off', 'effort', 2)} Nm, with help ${m0('as delivered', 'effort', 2)} Nm.
The comparison with "switched off" is not wrong. It answers the question "does the motor do something?". Engineers need it. The person who buys needs the other one.
Look for these words in advertising and in papers: "up to", "compared with", "in the laboratory".
Third possible comparison: the best other solution. For boxes this may be a trolley.`,
  );
  await H.fig(s, A + 'E7_topic5_against_what.png', 'Three bars, bare arm, sleeve switched off, sleeve with help, and the two ways to calculate the saving', {
    key: 'A percentage without “**compared with …**” is not a result.',
    src: WEB,
  });

  // FIGURE E7_topic5_ankle_study.png | E7/E7_pictures.py ankle_study
  s = D.slide(
    'Text left',
    'The same question in a real study',
    [
      'The shoe with the push from E7.3, eight people on a treadmill.',
      'The device alone, switched off, made walking **harder**: from 3.25 to 3.72 watts for each kilogram of the body.',
      'With the best push it was 3.08.',
      'So the same shoe saves **17% or 6%**, and both numbers are in the same paper. Good papers show all three measurements.',
    ],
    `A REAL STUDY (3 min)
Malcolm and others, 2013. W/kg: power that the body uses, from oxygen and carbon dioxide in the breath, divided by the mass of the body.
3.72 to 3.08 is 17 per cent, 3.25 to 3.08 is 5 to 6 per cent (the paper calculates it person by person and gives 6 +/- 2).
The compressed air came through a hose from outside. The weight of a pump and a battery on the body is not in these numbers.
In 2022 Slade and others left the laboratory, with motors at both ankles and the battery at the waist: 10 people, walking outside. The speed they chose rose by 9 per cent, the energy for each metre fell by 17 per cent, compared with normal shoes. One of the authors holds a patent.
Ask: "Why is a comparison with normal shoes harder to win?"`,
  );
  await H.fig(s, A + 'E7_topic5_ankle_study.png', 'Energy for walking: 3.25 watts per kilogram without the device, 3.72 with the device switched off, 3.08 with the best push', {
    key: 'First ask what the device **costs**, then what it gives.',
    src: cites('malcolm2013') + ', 8 people. The 6% is the average of the savings of each person.',
  });

  // FIGURE E7_topic5_twelve.png | E7/E7_pictures.py twelve
  s = D.slide(
    'Text left',
    'One person is not enough',
    [
      'Now twelve different people wear the same sleeve with the same setting.',
      'Each dot is one person, with the sleeve on one arm and nothing on the other. A coin decides which arm.',
      `On average the effort is **${Math.abs(Math.round(WB.twelve['1'].mean))}% smaller**. The best dot is at ${f0(WB.twelve['1'].best)}%, the last one at ${f0(WB.twelve['1'].worst)}%.`,
      'A film would show person 10, and every picture in it would be true.',
    ],
    `ONE PERSON IS NOT ENOUGH (3 min)
Group 1 of the exercise. Their signals are the twelve bars of E7.2: whose signal is weak gets little help. They also differ in strength, reaction time and speed of learning.
Average ${WB.twelve['1'].mean} per cent, 95 per cent interval ${f0(WB.twelve['1'].low95)} to ${f0(WB.twelve['1'].high95)}.
Comparing the two arms of one person removes what is the same in both arms, for example the box and the day. It does not remove that people react differently to the same setting. Item E7.G9 calculates how much this helps.
In our model the two arms of a person are exactly equal, so the difference is the effect of the sleeve for this person. With real people they are not equal: most are stronger on one side. The coin then repairs the AVERAGE of the group. It cannot tell for one person how much comes from the sleeve and how much from the other arm. For this, test the same arm several times, with and without.`,
  );
  await H.fig(s, A + 'E7_topic5_twelve.png', 'Twelve dots, one for each person, spread between about minus 53 and minus 2 per cent change of the muscle effort', {
    key: 'The average belongs to **nobody**. Show the people, too.',
    src: 'Own runs in Webots, group 1 of the model people.',
  });

  // FIGURE E7_topic5_two_groups.png | E7/E7_pictures.py two_groups
  s = D.slide(
    'Text left',
    'Twelve others, another answer',
    [
      'We repeat the test with twelve new people. Same sleeve, same setting.',
      `The average is now **${f0(WB.twelve['3'].mean)}%** and not ${f0(WB.twelve['1'].mean)}%. One person gains almost nothing: **${Math.abs(WB.twelve['3'].worst)}%**.`,
            `Fit the sleeve to each person: average ${pc('twelve fitted')}, and even the smallest gain is ${least('twelve fitted')}%.`,
      `A larger share for all, 0.65 with the same motor, gives nearly the same average. But then the people lie **more than five times as far apart**.`,
    ],
    `TWELVE OTHERS (3 min)
Group 3 of the exercise. Average ${WB.twelve['3'].mean} per cent, interval ${f0(WB.twelve['3'].low95)} to ${f0(WB.twelve['3'].high95)}, changes of single people from ${f0(WB.twelve['3'].best)} to ${f0(WB.twelve['3'].worst)}.
All five groups in Webots: averages ${sp('twelve', 'mean')}. Among these 60 people nobody has more effort than with the bare arm, but the gain goes from ${Math.abs(Math.min(...all('twelve', 'best')))} per cent down to ${least('twelve')}. Fitted: averages ${sp('twelve fitted', 'mean')}, smallest gain ${least('twelve fitted')} per cent.
Fitting means: each person lifts a known weight, and the program divides the signal by what it saw. Our program knows the factor without any error. A measured factor has an error, so the result can be less even.
A larger share or fitting? The motor is the same in both cases, at most 10 Nm. E7_numbers.py stronger, 600 people without Webots. One setting for all with share 0.65: average ${f0(N.stronger['0.65'].mean, 0)} per cent, ${N.stronger['0.65'].boxes.toFixed(1)} boxes of 12. Fitted with share 0.5: ${f0(N.stronger['0.5 fitted'].mean, 0)} per cent, ${N.stronger['0.5 fitted'].boxes.toFixed(1)} boxes. The spread from person to person (standard deviation) is ${N.stronger['0.65'].sd.toFixed(1)} against ${N.stronger['0.5 fitted'].sd.toFixed(1)} points.
What would you have reported with only one of the two groups?
In real studies nobody can repeat the test 200 times. On the next slide we can, because our people are a model.`,
  );
  await H.fig(s, A + 'E7_topic5_two_groups.png', 'Two groups of twelve people with their dots, averages and intervals; in the second group one dot lies almost at zero', {
    key: 'First compare **two groups with the same device**.',
    src: 'Own runs in Webots, groups 1 and 3. Larger share: own calculation, 600 people.',
  });
  D.deeper(s, 'E7.G9', 'Evidence, calculated');

  // FIGURE E7_topic5_groups.gif | E7/E7_animations.py groups
  s = D.slide(
    'Text left',
    'What does an interval say?',
    [
      'We tested **200 groups** of twelve people. Each square is the average of one group.',
      'The averages lie between −43% and −20%. As the true value we take the average of 12,000 other people, **−31%**.',
      `From one group we can calculate a range, the **95% interval**. For ${N.reference.covers} of the 200 groups it contained the true value. For ${200 - N.reference.covers} it did not.`,
      'A narrow interval says: we know the **average** well. It does not say that everybody is near it.',
    ],
    `WHAT AN INTERVAL SAYS (3 min)
Model without Webots, because 2,400 people are too many for the simulation of the world. ${N.reference.covers} of 200 intervals are ${f0(N.reference.covers / 2, 1)} per cent. The 95 per cent are a promise about the method: if we repeat the test very often, about 95 of 100 intervals contain the true average. About one single interval nobody knows it. Look back at group 3: its interval, ${f0(WB.twelve['3'].low95)} to ${f0(WB.twelve['3'].high95)}, does not contain ${f0(N.reference.mean, 0)}. (This group was calculated in Webots, which gives slightly other numbers.)\nThe average of the 12,000 is ${f0(N.reference.mean, 1)} per cent, exact to about 0.3 points.
${N.groups.muscle.worse.toFixed(1)} per cent of the 2,400 people needed more effort with the sleeve than without. In ${Math.round(N.groups.muscle.nobody_worse)} of 100 groups of twelve there was no such person, and there is none in our five groups of the exercise. A test with twelve people can therefore miss them.
Rare harm is found only with many people and with looking for it after the sale (E7.6).
D2.9 has the same picture for success rates of robots. Three successes of three prove very little: with 8 of 8 the failure rate can still be 31 per cent, with 100 of 100 it is below 3 per cent.`,
  );
  await H.fig(s, G + 'E7_topic5_groups.gif', 'Animation: squares pile up, each the average of one group of twelve people; the pile reaches from minus 43 to minus 20 per cent', {
    key: 'The interval is about **the average**, not about you.',
    src: 'Own calculation with 2,400 and 12,000 model people.',
  });

  // FIGURE E7_topic5_order.png | E7/E7_pictures.py order
  s = D.slide(
    'Text left',
    'Who comes first?',
    [
      'Test the sleeve in the morning and the bare arm in the afternoon, and you compare morning and afternoon, too.',
      'People get tired. They also get better by practice. Both change the second half.',
      'So **half of the people begin with the sleeve**, the other half without. With a pause between.',
      '**Lots** decide who begins: for twelve people, six cards “sleeve first” and six “sleeve last”.',
    ],
    `WHO COMES FIRST? (3 min)
E2, item E2.G12, has the orders for more than two conditions. The word for this plan is "crossover": each person crosses over from one condition to the other.
What this plan does: everything that is the same for all people in the second half is cancelled. It does not tell how much of it was tiredness and how much was practice.\nA crossover does not work when the first half leaves something behind. Example: training. You cannot un-learn walking. Then one needs two separate groups, and more people (E7.G9).
Hidden problem: neither the person nor the researcher is blind. Everybody sees who wears a motor. Hope and politeness change what people report. So measure something that does not depend on politeness, or let a person judge who does not know the group.`,
  );
  await H.fig(s, A + 'E7_topic5_order.png', 'A plan: half of the people start with the sleeve, pause, and continue without; the other half the other way round. Below: fresh but not used to it, then tired but practised', {
    key: 'If everybody starts with the same thing, the **order** is in your result.',
  });

  s = D.slide(
    'Title only',
    'What do you measure?',
    null,
    `WHAT DO YOU MEASURE? (3 min)
Go from top to bottom. The first line is easy to measure and far from life. The last line is what the person wants, and hard to measure.
Muscle and energy: a review of exoskeletons for work reports 10 to 40 per cent less activity of the back muscles for devices with springs, and names discomfort, weight, fit and the detection of the wish as open problems (de Looze and others, 2016, 40 papers, 26 exoskeletons).
The third line: a test with points, for example "can lift a cup". The points are fixed before the study begins.
A trap: measure twenty things and report the one that looks good. Therefore good trials publish BEFORE they start which one counts.
Ask: "Which line would you choose for our sleeve in a warehouse? And for a person who wants to eat alone?"`,
  );
  D.table(
    s,
    [
      ['Question', 'Measured with', 'Example', 'What it does not say'],
      ['Does the motor act?', 'torque, angle, muscle signal', 'the biceps works 40% less', 'whether life becomes easier'],
      ['Does it save energy?', 'oxygen in the breath', 'watts for each kilogram', 'whether it hurts at the skin'],
      ['Can the person do more?', 'a test with points, seconds, metres', 'metres in 6 minutes', 'whether it works at home'],
      ['Is it used?', 'counter in the device, a diary', 'hours each week', 'why it is not used'],
      ['Does it do what the person wants?', 'asking, before and after', '“I eat with my friends”', 'whether it works for others'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.2, 3.3, 2.83, 2.8], fs: 16, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  wide(s, 'Choose the line **before** you see the data, and ask the people who will use it.', 5.85, 0.75, 19);

  // FIGURE E7_topic5_ratuls.png | E7/E7_pictures.py ratuls
  s = D.slide(
    'Text left',
    'One large trial: an arm after a stroke',
    [
      '**770 people** after a stroke, four centres in the United Kingdom. Chance decided between three groups.',
      'Usual care alone, or **in addition** 45 minutes of training three times a week for twelve weeks, with a robot or with a therapist.',
      'The goal, a certain gain in a test of the arm, was fixed before. Of the people who could be examined, **44%, 50% and 42%** reached it.',
      'So the trial did **not show** that the robot is better than usual care. For the therapist it stayed open, too.',
    ],
    `ONE LARGE TRIAL (3 min)
RATULS, Rodgers and others, The Lancet 2019. Paid with public money (National Institute for Health Research, UK).
A stroke: a part of the brain gets no blood, or there is bleeding in the brain. Afterwards for example an arm is weak.\n770 people began, 669 could be examined for this goal after three months: 103 of 232, 118 of 234, 85 of 203. Robot against usual care: odds ratio 1.17, interval (98.3 per cent) 0.70 to 1.96. One stands for no difference.
Serious health events happened to 15, 13 and 8 per cent of the people in the three groups; none was judged to come from the treatment.
The differences to usual care are not statistically significant.
The authors write that the results do not support this training, as it was given in the trial, for everyday care.
What the trial does not say: that every robot is useless for everybody. It is one robot, one dose, one kind of measure.`,
  );
  await H.fig(s, A + 'E7_topic5_ratuls.png', 'Three bars: 44 per cent reached the goal with the robot, 50 per cent with a therapist for the same time, 42 per cent with usual care', {
    key: 'Hope, a good idea and a fine machine are not **evidence**.',
    src: cites('rodgers2019') + '. Public funding.',
  });

  // FIGURE E7_topic5_small_effect.png | E7/E7_pictures.py small_effect
  s = D.slide(
    'Text left',
    'All trials together: walking again',
    [
      'A review collects **all** trials about one question. This one, of 2025: 101 studies, 4,224 people after a stroke.',
      'Walking training with a robot **in addition** to therapy: for nine people treated, **probably** one more walks without help (51 studies).',
      'The average speed rises by only 0.05 m/s (73 studies). In another study a gain of 0.16 went together with clearly less disability.',
      'Both sentences are true. A seller quotes the first one, a sceptic the second.',
    ],
    `ALL TRIALS TOGETHER (3 min)
Mehrholz and others, Cochrane review, 2025. Independent walking: odds ratio 1.65 (1.21 to 2.25), 51 studies, 2,148 people. Speed: +0.05 m/s (0.02 to 0.08), 73 studies, 3,043 people. At a later check the difference in walking was no longer clear.
The review was not paid by a company; two authors had taken part in trials that are included.
0.16 m/s: Tilson and others, 2010, people in the first two months after a stroke: who gained this much also moved one step on a scale of disability. It is a mark for one person, and the 0.05 is an average of many. For older adults 0.10 counts as a clear change (Perera and others, 2006).
How can both be true? One possible reason, named by the authors: in some trials the people could already walk alone at the start. They cannot become independent a second time, but they are part of the average speed.
For the arm there is a review, too (45 trials, 1,619 people, 2018): a small gain in function. The largest single trial, on the slide before, came later.`,
  );
  await H.fig(s, A + 'E7_topic5_small_effect.png', 'Nine figures, one of them green: one more person walks without help. Below two bars: average gain 0.05 metres per second, and 0.16, the gain that went together with less disability in another study', {
    key: 'A small **average** can hide a large gain for some. Ask for whom.',
    src: cites('mehrholz2025', 'tilson2010') + '.',
  });

  s = D.slide(
    'Title only',
    'Five studies, five comparisons',
    null,
    `FIVE STUDIES (3 min)
Read the third column aloud. It decides what the study can say.
Hidler: training of walking, 63 people soon after a stroke: the group with therapists walked faster at the end than the group with the robot, INSTEAD of therapy. The review of the slide before: robot IN ADDITION to therapy. So the two do not contradict each other.
Spungen: next slide.
Slade: comparison with normal shoes, the hardest one, but only ten people, healthy and young, and one author has a patent.
"Who paid" is no proof of a mistake. It tells you where to look twice.
Ask the students to fill in such a line for the next news about a miracle device.`,
  );
  D.table(
    s,
    [
      ['Study', 'People', 'Compared with', 'What came out'],
      ['Hidler and others, 2009', '63 after a stroke', 'therapists **instead of** the robot', 'the therapists were better'],
      ['Mehrholz and others, 2025', '4,224 in 101 studies', 'therapy **without** the robot', 'more people walk without help'],
      ['Rodgers and others, 2019', '770 after a stroke', 'usual care, and a therapist', 'no clear difference'],
      ['Spungen and others, 2024', '161 who use a wheelchair', 'wheelchair alone, at home', 'no clear difference'],
      ['Slade and others, 2022', '10 healthy', 'normal shoes, outside', '9% faster, 17% less energy'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 2.9, 3.2, 2.93], fs: 16.5, rowH: [0.5, 0.7, 0.7, 0.7, 0.7, 0.7] },
  );
  wide(s, 'Four words to look for: **how many, compared with what, how long, who paid**.', 5.55, 0.8, 20);
  src(s, cites('hidler2009', 'mehrholz2025', 'rodgers2019', 'spungen2024', 'slade2022') + '.', 0.6, 6.45);

  s = D.slide(
    'Text left',
    'At home, a machine meets real life',
    [
      '161 people who cannot walk after an injury of the spinal cord. For four months one half had a wheelchair, the other half a wheelchair **and an exoskeleton** for walking at home.',
      'Did body and mind feel better at the end? 15.4% and 16.9%, and 12.8% and 13.3%: **no clear difference**.',
      'They walked 1.5 miles a month with it. A helper always had to be there, and often there was none.',
      'Two broken bones in the foot were connected with the device.',
    ],
    `AT HOME (3 min)
Spungen and others, JAMA Network Open, 2024. Veterans in the USA, 161 people, 15 centres. The chart: share of the people with a clear improvement on two questionnaires, mental health and problems with bladder, bowel and pain.
1.53 miles are about 2.5 km in a month. In about 44 per cent of the cases without use the reason was that no companion was available.
Nine more fractures had nothing to do with it, most happened while people changed from the wheelchair to another seat.
This is not a judgement about walking. For some people standing face to face with others is worth a lot, and the study cannot see this in its two numbers.
The laboratory shows what is possible. The home shows what happens.`,
  );
  s.addChart(pres.charts.BAR, [
    { name: 'with exoskeleton and wheelchair', labels: ['Mental health', 'Bladder, bowel, pain'], values: [15.4, 12.8] },
    { name: 'with wheelchair', labels: ['Mental health', 'Bladder, bowel, pain'], values: [16.9, 13.3] },
  ], {
    x: 5.7, y: 1.3, w: 7.03, h: 4.3, barDir: 'col', chartColors: ['E4572E', '5F6E7B'], barGapWidthPct: 60, ...D.chartFonts, showValue: true, dataLabelFontSize: 15, dataLabelColor: X.INK,
    dataLabelFormatCode: '0.0"%"', dataLabelPosition: 'outEnd', catAxisLabelFontSize: 14, valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 20,
    showLegend: true, legendPos: 'b', legendFontSize: 14, showTitle: true, title: 'People with a clear improvement after four months', titleFontSize: 15, titleColor: X.INK,
    altText: 'Two pairs of bars that are nearly equal: 15.4 and 16.9 per cent, 12.8 and 13.3 per cent', objectName: 'People with a clear improvement after four months',
  });
  key(s, 'It works in the laboratory. Does it work on a **Tuesday evening**?', 5.75, 0.72);
  src(s, cites('spungen2024') + '.', 5.7, 6.55, 7.03);

  // ═════════════════════════════ E7.6
  D.section('E7.6 Why does it stay in the cupboard, and how does it reach people?', 'E7.6');
  H.opener(
    'E7.6',
    'Why does it stay in the cupboard?',
    [
      'How often devices are given up, and the reasons',
      'Weight far out, and an empty battery',
      'The purpose decides which rules apply',
      'Who gets a device, and who is asked',
    ],
    'about 25 minutes',
    `E7.6 (1 min)
A device can pass every test and still lie in a cupboard. This topic is about the way from the laboratory into a life.
Ask at home: is there a device in your family that nobody uses? A walking frame, a hearing aid, a bandage?`,
  );

  // FIGURE E7_topic6_cupboard.png | E7/E7_pictures.py cupboard
  s = D.slide(
    'Text left',
    'How often does it stay in the cupboard?',
    [
      'A survey of 1993 in the USA asked 227 people about their devices. **29%** were not used any more.',
      'Four things went together with this: the person had **not been asked** for an opinion, the device was easy to get, it worked badly, or the needs had changed.',
      'For arm prostheses, adults gave up about **one in four**.',
      'A small survey in Austria (published in 2022, 25 answers) found 44%.',
    ],
    `IN THE CUPBOARD (3 min)
Phillips and Zhao, 1993: 227 adults, 29.3 per cent of all devices abandoned completely, most often in the first year and after five years. Four factors: user's opinion not considered, easy to get, poor performance, change of needs.
Biddiss and Chau, 2007: review over 25 years, mean rejection in adults 26 per cent (moved by the body) and 23 per cent (electric), in children 45 and 35 per cent. The studies differ a lot.
Salminger and others, 2022: 68 people in Austria received the questions, 25 answered, 14 of them used a prosthesis: 11 of 25 are 44 per cent. People who do not use a prosthesis may answer more often, or less often; nobody knows. Between amputations before and after 2006 there was no significant difference, but 25 answers are too few to say that technology changes nothing.
Giving up a device is not a failure of the person. Somebody who is quicker with one hand than with the prosthesis has decided well.`,
  );
  await H.fig(s, A + 'E7_topic6_cupboard.png', 'A hundred squares, 29 of them orange: devices that are not used any more. Below two bars for arm prostheses, 26 and 23 per cent', {
    key: 'Better technology alone is not enough. **Ask** the person first.',
    src: cites('phillips1993', 'biddiss2007', 'salminger2022') + '.',
  });

  // FIGURE E7_topic6_reasons.png | E7/E7_pictures.py reasons
  s = D.slide(
    'Text left',
    'Six good reasons to leave it at home',
    [
      'You wear a device all day, not for one lift. Then other things count: **weight, skin, heat, noise, battery, time**.',
      'In the survey in Austria 61% complained about comfort and 52% about weight (23 answers).',
      'Look at the last field. Engineers like to solve the problem they can see, and the person has another one.',
      'Which of the six would stop **you**?',
    ],
    `SIX REASONS (3 min)
Comfort 60.87 per cent, weight 52.17 per cent (Salminger and others, 2022). Noise and heat appear in the review of Cordella and others, 2016, about what users of arm prostheses want.
Weight feels different for a prosthesis: a real hand weighs about the same, but it is carried by bones and muscles. The artificial one hangs on the skin.
Let each student choose the reason that would stop him or her. Count hands. There will not be one winner.
Engineering for the cupboard: 200 g less at the hand can be worth more than ten more grips.`,
  );
  await H.fig(s, A + 'E7_topic6_reasons.png', 'Six fields with drawings: weight, skin and heat, noise, battery, time, not asked', {
    key: 'A device is used when it gives **more than it asks for**, every day.',
    src: cites('salminger2022', 'cordella2016') + '.',
  });

  // FIGURE E7_topic6_weight.png | E7/E7_pictures.py weight_places
  s = D.slide(
    'Text left',
    'The same mass costs more at the foot',
    [
      'You swing your leg with every step. A mass at the foot must be speeded up and stopped **each time**.',
      'Researchers fixed weights to five men while they walked. The further from the hip, the more energy it cost.',
      'At the waist the same mass was cheapest.',
      'So put the motor and the battery near the body, and lead the force to the ankle with a cable. The cable has a price, too: friction.',
    ],
    `WEIGHT FAR OUT (2 min)
Browning and others, 2007: 5 men, loads at the foot, the shank, the thigh and the waist. The cost rises with the mass and with the distance.
Five young men are few. But the reason is mechanics: what is swung counts with the square of its distance (moment of inertia, A2).
The same thought as in A4: motors near the base make a light arm.
Our sleeve carries everything on the forearm. How would you change it? Motor on the back, battery on the belt, a cable along the arm.`,
  );
  await H.fig(s, A + 'E7_topic6_weight.png', 'A person with four marks at waist, thigh, shank and foot; bars show that the same mass costs least energy at the waist and most at the foot', {
    key: 'Heavy parts **near the body**, light parts far out.',
    src: cites('browning2007') + ', 5 people.',
  });

  // FIGURE E7_topic6_empty.png | E7/E7_pictures.py empty
  s = D.slide(
    'Text left',
    'The battery is empty, the habit stays',
    [
      'During eight lifts the person got used to the help. Then the battery is empty.',
      'In the ninth lift the muscles pull as if help would come. When the hand opens, the arm is at **86°**. The shelf is at 115°.',
      'Three boxes come down again. The fourth one lands on the shelf: the person has learned again.',
      'On a staircase there is no second try. What must happen when the power goes? The makers have to answer this **for their device and its task**.',
    ],
    `THE EMPTY BATTERY (3 min)
Model without Webots, share 0.5, battery empty after lift 8. Shelf at 115 degrees; a box counts only between 103 and 127 degrees, at the moment when the hand opens. These angles are: lift 9 86 degrees, lift 10 96, lift 11 102, lift 12 107. In lift 9 the arm was a little higher shortly before, about 91 degrees, and is already sinking.
Webots, experiment 6, battery empty after lift 11 of 12: in the last lift the hand opens at ${m0('empty 0.35', 'open')} degrees with share 0.35 and at ${m0('empty 0.5', 'open')} with share 0.5. More help before, larger surprise after.
This is the first lift of E7.3 the other way round.
The energy: our motor needs about 10 J for each lift, so 1,000 lifts are about 3 Wh. A telephone battery would do, for the motor alone. Computer, sensors and holding still need more.
E3 has the question behind it: what is the safe state? There is no answer for all devices. A sleeve that becomes soft while a box is in the hand: who holds the box? A knee that becomes soft on a staircase: the person falls. A motor that stays stiff can trap an arm. So somebody lists the dangers of losing power for this device and this task before a person wears it. Fading out slowly and an early warning are two possible measures, no general solution. An emergency stop is an additional measure and replaces none of this.`,
  );
  await H.fig(s, A + 'E7_topic6_empty.png', 'Two charts: lift 8 with power follows the plan up to 112 degrees; lift 9 with an empty battery: the hand opens at 86 degrees', {
    key: 'Plan the moment when the help **ends**, not only how it begins.',
    src: OWN,
  });

  // FIGURE E7_topic6_purpose.png | E7/E7_pictures.py purpose
  s = D.slide(
    'Text left',
    'What it is for decides which rules apply',
    [
      'Two sleeves, the same motor, the same program. One is sold for the warehouse, one for people with a weak arm.',
      'The first is a machine. The second is a **medical device**, because its purpose is to make up for an injury or a disability.',
      'So the sentence of the maker about the **purpose** decides: on the label, in the advertising, in the manual.',
      'Class, tests and duties follow from it.',
    ],
    `THE PURPOSE DECIDES (3 min)
European Union: Regulation 2017/745, Article 2, points 1 and 12. We read the text that is in force on 9 November 2026. "Intended purpose" is what the maker says in label, instructions and advertising.
Türkiye: the regulation on medical devices (Tıbbi Cihaz Yönetmeliği, 2 June 2021) follows the European text.
USA: the FDA has its own classes.
For machines at work see E3. The robot standards of E3 leave medical devices out.
No legal advice. Rules change, and in the European Union the Commission proposed a revision of this regulation in December 2025. Look at the primary source on the day you need it.
A trap for start-ups: one sentence on the website, "helps after a stroke", can change the class of the product.`,
  );
  await H.fig(s, A + 'E7_topic6_purpose.png', 'Two people with the same sleeve: one lifts boxes at work, a machine; one has a weak arm and wants to eat alone, a medical device', {
    key: 'Same motor, other sentence, **other rules**.',
    src: cites('eu2017mdr', 'tr2021device') + ', seen in December 2026. No legal advice.',
  });
  D.deeper(s, 'E7.G10', 'Classes and duties');

  // FIGURE E7_topic6_path.png | E7/E7_pictures.py path_
  s = D.slide(
    'Text left',
    'The long way to a person',
    [
      'From an idea to a device that people may use are seven steps, and years.',
      'Before the first person wears it, an **ethics committee** looks at the plan, and each person agrees, normally in writing, and may stop at any time.',
      'After the sale the work goes on: rare problems appear only when many people use it.',
      'If a step fails, you go back. This is what the steps are for.',
    ],
    `THE LONG WAY (3 min)
An own summary of the way, not the text of a law. The details depend on class and country.
Ethics committee and written consent: Declaration of Helsinki of the World Medical Association, last version October 2024. It holds for students, too. A test of a sleeve with classmates is research with people: ask your university first.
Trial plan published first: otherwise nobody can see which results were left out.
Independent body: in Europe a "notified body" checks the higher classes. In the lowest class (I) the maker declares it alone. Exceptions are products that are sold sterile, that measure, or that are surgical instruments for repeated use: there the body checks this one part (Article 52(7)).
Remember the interval: with 300 people without a problem the true rate can still be 1 per cent. Therefore step 7.`,
  );
  await H.fig(s, A + 'E7_topic6_path.png', 'Seven steps: ask, list what can go wrong, test without people, a few people, a trial, approval, watch', {
    key: 'Never test on yourself or a friend **because it is quicker**.',
    src: 'Own summary. ' + cites('wma2024helsinki', 'eu2017mdr') + '.',
  });

  // FIGURE E7_topic6_access.png | E7/E7_pictures.py access
  s = D.slide(
    'Text left',
    'Who gets one?',
    [
      'More than **2.5 billion people** need at least one assistive product, such as glasses, a hearing aid, a wheelchair or a prosthesis.',
      'Whether they have it depends on where they live: in some countries **3%** of those who need one, in others **90%**.',
      'A device for 50,000 euros helps few people. A good one for 50 euros, with somebody who can repair it, may help many.',
      'Price is an **engineering decision**, too.',
    ],
    `WHO GETS ONE? (3 min)
World Health Organization and UNICEF, Global report on assistive technology, 2022: more than 2.5 billion people need one or more products, 3.5 billion by 2050. Access between 3 and 90 per cent in the 35 countries of the survey.
The two prices are an example of ours, not from the report.
Ask: "What would you leave out of our sleeve to make it cost a tenth?" Maybe the motor. Many exoskeletons for work have only springs.
Spare parts, repair, training, and a person who fits it belong to the price.
Also fair: does it fit small people, dark skin (sensors with light), women, children, left-handed people? D0 has the same question for data.`,
  );
  await H.fig(s, A + 'E7_topic6_access.png', 'Two fields of a hundred dots: 3 of 100 people have the device that they need in some countries, 90 of 100 in others', {
    key: 'A device that nobody can pay for helps **nobody**.',
    src: cites('who2022assistive', 'who2022assistnews') + '.',
  });

  s = D.slide(
    'Title only',
    'Nothing about us without us: seven questions',
    null,
    `SEVEN QUESTIONS (4 min)
"Nothing about us without us" is the motto of the movement of people with disabilities; E2.5 has its history, and the United Nations wrote about it in 2004.
Use the questions for any device in the news. Let groups of three answer them for our sleeve in the warehouse, two minutes, then collect.
Question 1 is first on purpose. The rest can be perfect: if the person wants something else, the device goes into the cupboard.
Question 6: who pays when it breaks, who repairs it, what happens when the company closes? People with devices that were no longer supported have had to live with this.`,
  );
  H.rows(
    s,
    [
      ['1', 'Who asked for it? Were the people who will use it at the table **from the first day**?', X.T],
      ['2', 'Who leads, the person or the machine? How does the person say **no**?', X.S],
      ['3', 'What does it cost the body: weight, skin, time, attention?', AMBER],
      ['4', 'What happens when it is late, wrong or empty?', X.A],
      ['5', 'It helps: **compared with what**, for how many different people, for how long?', X.INK],
      ['6', 'Who can pay for it, fit it and repair it, in ten years, too?', X.INK],
      ['7', 'What does the person lose? Practice, privacy, the visit of the person who helped?', X.INK],
    ],
    0.6, 1.35, 12.13, 0.62, 0.095, 0.8, { f1: 22, f2: 18.5 },
  );
  src(s, 'Motto: ' + cites('un2004nothing') + '. Questions: this course.', 0.6, 6.5);

  // ═════════════════════════════ EXERCISE AND WRAP-UP
  D.section('Exercise and wrap-up', 'E7');

  // FIGURE E7_exercise_panel.png | E7/E7_panel_pictures.py
  s = D.slide(
    'Text left',
    'This week: help at the elbow',
    [
      '**Guess first,** because the first run starts by itself. The motor pulls as strongly as the muscle. How much less **effort** than the bare arm? How many of the **twelve boxes** land on the shelf?',
      '**1.** Then open **help_at_the_elbow.wbt** in Webots. The control panel opens in your browser.',
      '**2.** Open an experiment and choose what you expect. Only then press **Run**.',
      '**3.** Read three things together: the effort of the muscles, the boxes on the shelf, the force of the motor under the cuff.',
      '**Only for the model person.** Never try such a program on a person.',
    ],
    `THE EXERCISE (3 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is experiment 1, as delivered. So collect the guesses first, and do not tell the result. The students know the effort from E7.3. So ask for the boxes, too: how many of twelve, and if one is lost, which one? Is the hand too high or too low? The bare arm brings all twelve.
NEVER ON A PERSON: say it aloud, also "not on yourself and not on a friend". A machine that is worn on the body needs separate, tested safety functions and a check by experts before the first person wears it (E7.6).
Folder of the exercise: E7_help_at_the_elbow (as a zip file: unzip it first), world worlds/help_at_the_elbow.wbt. Compare always with the bare arm of the same person.
The picture shows experiment 3 with a chosen answer. It is an example and not the solution.
Open the world once on your own computer before the lecture. Nothing is downloaded from inside Webots.
One run: twelve boxes with each arm, about 34 seconds of simulated time. "Fast" does not change this time, it only does not wait for the clock.
The panel changes the constants at the top of controllers/sleeve/sleeve.py. The last experiment asks for a program.
Without the panel: change the values in the file, save, and reload the world.
If experiments 1 to 3 are done BEFORE E7.3, the guesses are worth more.
Not collected, not graded.`,
  );
  await D.fit(s, A + 'E7_exercise_panel.png', 5.7, 1.3, 7.03, 4.45, 'The control panel of the exercise with the question of an experiment and possible answers');
  key(s, 'First the guess, then the run. A guess that was wrong shows you **where to look**.', 5.85, 0.9);

  // FIGURE E7_exercise_world.jpg | E7/E7_webots_pictures.py shot
  s = D.slide(
    'Text left',
    'The person in the exercise is a model',
    [
      '**It has** a plan for the movement, a habit from the lifts before, corrections a tenth of a second late, and muscles that get tired.',
      '**It learns**: if help comes, it pulls less in the next lift.',
      '**It has not**: pain, fear, a shoulder, a second muscle that holds against the first one, a bad day.',
      'So the exercise shows how the machine and a person can work **against each other**. It does not show what is healthy.',
    ],
    `A MODEL PERSON (3 min)
Everything we claim about effort is about this model. The parts are taken from the literature in a very simple form: tiredness from Frey-Law and others (2012), prepared force and slow reduction of effort from Emken and others (2007). The numbers for strength, delay and habit were chosen by us and are written at the top of people.py.
A good model answers one kind of question. Ours answers: what happens when share, moment and person change.
What it cannot answer: does training with the sleeve make somebody stronger? Is 40 N at the cuff comfortable?
Its two arms are exactly equal, so the difference between them is the effect of the sleeve. The arms of a real person are not equal.
In the README there is a list of all simplifications. Let the students find the one that they would repair first.`,
  );
  await H.fig(s, A + 'E7_exercise_world.jpg', 'The simulated world of the exercise: a figure at a table with boxes and a shelf, one arm with the sleeve and one bare arm', {
    key: 'A model shows what **can** go wrong. People show what does.',
    src: 'Parts of the model: ' + cites('freylaw2012', 'emken2007') + '.',
  });

  s = D.slide(
    'Title only',
    'Eight experiments: what do you expect?',
    null,
    `WHAT DO YOU EXPECT? (3 min)
Give them two minutes to write down a guess for each line, alone. Then compare with the neighbour.
The guesses of the panel are saved with the results, so nobody has to remember them.
Every experiment starts from the values of the delivered program: share 0.5, no delay, muscle signal, full battery, one average person. Only what stands in the line is changed. Experiment 7 has a person with 8 Nm and share 0.7.
Do not show the next two slides before they have run the experiments or at least made their guesses.`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Your guess'],
      ['1, 2', 'Share 0.5 on time; then the motor is off', 'How much less effort? What does the sleeve cost?'],
      ['3', 'The help comes 0.2, 0.4, 0.6 s later', 'Which delay is the first that makes it harder?'],
      ['4', 'Share 0.65, 0.75, 0.9', 'What gets better, what gets worse?'],
      ['5', 'Listen to the movement, or pull like a spring, both with share 0.5 and 0.35', 'Which of the two helps more?'],
      ['6', 'Share 0.35, then 0.5; battery empty before the last lift', 'Is the last lift like one with the bare arm?'],
      ['7', 'A weak arm, share 0.7: always the same help, or as needed', 'In which run do the muscles do more?'],
      ['8', 'Twelve different people, then twelve others', 'Does it help all of them?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 5.7, 5.63], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, 'Write your guesses down before you run anything.', { x: 0.6, y: 6.4, w: 12.1, h: 0.4, fontSize: 18, bold: true });

  s = D.slide(
    'Title only',
    'What we measured: one average person',
    null,
    `ONE AVERAGE PERSON (4 min)
Our own runs in Webots R2027a, mean of five runs (GROUP 1 to 5: other pauses, other noise). The same number gives the same run again. Small differences on another computer are normal.
Effort: for each lift the average size of the muscle torque, then the average of the twelve lifts, compared with the bare arm of the same person in the same run.
Go line by line and ask: "Whose guess was different, and why?"
Share 0.65 is the lightest for the muscles. With 0.75 and 0.9 the arm swings, and the hand opens too low or too high. With late help all lost boxes are too high. 50 N is the most that this motor can do (10 Nm at 20 cm). It is the force that comes from the motor alone.
With help the first box is lost, because the arm flies up.
Ranges of the five runs, effort: as delivered ${sp('as delivered')}, 0.2 s late ${sp('late 0.2')}, 0.4 s ${sp('late 0.4')}, 0.6 s ${sp('late 0.6')}, share 0.65 ${sp('help 0.65')}, 0.75 ${sp('help 0.75')}, 0.9 ${sp('help 0.9')}.
Boxes: as delivered ${sp('as delivered', 'boxes', '')}, 0.2 s late ${sp('late 0.2', 'boxes', '')}, share 0.65 ${sp('help 0.65', 'boxes', '')}, 0.75 ${sp('help 0.75', 'boxes', '')}, 0.9 ${sp('help 0.9', 'boxes', '')}.`,
  );
  {
    const row = (t, ...ns) => [t, ns.map((n) => pc(n)).join(' / '), ns.map((n) => m0(n, 'boxes', 1)).join(' / '), `${m0(ns[0], 'cuff')} N`];
    D.table(
      s,
      [
        ['What we changed', 'Effort of the muscles', 'Boxes on the shelf, of 12', 'Largest cuff force from the motor'],
        row('1. As delivered', 'as delivered'),
        row('2. Motor off', 'off'),
        row('3. Late by 0.2 / 0.4 / 0.6 s', 'late 0.2', 'late 0.4', 'late 0.6'),
        row('4. Share 0.65 / 0.75 / 0.9', 'help 0.65', 'help 0.75', 'help 0.9'),
      ],
      { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 3.1, 2.9, 2.53], fs: 18, rowH: [0.8, 0.72, 0.72, 0.72, 0.72] },
    );
  }
  wide(s, 'Effort, boxes and force **do not agree** on the best setting. Somebody has to decide what counts.', 5.7, 0.8, 19);
  src(s, 'Own runs in Webots R2027a, mean of five. Compared with the bare arm of the same model person.', 0.6, 6.55);

  s = D.slide(
    'Title only',
    'What we measured: signal, habit, practice, people',
    null,
    `SIGNAL, HABIT, PRACTICE, PEOPLE (4 min)
Experiment 5: "movement" adds a fixed part of the weight as soon as the arm moves upwards. The "spring" does this always, also on the way down and with the empty hand, where nobody needs it. Its torque changes with the angle, like the torque of the weight. Both have the same share, so that only the rule is different. With 0.5 the movement helps much more. With 0.35 the two are close: ${pc('movement 0.35')} and ${pc('spring 0.35')}. The largest cuff force from the motor is ${m0('movement', 'cuff')} N with share 0.5, about half of the ${m0('as delivered', 'cuff')} N with the muscle signal. This number does not say how it feels on the skin. Here the motor plays the spring and needs the battery. A real spring needs no motor, no computer and no battery.
Experiment 6: the battery is empty after eleven lifts. The table shows the angle at which the hand opens in the last lift. The shelf is at 115 degrees, a box needs more than 103. With a full battery it is ${m0('as delivered', 'open')}.
Experiment 7: weak arm, 8 Nm; without the sleeve it lifts no box. Own part: how much of the lifting work (torque times angle, on the way up and at the top) comes from the muscles. It does not say whether practice helps: our model never recovers.
Experiment 8: groups of twelve. The range is over the five groups. One setting: ${sp('twelve', 'mean')}, single people from ${f0(Math.min(...all('twelve', 'best')))} to ${f0(Math.max(...all('twelve', 'worst')))} per cent. Nobody of the 60 needs more effort with the sleeve than without; among 2,400 people it is ${N.groups.muscle.worse.toFixed(1)} per cent.
Fitted: ${sp('twelve fitted', 'mean')} in the five groups. This is an ideal fitting: the program knows the signal of each person exactly.
The rule "movement" for the same groups: ${sp('twelve movement', 'mean')}, smallest gain ${least('twelve movement')} per cent, but only ${m0('twelve movement', 'boxes', 1)} boxes of 12.
Fitting does two things: a better average and, more important, a small spread.
The same two groups in the hands of two sellers give two different advertisements.`,
  );
  {
    const two = (a, b, k, u) => `${m0(a, k)}${u} and ${m0(b, k)}${u}`;
    D.table(
      s,
      [
        ['Experiment', 'Setting', 'Result', 'What it means'],
        ['5. Another signal', 'movement, share 0.5 / 0.35', `effort ${pc('movement')} / ${pc('movement 0.35')}`, 'only on the way up'],
        ['5. Another signal', 'like a spring, 0.5 / 0.35', `effort ${pc('spring')} / ${pc('spring 0.35')}`, 'on the way down, too'],
        ['6. Empty battery', 'share 0.35 / 0.5', `hand opens at ${two('empty 0.35', 'empty 0.5', 'open', '°')}`, 'more help, more surprise'],
        ['7. Weak arm', 'always the same help, 0.7', `own part ${m0('training same', 'own')}%, ${m0('training same', 'boxes', 1)} boxes`, 'the motor does most'],
        ['7. Weak arm', 'as much as needed', `own part ${m0('training needed', 'own')}%, ${m0('training needed', 'boxes', 1)} boxes`, 'the person does more'],
        ['8. Twelve people', 'one setting for all', `average ${pc('twelve')}, smallest gain ${least('twelve')}%`, 'a lot, or almost nothing'],
        ['8. Twelve people', 'fitted to each person', `average ${pc('twelve fitted')}, smallest gain ${least('twelve fitted')}%`, 'clear help for all 60'],
      ],
      { x: 0.6, y: 1.3, w: 12.13, colW: [2.4, 3.0, 3.6, 3.13], fs: 16.5, rowH: 0.52 },
    );
  }
  wide(s, 'One setting does not fit everybody. **Fitting** helps each of the 60 model people clearly.', 5.65, 0.8, 19);
  src(s, 'Own runs in Webots, five for each line; experiment 8: five groups of twelve.', 0.6, 6.55);

  s = D.slide(
    'Text left',
    'Your own rule: can you beat the simple one?',
    [
      '**Experiment 9**: twelve people, no fitting. Write the function **own_rule**. It gets the arm and the share, and returns the motor torque.',
      'Beat the rule “movement”: when the arm goes up, carry half of the weight.',
      'A hint: the muscle signal is early, the speed is sure. **Use both.**',
      'You win if the same people have **less effort** and **at least as many boxes**, with at most 40 N from the motor under the cuff.',
    ],
    `YOUR OWN RULE (3 min)
What the function sees: arm.muscle (smoothed signal), arm.speed (degrees per second), arm.angle (degrees), arm.heavy (torque of the weight at this angle if the hand holds a box). It does not see whether there is a box, as in real life.
HOW TO COMPARE: run "movement" with PEOPLE 12, GROUP 1, share 0.5, and write down effort, boxes and cuff force. Write your rule into own_rule, save, run "your rule" with the same settings. Then do both for the groups 2 to 5, and at last for a group that you have never used. The panel has buttons for the groups 1 and 4.
RULES: less average effort than "movement" and at least as many boxes, group by group, with the same people; no fitting; at most 40 N from the motor under the cuff. 40 N at 20 cm are 8 Nm, therefore min(8.0, ...).
Webots, 60 model people, groups 1 to 5, share 0.5, compared with the bare arm:
"movement": ${pc('twelve movement')} on average, ${m0('twelve movement', 'boxes', 1)} boxes, ${m0('twelve movement', 'cuff')} N. Boxes in the five groups: ${groupBoxes('twelve movement')}.
"the larger of the two": ${pc('twelve own')}, ${m0('twelve own', 'boxes', 1)} boxes, ${m0('twelve own', 'cuff')} N. Boxes in the five groups: ${groupBoxes('twelve own')}. The program: return min(8.0, max(share * arm.heavy if arm.speed > 10 else 0.0, share / (1 - share) * arm.muscle)).
So this rule is only a candidate: over all it wins, but in group 4 it brings fewer boxes. In a calculation without Webots ${N.own_rule.fewer_with_larger} of the 60 people bring fewer boxes with it than with "movement". We tried 14 mixtures of the two signals, and none of them won in all five groups. Perhaps a student finds one.
The bare arm brings ${m0('twelve movement', 'bare_boxes', 1)} of 12 boxes to the shelf. Nearly all lost boxes are too high.
Compare with ideal fitting: ${pc('twelve fitted')}, ${m0('twelve fitted', 'boxes', 1)} boxes.
If a rule is good for your twelve people, test it with twelve others (GROUP). Otherwise you have fitted the rule to the group (D0).`,
  );
  D.code(
    s,
    `def own_rule(arm, share):
    if arm.speed > 10:
        return share * arm.heavy
    return 0.0`,
    5.7, 1.4, 7.03, 2.1, 17,
  );
  D.table(
    s,
    [
      ['Rule', 'Effort, 60 people', 'Boxes, 60 people', 'Boxes, group 4'],
      ...[['movement', 'twelve movement'], ['the larger of the two', 'twelve own']].map(([t, k]) => [t, pc(k), m0(k, 'boxes', 1), WB[k]['4'].boxes.toFixed(1)]),
      ['yours', '?', '?', '?'],
    ],
    { x: 5.7, y: 3.75, w: 7.03, colW: [2.35, 1.6, 1.6, 1.48], fs: 16, rowH: 0.46 },
  );
  key(s, 'The larger of the two **loses in group 4**. And your rule?', 5.95, 0.6, { fs: 17 });
  src(s, 'Own runs in Webots, five groups of twelve model people. Boxes of 12 for each person.', 5.7, 6.6, 7.03);

  H.takeaway(s = D.slide(
    'Title only',
    'What to take home',
    null,
    `TAKE HOME (2 min)
One sentence for each topic. Let the students say them first, with the six questions of slide 3.
THE TWO QUESTIONS OF THE START. How can the machine know what I want? It cannot. It guesses from signals that are early and noisy, or late and clear, and it must be easy to stop. How do we know that it really helps? By comparing with the best life without it, with many different people, for long enough, and by asking them.
NEXT: E4 puts whole robots together: parts, plugs, reliability and faults.`,
  ), [
    ['E7.1', 'A machine that you wear is a load first. It pushes against your skin, and it must fit your joint.', X.INK],
    ['E7.2', 'It guesses your wish. Early signals are noisy, clear signals are late.', X.S],
    ['E7.3', 'The moment counts more than the strength. For practice, look at how much the person still does.', X.A],
    ['E7.4', 'Between hand and tip a computer can make things smaller and calmer. It takes away touch and time.', X.T],
    ['E7.5', 'Ask of every number: compared with what, for how many people, for how long?', X.INK],
    ['E7.6', 'Ask the people who will use it, early. Weight, skin, price and rules decide, too.', AMBER],
  ], 0.78, 0.9);

  H.quiz(
    [
      {
        name: 'forces and signals',
        ask: [
          'A motor gives 6 Nm at the elbow. The cuff sits 15 cm from the axis. How large is its force under the cuff?',
          'The share is 0.8. The muscle pulls with 2 Nm. How strongly does the motor pull?',
          'An instrument is 40 cm long, 10 cm of it inside. The hand moves 9 mm to the left. What does the tip do?',
          'You double the memory of the filter behind a muscle signal. What gets better, what gets worse?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on the slide after the next one.',
      },
      {
        name: 'does it help?',
        ask: [
          '“30% less effort than with the motor off.” What do you ask?',
          'A person after a stroke trains with a strong robot. Every movement looks perfect. What does this not tell you?',
          'Ten people tried it, nobody was hurt. May you write “safe”?',
          'All people first walk without the device, then with it. They are faster with it. What else could be the reason?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nThese four need no calculation. Ask for the reason, not only for the answer. The answers are on the next slide.',
      },
    ],
    [
      '6 ÷ 0.15 = **40 N**.',
      '0.8 ÷ 0.2 = 4 times the muscle: **8 Nm**.',
      'It moves **3 mm to the right** (10 ÷ 30 = one third).',
      'The curve is **calmer**, and it comes about **twice as late**.',
      'And compared with **nothing at all**? With how many people, and who measured?',
      '**Who does the work.** Perhaps the motor does nearly everything, and the person little.',
      '**No.** With 0 of 10 the true rate can still be about one in four.',
      '**Practice**: they were warm and knew the path. Half of them should begin with the device.',
    ],
    `ANSWERS (3 min)
1. Force = torque / distance = 6 / 0.15 = 40 N.
2. 0.8 / (1 - 0.8) = 4. The motor pulls with 4 x 2 = 8 Nm. Together 10 Nm, of which the muscle does one fifth.
3. Inside 10, outside 30 cm: 9 x 10 / 30 = 3 mm, to the other side.
4. Half height after twice the time. The trembling falls, but not to one half: in our calculation from 16 to 11 per cent when the memory goes from 10 to 20 ms.
5. The motor may first have to make up for its own weight. Ask for the bare arm, the number of people, the spread, and who paid.
6. People reduce their effort when the error stays small. So measure the part that the person does. Which kind of help leads to a better recovery is a question for trials with people (E7.5).
7. 0 of 10: up to 26 per cent would still give "nobody" in one of twenty such tests (1 - 0.05^(1/10)).
8. Order: practice makes faster, tiredness would make slower. With half of the people in the other order, what is the same for all in the second half is cancelled.`,
  );

  D.terms(
    [
      ['Exoskeleton', 'A machine that is worn on the body and works together with the muscles. With a motor or only with springs.', 'E7.1'],
      ['Prosthesis', 'A device that replaces a missing part of the body, for example a hand or a leg.', 'E7.1'],
      ['Effort', 'Here: the average size of the muscle torque in a lift, pushing down included, then the average of the lifts.', 'E7.1'],
      ['Muscle signal (EMG)', 'A small voltage on the skin above a muscle that works. It comes before the force.', 'E7.2'],
      ['Threshold', 'A value of the signal. Above it the program starts the help.', 'E7.2'],
      ['Fitting', 'Setting a device for one person, for example with a known weight.', 'E7.2'],
      ['Share', 'The part of the pull that the program gives to the motor, between 0 and 1.', 'E7.3'],
      ['Assist as needed', 'Help that becomes a little smaller each time, and larger when much is missing.', 'E7.3'],
      ['Teleoperation', 'A person moves a handle at one place, and a robot does the movement at another place.', 'E7.4'],
      ['Remote centre of motion', 'A fixed point, for example in the skin, around which a robot turns an instrument.', 'E7.4'],
      ['Tremor', 'The small trembling of every hand, about 6 to 16 times per second.', 'E7.4'],
      ['Force feedback', 'Motors in the handle let the hand feel what the tip touches.', 'E7.4'],
      ['Randomised trial', 'A comparison with people in which chance decides who gets what.', 'E7.5'],
      ['95% interval', 'A range that is calculated from the data. In about 95 of 100 repeated tests it contains the true average.', 'E7.5'],
      ['Crossover', 'Everybody tries both things, one after the other. Good plans give half of the people the other order.', 'E7.5'],
      ['Review', 'A study that collects and judges all trials about one question.', 'E7.5'],
      ['Medical device', 'A product whose purpose is medical, for example to make up for an injury. Special rules apply.', 'E7.6'],
      ['Ethics committee', 'A group that checks a study with people before it begins.', 'E7.6'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word is explained.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'Signals, forces, walking', ids: ['cavanagh1979', 'deluca1997', 'kuiken2009', 'hargrove2013', 'emken2007', 'wolbrecht2008', 'israel2006', 'poggensee2021', 'malcolm2013', 'slade2022', 'browning2007', 'delooze2016', 'freylaw2012'] },
      { head: 'Surgery with a robot', ids: ['fda2026ras', 'guthart2000', 'taylor1995', 'aksungur2015', 'riviere1998', 'bergholz2023', 'marescaux2002', 'xu2014', 'wang2026tele', 'lee2024', 'kim2025srth', 'jayne2017'] },
      { head: 'Trials and reviews', ids: ['rodgers2019', 'mehrholz2018', 'mehrholz2025', 'hidler2009', 'spungen2024', 'tilson2010', 'perera2006'] },
      { head: 'People, rules, money', ids: ['phillips1993', 'biddiss2007', 'salminger2022', 'cordella2016', 'eu2017mdr', 'tr2021device', 'wma2024helsinki', 'who2022assistive', 'who2022assistnews', 'un2004nothing'] },
      { head: 'Go deeper', ids: ['kazerooni1989', 'funda1996', 'aghakhani2013', 'taylor1999', 'colgate1994', 'lawrence1993', 'hogan1985', 'ott2010', 'buerger2007', 'marchal2009', 'farrell2007', 'smith2011', 'deluca2010', 'zhang2017exo', 'collins2015', 'awad2017', 'sawicki2020', 'schiele2006', 'zanotto2015', 'dwan2019', 'cfr890exo', 'fda2026classes', 'eu2022harmonised', 'iec80601-2-77', 'iec80601-2-78'] },
      { head: 'To read next', ids: [['who2022assistive', 'Free. Who needs what, and who gets it'], ['sawicki2020', 'Free. Ten years of machines that make walking easier']] },
      {
        head: 'The person, the sleeve and the pictures',
        lines: ['Sleeve and model person: own models of this course. Exercise world: Webots R2027a. All pictures and charts: own work (source/E7)'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at PubMed, or at the authority itself. Rules and pages of authorities were read in December 2026.

WHO PAID, for the studies on the main slides, as far as the papers say it: RATULS and ROLARR public money; Mehrholz 2025 no dedicated funding; Spungen a programme of the US Department of Veterans Affairs; in Slade 2022 one author has a patent on such devices; in ROLARR several authors trained surgeons for the maker.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['E7.G1', 'A fixed point in the skin', 'Two ways to build it, one equation, and why it drifts'],
      ['E7.G2', 'Smaller, calmer, later', 'Two kinds of error, filters, and subtracting the tremor'],
      ['E7.G3', 'Feeling through the robot', 'How hard may a thing be when the force comes late?'],
      ['E7.G4', 'Motor and person in one loop', 'Amplification, a map, impedance and admittance'],
      ['E7.G5', 'As much as needed', 'A rule that forgets, and two who learn together'],
      ['E7.G6', 'From the skin to a command', 'Four steps, windows, and the next day'],
      ['E7.G7', 'Pushing at the ankle', 'Searching for the best push with a person in the loop'],
      ['E7.G8', 'Where is the axis of a joint?', 'How far a cuff slides, and joints that forgive'],
      ['E7.G9', 'Evidence, calculated', 'Pairs, order, number of people, the next person'],
      ['E7.G10', 'Classes and duties', 'Europe, USA, Türkiye in short, with the date'],
    ],
    `GO DEEPER
Ten items for readers who want the equations, the loops and the statistics. They need vectors, matrices, complex numbers and a normal distribution (A0).
All numbers come from E7/E7_deeper_numbers.py. They belong to our models: the sleeve, the model person, an instrument of 40 or 50 cm.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.`,
  );

  // ──────────────── G1
  // FIGURE E7_G1_mechanisms.png | E7/E7_deeper_pictures.py mechanisms
  s = D.deep(
    'E7.G1',
    'Text left',
    'Two ways to hold a point where there is no joint',
    [
      'Here you see how a robot keeps the hole in the skin still, and what can go wrong.',
      '**By the mechanism.** Bars form two parallelograms on two fixed joints. The instrument can only turn around one point in space, whatever the program does.',
      '**By the program.** An ordinary arm with enough joints. The program chooses the joint speeds so that the hole stays still. This is flexible, and it depends on sensors and software.',
      'Both need to know **where the hole is**, and it moves with the breath.',
    ],
    `REMOTE CENTRE OF MOTION
A mechanism with a remote centre was described for surgery by Taylor and others in 1995. Aksungur (2015) reviews the mechanisms.
Freedoms: an instrument through a fixed point has 6 - 2 = 4: two tilts, one slide along itself, one turn about itself.
The picture on the left: two cranks on fixed joints in one line with the hole, two bars, the instrument. Five moving parts, seven joints, so 3 x 5 - 2 x 7 = 1 freedom in the plane. The lower bar stays parallel to the line of the fixed joints, so the instrument stays parallel to the left crank, and the point on it that lies on this line never moves.\nSafety view (E3): with stiff bars and a right set-up a software mistake cannot move the hole sideways. A wrong set-up at the start can, and bars bend a little. With the program the check must come from a second, independent measurement.
Not the same: the remote centre of COMPLIANCE in B3 is a property of a soft tool.`,
  );
  await H.fig(s, A + 'E7_G1_mechanisms.png', 'Left: two parallelograms of bars on two fixed joints hold the instrument so that it turns around the hole. Right: an arm with two free joints, whose program must keep the hole still', {
    src: cites('taylor1995', 'aksungur2015') + '. Own drawing.',
  });

  s = D.deep(
    'E7.G1',
    'Title only',
    'The hole is one more row in the matrix',
    null,
    `THE EQUATION
Example in the plane: an arm with 4 joints, the instrument is the last link, 400 mm long. Upper row (2 equations): speed of the tip. Lower row (1 equation): the point of the instrument that is in the hole at this moment must not move along the normal n. In space the lower row has two lines, because the hole blocks two directions.
J_hole belongs to the point of the instrument at the hole, so it changes when the instrument slides. It needs the depth.
Sliding through the hole is allowed: n has no component along the instrument.
Funda and others (1996) wrote such conditions as a constrained optimisation; Aghakhani and others (2013) put the sliding into the kinematics as an extra variable.
The solution is exact only if the wish is possible for the arm and the rows do not contradict each other. Near a stretched arm one uses a damped inverse.\nz is any joint speed. The bracket is a projector: it lets through only the part that moves neither tip nor hole: the free elbow of a robot with extra joints, useful to stay away from people beside the table. A2 has the pseudo-inverse.`,
  );
  gain(s, 'Here the fixed point becomes a condition on the joint speeds that a program solves many times per second.');
  H.formula(s, E + 'rcm', '', 0.6, 1.75, 12.13, 1.6, { fs: 24 });
  H.rows(
    s,
    [
      ['Upper row', 'The tip moves as the surgeon wants. The error of the tip is fed back with a first gain.', X.A],
      ['Lower row', 'The point at the hole does not move sideways. n is the direction across the instrument. A second gain pulls it back if it has left the hole.', X.S],
      ['Free joints', 'If the arm has more joints than rows, the bracket lets through the part of z that moves neither tip nor hole: only the elbow moves.', X.T],
    ],
    0.6, 3.55, 12.13, 0.75, 0.1, 2.0, { f1: 18, f2: 16.5 },
  );
  H.formula(s, E + 'null', '', 0.6, 6.1, 12.13, 0.6, { fs: 19 });

  // FIGURE E7_G1_drift.png | E7/E7_deeper_pictures.py drift
  s = D.deep(
    'E7.G1',
    'Text left',
    'Without feedback the hole wanders',
    [
      'The tip draws a figure of eight, six times. The computer steps every 5 ms.',
      'With the condition on the **speeds** alone, the errors of all steps add up: after 24 s the instrument misses the hole by 1.4 mm.',
      'With the error of the hole fed back the largest error is 0.022 mm.',
      'Feedback does not help against a **wrong hole**. If it lies 5 mm deeper than the program believes, the instrument misses the true hole by up to 2.1 mm.',
    ],
    `DRIFT, AND A WRONG HOLE
E7_deeper_numbers.py rcm. Tip path 180 x 60 mm in 4 s, 200 mm below the skin, K_t = K_h = 20 per second.
The largest error with feedback is 0.022 mm. This is geometry: how much the skin gives way or is pressed is another question.\nWrong depth: the point that stays still is the believed one; at the true hole the instrument moves sideways by about error x sin(tilt): 5 mm x sin(25 degrees) = 2.1 mm.
Near the hole the tilt becomes fast: 50 mm/s at the tip need 14 degrees per second at 200 mm depth, 29 at 100, 57 at 50 and 143 at 20 mm. So programs slow down there.
How does the robot find the hole? By a mark on the tube in the skin, by touching, or by measuring the side force and moving until it is small.`,
  );
  await H.fig(s, A + 'E7_G1_drift.png', 'Sideways error at the hole over 24 seconds: it grows in steps to 1.4 millimetres without feedback and stays near zero with feedback', {
    key: 'A condition on speeds is not yet a condition on **places**.',
    src: 'Own calculation (E7_deeper_numbers.py rcm).',
  });

  // ──────────────── G2
  // FIGURE E7_G2_lag.png | E7/E7_deeper_pictures.py lag
  s = D.deep(
    'E7.G2',
    'Text left',
    'Two errors in one curve',
    [
      'Here you can see why one number is not enough for a tremor filter.',
      'The tip follows the hand with a filter of 2 Hz. Nearly all of the trembling is gone. The curve comes **157 ms later**.',
      'Error **now**: average distance between tip and wish at the same moment, 0.65 mm.',
      'Error of the **shape**: after shifting the curve back, 0.04 mm. This part is lost for good, because the filter also rounds the wish.',
    ],
    `TWO ERRORS
Hand path 40 x 20 mm in 6 s, scale 5:1, so 8 x 4 mm at the tip, tremor 9 Hz with 0.12 mm (root mean square), two equal low-pass filters in a row.
Cut 8, 4, 2, 1 Hz: delay 39, 78, 157, 310 ms; error now 0.16, 0.33, 0.65, 1.26 mm (all errors are root mean squares over the whole path); error of the shape 0.011, 0.012, 0.043, 0.162 mm; without a filter 0.024 mm.
A paper that reports only one of the two can make a filter look very good or very bad.
When the target stands still (a drawn line), the shape counts. When it moves by itself (breath, heartbeat) the error now counts.
In the chart one direction of the path is shown, with a tremor of 0.1 mm at the tip, so that one can see it.`,
  );
  await H.fig(s, A + 'E7_G2_lag.png', 'The trembling hand divided by five and the smooth tip that follows 157 milliseconds later', {
    key: 'Report **both**: the delay, and the error without the delay.',
    src: 'Own calculation.',
  });

  s = D.deep(
    'E7.G2',
    'Title only',
    'How a low-pass filter trades tremor against time',
    null,
    `THE FILTER
Two equal first-order filters in a row, cut-off f_c. The size at the frequency f is 1/(1 + (f/f_c)²), because each of the two gives the root of it.
The delay of slow signals is twice the time constant, 2 / (2 pi f_c). For 4 Hz: 80 ms; measured on our path: 78.
Product of delay and cut-off is constant: 8 Hz 40 ms, 4 Hz 80 ms, 2 Hz 159 ms. A filter of higher order cuts more sharply and does not escape: for a given separation of two frequencies every causal filter needs time (A3.G13).
Wish and tremor overlap when the surgeon moves fast. Then no fixed filter can separate them.`,
  );
  gain(s, 'Here you can calculate for any cut-off how much tremor is left and how late the tip comes.');
  H.formula(s, E + 'low', 'f: how often per second; index c: the cut-off', 0.6, 1.75, 12.13, 0.95, { fs: 21, split: 8.4, size: 16 });
  H.formula(s, E + 'lag', 'for movements much slower than the cut-off', 0.6, 2.85, 12.13, 0.95, { fs: 21, split: 8.4, size: 16 });
  D.table(
    s,
    [
      ['Cut-off', 'Tremor of 9 Hz that is left', 'Delay on our path', 'Error of the shape'],
      ...N.tremor.rows.map((r) => [r.cut ? `${r.cut} Hz` : 'no filter', `${r.left.toFixed(0)}%`, `${r.lag.toFixed(0)} ms`, `${(1000 * r.shape).toFixed(0)} µm`]),
    ],
    { x: 0.6, y: 4.0, w: 12.13, colW: [2.4, 3.6, 3.1, 3.03], fs: 17, rowH: 0.41 },
  );
  src(s, 'Own calculation (E7_numbers.py tremor).', 0.6, 6.55);

  // FIGURE E7_G2_subtract.png | E7/E7_deeper_pictures.py subtract
  s = D.deep(
    'E7.G2',
    'Text left',
    'Subtract the tremor instead of slowing the hand',
    [
      'Tremor is nearly a wave with a known rhythm. An estimator learns its size and phase from the last tenths of a second, and the motor adds the **opposite wave**.',
      'The slow wish does not pass through a filter, so it is not late.',
      'In our calculation the error falls from 24 to 10 µm. With a rhythm that is wrong by 1 Hz it is 18.',
      'Riviere and others built this in 1998 and also track the changing rhythm.',
    ],
    `ESTIMATE AND SUBTRACT
A Fourier linear combiner: weights of a sine and a cosine at a fixed frequency, adapted at each step by the least-mean-square rule. Input: the hand signal after a high-pass of 3 Hz, whose phase is corrected.
The model tremor has a rhythm that wanders slowly around 9 Hz. Same path and scale as before; numbers are the error NOW, in both directions together.
Riviere, Rader and Thakor, 1998: 67 per cent less tremor in the band of 6 to 16 Hz, 30 per cent less error against the wanted motion, recorded hand movements, one direction, on a test bench.
The other way out: hold the tool together with a stiff robot that follows the force of the hand slowly, a "steady hand" (Taylor and others, 1999). Its friction and mass damp the tremor. That is admittance control (E7.G4).`,
  );
  await H.fig(s, A + 'E7_G2_subtract.png', 'Bars: error 24 micrometres without a filter, 328 with smoothing at 4 hertz, 10 when a wave of 9 hertz is subtracted, 18 with a wave of 8 hertz', {
    key: 'If you know the **form** of the disturbance, you need not wait for the average.',
    src: 'Own calculation. Idea: ' + cites('riviere1998', 'taylor1999') + '.',
  });

  // ──────────────── G3
  s = D.deep(
    'E7.G3',
    'Title only',
    'A hand, a spring, and a delay',
    null,
    `THE MODEL
The hand on the handle: mass m = 1 kg, damping b = 15 N s/m, stiffness k = 300 N/m. We chose these values; a real hand changes them all the time, by gripping harder.
The robot follows the hand exactly. The tissue is a spring K. Its force comes back T seconds late.
Condition for stability, from the Nyquist criterion (A6.G3): the loop K e^(-i w T) / Z(i w) must not enclose -1. If K is smaller than the smallest |Z|, the loop gain is below one at every frequency, and the delay cannot do any harm.
Smallest |Z| of our hand: 234 N/m, near 14 rad/s. Without the mass it would be k.
A real system adds friction, the dynamics of both robots, and sampling. Colgate and Brown (1994) give a condition for sampled systems, B2.G15 to G17 have passivity, B2.G20 has the wave variables of Niemeyer and Slotine.`,
  );
  gain(s, 'Here you find out how hard a thing may be so that the hand can feel it through a robot without shaking.');
  H.formula(s, E + 'hand', 'hand on the left, late force of the tissue on the right', 0.6, 1.75, 12.13, 1.0, { fs: 24, split: 7.0, size: 17 });
  H.formula(s, E + 'always', '', 0.6, 2.95, 12.13, 1.0, { fs: 22 });
  H.rows(
    s,
    [
      ['m, b, k', 'mass, damping and stiffness of the hand on the handle. Here 1 kg, 15 N s/m, 300 N/m, chosen by us.', X.S],
      ['K', 'stiffness of what the tip touches. Soft things are far below 1,000 N/m, a bone is far above.', X.A],
      ['T', 'time until the force of the tip has arrived at the hand.', X.T],
    ],
    0.6, 4.2, 12.13, 0.7, 0.1, 1.6, { f1: 20, f2: 17 },
  );

  // FIGURE E7_G3_limit.png | E7/E7_deeper_pictures.py limit
  s = D.deep(
    'E7.G3',
    'Text left',
    'The later the force, the softer the world must be',
    [
      'With a delay of 1 ms our hand can feel a stiffness of 15,000 N/m. With 10 ms only 1,500, with 100 ms **250**.',
      'Ten times the delay costs about ten times the stiffness, as long as the delay is short.',
      'Below 234 N/m the hand is calm with every delay. It feels only very soft things.',
      'A tight grip helps: more damping, higher border. A relaxed hand shakes first.',
    ],
    `THE BORDER
E7_deeper_numbers.py reflect. For short delays the border is about b / T: 15 / 0.001 = 15,000; 15 / 0.01 = 1,500 N/m. So the damping of the hand pays for the delay. Exactly: look for all w with w T + angle(300 - w^2 + 15 i w) = pi, 3 pi, 5 pi ... Each of them gives a stiffness K = |300 - w^2 + 15 i w|, and the border is the SMALLEST of these. For short delays it is the first one. For 0.5 s it is the second: 281, 245 and 574 N/m.\nThe curve does not fall for ever: 234 N/m at 155 ms, then 240 at 200 ms and 259 at 300 ms. The lowest value is the smallest |Z| of the slide before.
Lawrence (1993) showed the general conflict between transparency (the hand feels the true tissue) and stability.
Practical ways: send the force back smaller; show it as a colour or a sound instead of a push; let a local program near the tip limit the force, without a long way.
The numbers belong to this simple hand. Do not use them as limits of a real device.`,
  );
  await H.fig(s, A + 'E7_G3_limit.png', 'Largest stiffness that can be felt without shaking over the delay: from 15,000 newton per metre at 1 millisecond to about 250 at 100 milliseconds', {
    key: 'For short delays: largest stiffness ≈ **damping of the hand ÷ delay**.',
    src: 'Own calculation. Conflict in general: ' + cites('lawrence1993', 'colgate1994') + '.',
  });

  s = D.deep(
    'E7.G3',
    'Title only',
    'What do studies say about force feedback?',
    null,
    `EVIDENCE
Bergholz, Ferle and Weber, 2023: 56 papers with comparisons with and without force feedback, meta-analysis with Hedges' g. Signs are written so that positive means "better with force feedback".
g is the difference divided by the spread between the measurements. As a rough habit 0.2 is called small, 0.5 medium, 0.8 large. These words come from psychology and say nothing about the use for a patient.
The tasks are small ones: gripping, pushing a needle in, feeling for a hard spot, leading a catheter. "Success" mostly means that the right tissue was found by touch. The outcome "patient recovers better" is not among them.
Experience: for the force the gain was clear for people without experience (0.98) and for novices (0.84). For experts it was 0.15, with an interval from -0.18 to 0.47. Accuracy looked different: 2.78 for experts, but from only two groups. "No clear gain in few data" does not mean "no gain".
One more warning: people can feel whether they have the feedback, so they are not blind to the group. The authors checked whether missing small studies could change the result, and they think not.
What would convince you? A trial with patients, two groups, and an outcome that matters to them.`,
  );
  gain(s, 'Here you see how strong the evidence is, and what it does not cover.');
  D.table(
    s,
    [
      ['With force feedback', 'Difference (g)', 'In plain words'],
      ['Average force', '0.83', 'the hand presses clearly less'],
      ['Largest force', '0.69', 'fewer hard pushes'],
      ['Time for the task', '0.83', 'quicker'],
      ['Accuracy', '1.50', 'more exact'],
      ['Success', '0.80', 'the right spot is found by touch more often'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [4.0, 3.0, 5.13], fs: 18, rowH: 0.54 },
  );
  wide(s, '56 studies with small tasks. For experienced surgeons there are **few data**. Whether patients gain is open.', 5.35, 0.85, 20);
  src(s, cites('bergholz2023') + '. g: difference divided by the spread.', 0.6, 6.45);

  // ──────────────── G4
  // FIGURE E7_G4_loop.png | E7/E7_deeper_pictures.py loop
  s = D.deep(
    'E7.G4',
    'Text left',
    'The motor makes every correction stronger',
    [
      'Here you see why a person who is calm alone can swing together with a motor.',
      'The person sees or feels an error 0.1 s late and corrects. The correction goes to the muscles **and** to the muscle signal, and so to the motor.',
      'With share σ the correction is, in the ideal case, 1/(1 − σ) times as strong: twice for 0.5, four times for 0.75.',
      'The delay has stayed. A6 calls this the empty hand: too strong for its delay.',
    ],
    `ONE LOOP
Kazerooni described this in 1989 for machines that make the force of a person larger: the larger the amplification, the smaller the range of stable behaviour, and the person is part of the loop.
The formula below is the ideal case: slow movement, exact signal, motor below its limit. In truth the two ways have different delays: the muscle needs 50 ms, the motor way 3 x 30 ms, plus the extra delay. The next slide calculates with them.\nOur linear model near the shelf: inertia 0.30 kg m² with box and sleeve, remaining stiffness 1.9 Nm/rad (tense muscle minus weight), damping, correction of the person after 0.1 s, muscle 50 ms, motor and filter 3 x 30 ms.
With share 0.5 the corrections could be 1.9 times stronger before the arm swings; with 0.65 1.25 times; with 0.75 only 0.87, so it already swings.
People change this loop: they stiffen the arm when it becomes shaky, and then the measured muscle signal rises, too.`,
  );
  await H.fig(s, A + 'E7_G4_loop.png', 'Block diagram: the correction of the person goes to the muscles and, as a muscle signal, to the sleeve; both act on arm and box; the position comes back 0.1 seconds later');
  H.formula(s, E + 'amp', '', 5.7, 5.65, 7.03, 0.95, { fs: 17 });

  // FIGURE E7_G4_map.png | E7/E7_deeper_pictures.py map
  s = D.deep(
    'E7.G4',
    'Text left',
    'A map: share and delay',
    [
      'Each field: five simulations of twelve lifts. It shows the change of the effort, and the boxes on the shelf.',
      'Green: at least 20% less effort **and** at least 10 boxes. They lie together: share 0.35 to 0.6, delay up to 0.1 s, and one more at 0.15 s.',
      'Red: boxes are lost, although the effort looks good nearly everywhere.',
      'Violet line, calculated: to the right of it small swings grow.',
    ],
    `THE MAP
E7_deeper_numbers.py swings and loop. Average person, model without Webots.
The line crosses share 0.71 without extra delay, 0.61 at 100 ms and 0.53 at 400 ms. It asks whether small swings near the shelf grow for ever.
Left of the line there are red fields, too, from 150 ms on. There nothing swings: the late help arrives when the arm is already up and lifts it too high. The linear calculation does not know the end of a lift.
Right of the line some fields have more boxes than their neighbours, for example share 0.8 with 150 ms. The arm swings and happens to pass the shelf when the hand opens. Do not choose such a field.
Both views are needed: the theory tells why, the simulation tells how much. All this is one model person. Other people have another map.
A6.3 has the same map for a robot arm, A6.G7 the calculation.
Light green: less effort, but not 20 per cent.`,
  );
  await H.fig(s, A + 'E7_G4_map.png', 'A table of 49 coloured fields: rows are delays from 0 to 400 milliseconds, columns are shares from 0.2 to 0.9; green fields at shares 0.35 to 0.6 with delays up to 100 milliseconds and at share 0.35 with 150 milliseconds; a violet line marks where swings begin to grow', {
    key: 'Choose a field with **green neighbours**, not the best field.',
    src: OWN,
  });

  // FIGURE E7_G4_two_kinds.png | E7/E7_deeper_pictures.py two_kinds
  s = D.deep(
    'E7.G4',
    'Text left',
    'Impedance or admittance at a body',
    [
      '**Impedance**: feel a movement, answer with a force. Like a spring on the arm. The person can always push the drive.',
      '**Admittance**: feel a force, answer with a movement. A strong, slow machine lets itself be led by a light hand.',
      'Heavy machines and the “steady hand” often use the second way, light exoskeletons the first.',
      'A real machine follows a little late. Then the second way can shake when the person holds **stiffly**, for example because somebody is afraid.',
    ],
    `TWO KINDS
Hogan (1985) introduced impedance control. B2.G16 and B2.G17 compare both for a robot arm at a wall; Ott, Mukherjee and Nakamura (2010) describe where each one is good.
Impedance: tau = K (q* - q) - D q'. Needs a drive that can be turned back by the person: small gear ratio, cable or series elastic drive (A4).
Admittance: M v*' + B v* = F, then a fast velocity loop makes the machine follow v*. M is the mass that the person feels. With a machine that follows v* perfectly, this is stable for every stiffness K of the hand: M s^2 + B s + K has only good roots. A real drive needs time, for example tau = 0.05 s. For a hand that is only a spring, without mass and damping, the border is then K < B/tau + B^2/M. With M = 2 kg and B = 20 N s/m this is 600 N/m: a spring of 300 N/m is calm, one of 900 N/m shakes. The hand of E7.G3 has a mass m = 1 kg and a damping b = 15 N s/m, too, and both help: the border is (M + m + B tau)(B + b)/(M tau) = 1,400 N/m, so this hand is still calm at 900. A slower drive or a smaller B brings both borders down.
Buerger and Hogan (2007) design such controllers with a model of the person that has an uncertain stiffness, instead of asking for passivity in all cases. This gives lighter behaviour and still a guarantee within the assumed range.`,
  );
  await H.fig(s, A + 'E7_G4_two_kinds.png', 'Two rows: impedance control measures the movement and answers with a force; admittance control measures the force and answers with a movement');
  H.formula(s, E + 'imp', '', 5.7, 5.45, 3.45, 0.8, { fs: 15 });
  H.formula(s, E + 'adm', '', 9.28, 5.45, 3.45, 0.8, { fs: 15 });
  src(s, cites('hogan1985', 'ott2010', 'buerger2007') + '.', 5.7, 6.45, 7.03);

  // ──────────────── G5
  s = D.deep(
    'E7.G5',
    'Title only',
    'Two who learn: person and robot',
    null,
    `TWO LEARNERS
u is the part of the person, r the part of the robot, e what is still missing. The task needs 1.
Each of the two raises its part when something is missing (g) and forgets a little each time (f < 1). For the person, forgetting means saving effort: the nervous system reduces the pull as long as the error stays small. Emken and others (2007) found this rule in walking; Wolbrecht and others (2008) put the forgetting into the controller of an arm robot.
Steady state: set u(n+1) = u(n), r(n+1) = r(n). Then r = g_r e / (1 - f_r) and u = g_u e / (1 - f_u), and with 1 = u + r + e the third formula.
Our example: f_u = 0.96, g_u = 0.5; g_r = 0.3; f_r = 1 or 0.85.
For f_r = 1 one cannot divide by 1 - f_r. Go back to the first line: r stays the same only if e = 0, and with e = 0 u falls until nothing is left.\nIn the exercise the rule has the same form: next share = 0.85 share + 0.02 max(0, missing - 10), at most 0.85. If the same number of degrees d is missing each time, the share ends at min(0.85, 2/15 x max(0, d - 10)): nothing for up to 10 degrees, 0.85 for 16.4 degrees and more. To keep half of the help, the arm must stay 13.75 degrees below the shelf each time. A box counts only up to 12 degrees. So a person who needs half of the help loses boxes with this rule. A better rule would add help before the box is lost.`,
  );
  gain(s, 'Here you see in three equations why help must forget, otherwise the person rests.');
  H.formula(s, E + 'learn', '', 0.6, 1.75, 12.13, 0.95, { fs: 19 });
  H.formula(s, E + 'steady', '', 0.6, 2.9, 12.13, 1.3, { fs: 19 });
  H.rows(
    s,
    [
      ['f = 1', 'The robot forgets nothing. The second line does not hold then. In the end the robot does everything: r = 1, u = 0, e = 0.', X.A],
      ['f = 0.85', 'The robot forgets 15% each time. In the end the person does 81%, the robot 13%, and 6% are missing.', X.S],
      ['e > 0', 'If both forget, a small error remains. It is what keeps the person working.', X.T],
    ],
    0.6, 4.4, 12.13, 0.68, 0.1, 1.7, { f1: 20, f2: 17 },
  );

  // FIGURE E7_G5_together.png | E7/E7_deeper_pictures.py together
  s = D.deep(
    'E7.G5',
    'Text left',
    'Who forgets faster loses the work',
    [
      'Left: the robot forgets nothing. At first both share the work. Then the person saves effort, and the robot takes over, exercise after exercise.',
      'Right: the robot forgets faster than the person. The person keeps most of the work.',
      'After the first exercises the movement looks **nearly perfect** in both cases. From outside you see no difference.',
      'So measure the work of the person, not only the movement.',
    ],
    `WHO FORGETS FASTER
E7_deeper_numbers.py together. After 60 exercises, the end of the picture: left person 30, robot 68 per cent. After 200: person 4, robot 96. Right: 81 and 13 per cent from about exercise 30 on.
Real robots measure the person's part with force sensors, or from the muscle signal.
The same thought in school: a tool that gives the answer before the student has thought.`,
  );
  await H.fig(s, A + 'E7_G5_together.png', 'Two charts of the part of person and robot over 60 exercises: without forgetting the robot takes over, with forgetting the person keeps about 80 per cent', {
    src: 'Own calculation. Rule: ' + cites('emken2007', 'wolbrecht2008') + '.',
  });

  s = D.deep(
    'E7.G5',
    'Title only',
    'A good idea is not yet a proof',
    null,
    `WHAT IS SHOWN, WHAT IS NOT
Marchal-Crespo and Reinkensmeyer, 2009: review of control strategies for robots that train movement. The authors write that the clinical evidence about which strategy works better is limited, and that some kinds of robot help might even slow down recovery compared with training without a robot. They ask for direct comparisons.
Israel and others, 2006: 12 people with an incomplete injury of the spinal cord; less energy and less activity of the hip muscles in the robot than with the hands of therapists, smaller difference when they were asked to work as hard as they could.
RATULS, 2019: the robot in this trial gave more or less help as required, and the arm function was not better than with usual care.
Mehrholz and others, 2018: 45 trials for the arm together; standardised difference 0.32 for arm function, from 41 trials with 1,452 people.
So: strong reasons from the theory of learning, clear effects during the training, weak evidence that this choice changes the life afterwards.`,
  );
  gain(s, 'Here you see which step of the argument is measured, and which one is hope.');
  D.table(
    s,
    [
      ['Step of the argument', 'State of the evidence', 'Source'],
      ['People do less when the robot does more', 'measured, 12 people', cites('israel2006')],
      ['A robot that forgets keeps the person working', 'measured in training', cites('wolbrecht2008')],
      ['Training with a robot improves the arm a little', 'all trials together: small gain', cites('mehrholz2018')],
      ['It is better than usual care in one large trial', '[[a|not shown]], 770 people', cites('rodgers2019')],
      ['Help as needed is better than fixed help', '[[a|open]] in the review of 2009', cites('marchal2009')],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [5.2, 4.0, 2.93], fs: 17, rowH: 0.56 },
  );
  wide(s, 'Our exercise shows only the **second** line. It has no recovery inside.', 5.6, 0.8, 20);

  // ──────────────── G6
  // FIGURE E7_G6_steps.png | E7/E7_deeper_pictures.py steps
  s = D.deep(
    'E7.G6',
    'Text left',
    'Four steps from the skin to a number',
    [
      'Here you see what a program does with the signal before it decides anything.',
      '**1.** Two electrodes over the same muscle; only their difference counts. Mains hum, nearly equal in both, becomes much weaker.',
      '**2.** Slow parts below 20 Hz are made much weaker. They come from cables and skin that move.',
      '**3.** All values become positive.',
      '**4.** A smooth average. Divide it by the value of a known effort, and people can be compared.',
    ],
    `THE CHAIN
Muscle signals on the skin contain most of their useful part between some tens and some hundreds of hertz. De Luca and others, 2010, recommend a high-pass corner of 20 Hz against movement artefacts for general use. A3 has sampling: 1,000 values per second or more, with an analogue filter before the converter.
No filter cuts like a knife. The one in the picture is of the first order: about 0.4 of a wave of 10 Hz is left and 0.1 of a wave of 2 Hz. Steeper filters leave less.\nDifference of two electrodes: common-mode rejection. It works as far as the hum is the same at both electrodes. A third electrode gives the reference.
Division by the signal at maximum voluntary contraction (or at a known load, as FITTED in the exercise) is called normalisation.
The relation between signal and force is not a straight line, changes with the angle of the joint and with tiredness. So "twice the signal" is not "twice the force" (De Luca, 1997).
The signal in the picture is invented.`,
  );
  await H.fig(s, A + 'E7_G6_steps.png', 'Four curves below each other: raw signal with slow movement, only the fast part, all values positive, smooth average', {
    src: '20 Hz: ' + cites('deluca2010') + '. Signal: invented.',
  });

  // FIGURE E7_G6_windows.png | E7/E7_deeper_pictures.py windows
  s = D.deep(
    'E7.G6',
    'Text left',
    'How long may the program listen?',
    [
      'For several grips the program takes a **window** of the signal, calculates some numbers for each electrode, and a classifier chooses the grip.',
      'A long window gives calmer numbers and fewer mistakes. A long window also comes late.',
      'In a study with 20 people the best delay of the whole control was **100 to 125 ms**. Another study found the best window at **150 to 250 ms**.',
      'Our invented signals show the same bend in the curve.',
    ],
    `WINDOWS
Farrell and Weir, 2007: 20 people without an amputation moved boxes with a hand that they wore; the best controller delay was between 100 and 125 ms.
Smith and others, 2011: 13 people without an amputation and a virtual arm; window between 150 and 250 ms, when classification error and delay are both counted.
Our calculation: 8 electrodes, 5 grips, 10 invented people. Average size in each window, logarithm, linear discriminant analysis. 50 ms: 85 per cent, 100: 94, 150: 96, 250: 98, 400: 98. Training and test on the same day.
Real systems overlap the windows: a window of 200 ms, a new decision every 25 ms. A majority vote of the last decisions makes the hand calmer, and later.
The formula: s_k,i are the N values of electrode k in the window, A_k is their average size. 0.02 keeps the logarithm away from zero for a quiet electrode. x is the list of the eight numbers; w and b are learned from examples for each grip c, and the largest sum wins.`,
  );
  await H.fig(s, A + 'E7_G6_windows.png', 'Grips recognised correctly over the window length: from 85 per cent at 50 milliseconds to 98 at 250 and more', {
    src: cites('farrell2007', 'smith2011') + '. Curve: own calculation.',
  });
  H.formula(s, E + 'mean', '', 5.7, 5.65, 7.03, 0.78, { fs: 14 });

  // FIGURE E7_G6_days.png | E7/E7_deeper_pictures.py days
  s = D.deep(
    'E7.G6',
    'Text left',
    'The same program on another day',
    [
      'All five numbers come from **one** method and the same invented signals. What changes is what it learned from, and the test.',
      'Windows of the same movement in training and test: 98%. This is a **leak**, because neighbours look alike.',
      'Another day: 87%, and the worst person has 75%. Another person: 71%.',
      'Two new examples of each grip on the new day bring it back to 94%.',
      'So a short lesson in the morning repairs most of the loss.',
    ],
    `ANOTHER DAY
E7_deeper_numbers.py grips. Each person has an own pattern; each day each electrode changes its strength by about 22 per cent, and each grip a little more. These sizes are our assumption, so the numbers are an example, not a prediction.
Learned from: a random 75 per cent of all windows of the day; some repetitions of the day; a whole other day; nine other people; the other day plus two new examples of each grip, which count six times.\nD0.6 has the leak and the split by person. Here the split by DAY matters most, because the device is used by the same person on other days.
"Mixed" is only a little better than "new repetitions" here. With real signals, where windows overlap, the difference is usually larger.
What helps: learning on several days and in several positions of the arm, electrodes in a socket that always sits the same, sensors for the movement as well.
Ask of every paper: same day or another day? Sitting or in daily life? People with or without an amputation?`,
  );
  await H.fig(s, A + 'E7_G6_days.png', 'Five bars: same day mixed 98 per cent, same day new repetitions 97, another day 87, another person 71, another day after two new examples 94', {
    key: 'Test as it will be used: **the same person, another day**.',
    src: 'Own calculation with invented signals.',
  });

  // ──────────────── G7
  s = D.deep(
    'E7.G7',
    'Title only',
    'Ten years of pushing at the ankle',
    null,
    `STUDIES OF THE ANKLE
Here the reader gets the main results with their comparison. Always read the last column.
Malcolm and others, 2013: air pressure from outside, 8 people.
Collins, Wiggin and Sawicki, 2015: a spring and a clutch, no motor and no battery. The clutch holds the spring while the foot is on the ground.
Zhang and others, 2017: the push was searched for each person while walking; compared with the same device without torque.
Slade and others, 2022: motors at both ankles, battery at the waist, search with sensors outside the laboratory, 10 people.
Sawicki and others, 2020, review the field: since 2013 several devices have crossed the line of "better than without".
Energy of walking from the breath: Ralston (1958) showed that people choose a speed near the smallest cost for each metre (B1_2).
All people here were healthy. A person after a stroke pushes less with one leg: Awad and others, 2017, used a soft suit with cables: the weak leg pushed 11 per cent more, and walking cost 10 per cent less energy, measured at once in the laboratory and not after months.`,
  );
  gain(s, 'Here you see what was saved, and compared with what.');
  D.table(
    s,
    [
      ['Study', 'Device', 'Energy', 'Compared with'],
      ['Malcolm and others, 2013', 'air pressure from outside', '−6%', 'without the device'],
      ['Collins and others, 2015', 'spring and clutch, no motor', '−7%', 'without the device'],
      ['Zhang and others, 2017', 'motor outside, search for each person', '−24%', 'worn, without torque'],
      ['Slade and others, 2022', 'motors at the ankles, battery at the waist', '−17%', 'normal shoes, for each metre'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [3.5, 4.2, 1.4, 3.03], fs: 18, rowH: 0.62 },
  );
  wide(s, 'The largest number of the table has the **easiest comparison**. The rows cannot be ranked.', 5.2, 0.85, 20);
  src(s, cites('malcolm2013', 'collins2015', 'zhang2017exo', 'slade2022') + '. Overview: ' + cites('sawicki2020') + '.', 0.6, 6.35);

  // FIGURE E7_G7_search.png | E7/E7_deeper_pictures.py search
  s = D.deep(
    'E7.G7',
    'Text left',
    'Search with the person in the loop',
    [
      'The best push is different for each person. So the program tries settings and measures the breath.',
      'One measurement takes minutes and is noisy. Trying a whole table of settings makes a person tired.',
      'An **evolution strategy** tries a few settings, keeps the better half, and draws the next ones around them.',
      'In our example it comes to 80.7 with 32 measurements, a table of 36 settings to 82.3. The best possible is 80.',
    ],
    `HUMAN IN THE LOOP
E7_deeper_numbers.py search: an invented bowl with two numbers (when, how strongly), noise of 3 per cent for each measurement, and a person who gets 6 per cent better by practice during the test. 1,000 repetitions, median. 9 of 10 table searches end between 80.4 and 84.5 or better, 9 of 10 strategies better than 82.5.
Zhang and others (2017) used a strategy of this kind (CMA-ES, covariance matrix adaptation) with four numbers and short estimates of the energy. Slade and others (2022) replaced the breath by sensors on the leg and a learned model that says which of two settings is better.
The table wastes measurements in bad corners and trusts one lucky measurement. The strategy averages over several good ones.
C4 and D3 have searching and learning in general.`,
  );
  await H.fig(s, A + 'E7_G7_search.png', 'A map of the energy over moment and strength of the push with the tested settings of four rounds, and the results: 100 without a change, 82.3, 80.7 and 80', {
    src: 'Own calculation, invented bowl. Method in studies: ' + cites('zhang2017exo', 'slade2022') + '.',
    key: 'Few, noisy measurements: **average over good ones**, do not trust the best one.',
  });

  s = D.deep(
    'E7.G7',
    'Text left',
    'Is it the setting, or the practice?',
    [
      'During the search the person walks with the device for an hour, and learns.',
      'Poggensee and Collins separated the two. With a **general** setting the saving was 10% at the first try and 31% after long training, compared with the device switched off.',
      'Training needed about **109 minutes** of walking.',
      'So a part of the success of “personal” settings can be the success of practice. A fair study trains both groups.',
    ],
    `SETTING OR PRACTICE?
Poggensee and Collins, Science Robotics, 2021. Ankle exoskeletons, three groups with different kinds of training. With training and a personal setting the energy was 39 per cent lower than switched off. Their estimate: about half of this came from the training, about a quarter from the personal setting.
For your own experiment: measure the general setting again at the end. If it has become better too, the difference is practice.
This is the order effect of E7.5 again, and of E2, item E2.G12.
Also note the comparison: switched off, not without the device.`,
  );
  bars(s, ['First try', 'After training'], [10, 31], 5.7, 1.3, 7.03, 4.2, { title: 'Energy saved with a general setting (%, against switched off)', colors: ['5F6E7B', '0B8A8F'], fmt: '0"%"', hi: 38, alt: 'Two bars: 10 per cent saved at the first try, 31 per cent after training, with the same general setting' });
  key(s, 'Measure the **old** setting again at the end.', 5.65, 0.75);
  src(s, cites('poggensee2021') + '.', 5.7, 6.5, 7.03);

  // ──────────────── G8
  // FIGURE E7_G8_axis.png | E7/E7_deeper_pictures.py axis
  s = D.deep(
    'E7.G8',
    'Text left',
    'How far does the cuff slide?',
    [
      'Here you can calculate the sliding for any error of the axis.',
      'a and b say how far the axis of the motor lies in front of and above the axis of the elbow. q is the angle of the elbow, q₀ the angle at which the sleeve was put on.',
      '1 cm in front and 1 cm above: the cuff wants to slide by **16 mm**. With 2 cm in front it is 20 mm.',
      'If it cannot slide, soft tissue and the joint take the force.',
    ],
    `SLIDING
E7_deeper_numbers.py axes_. The exact values come from the geometry of two arms with different axes; the formula is the first order and good for errors that are small compared with the 20 cm of the cuff: 15.7 instead of 16.2 mm, 19.1 instead of 20.3, 34.8 instead of 38.0.
Also the ANGLE of the motor is wrong: by 6.2 degrees with 20 and 10 mm. So a sensor in the motor does not measure the elbow.
Force: sliding times the stiffness of cuff and skin along the arm. We give no number, because this stiffness differs very much.
Schiele and van der Helm (2006) list how joints of people and machines differ, and what this does to comfort.`,
  );
  await H.fig(s, A + 'E7_G8_axis.png', 'Bars for six errors of the axis: 3.5, 12.3, 16.2, 20.3, 38.0 and minus 15.3 millimetres of sliding');
  H.formula(s, E + 'slide', '', 5.7, 5.65, 7.03, 0.8, { fs: 18 });
  src(s, 'Own calculation. Background: ' + cites('schiele2006') + '.', 5.7, 6.55, 7.03);

  s = D.deep(
    'E7.G8',
    'Title only',
    'Joints that forgive',
    null,
    `JOINTS THAT FORGIVE
Freedoms: an elbow with one freedom and a machine with one freedom, coupled at two cuffs, form a closed chain that is over-constrained as soon as the axes differ. Each passive joint added to the chain takes one constraint away.
Zanotto and others (2015) misaligned a knee exoskeleton on purpose. The forces between leg and machine changed clearly, most of all at the thigh. Extra passive joints add mass, and the mass makes forces, too; a program that cancels the inertia of the machine reduced them.
Schiele and van der Helm (2006) proposed passive joints in series with the driven ones, so that the machine transmits torque and little else.
Soft suits: Awad and others (2017) with cables at the ankle. The cable pulls the joint together, because there is no bar that takes the reaction. The person carries it with the skeleton.
There is no free solution. The table says who pays.`,
  );
  gain(s, 'Here you see four ways to live with a wrong axis, and what each one costs.');
  D.table(
    s,
    [
      ['Way', 'What it does', 'What it costs'],
      ['Adjust the lengths', 'brings the two axes together', 'time to fit'],
      ['Extra joints without a motor', 'let the cuff slide and turn', 'mass, play, more parts'],
      ['Soft cuffs', 'take up a few millimetres', 'the force comes later'],
      ['Soft suit with cables', 'has no axis at all', 'pulls along the limb, can slip'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [3.4, 4.6, 4.13], fs: 17.5, rowH: 0.68 },
  );
  wide(s, 'Test it **without power**: disconnected and checked. Bend the joint slowly. Apart from the weight, the force at the cuff should hardly change. With a person only as in E7.6.', 5.5, 0.9, 17.5);
  src(s, cites('schiele2006', 'zanotto2015', 'awad2017') + '.', 0.6, 6.55);

  // ──────────────── G9
  // FIGURE E7_G9_pairs.png | E7/E7_deeper_pictures.py pairs
  const ev = N2.evidence;
  const rho = (e) => ((e.sd_bare ** 2 + e.sd_sleeve ** 2 - e.sd_diff ** 2) / (2 * e.sd_bare * e.sd_sleeve)).toFixed(1); // correlation of the two arms
  s = D.deep(
    'E7.G9',
    'Text left',
    'When do pairs help?',
    [
      'Here you see what you gain when you test both arms of the same person.',
      'The difference between two arms of **one** person contains only what is not the same in both.',
      `One setting for all: two separate groups need **${(2 * ev.same.ratio).toFixed(1)} times** as many people in total. Most of this is because each person now gives one result and not two.`,
      `Fitted to each person: **${(2 * ev.fitted.ratio).toFixed(1)} times**. Now the sleeve helps everybody nearly alike, and the two arms of a person belong together (correlation ${rho(ev.fitted)}).`,
    ],
    `PAIRS
E7_deeper_numbers.py evidence, 400 different model people.
Standard deviation in Nm, one setting: bare ${ev.same.sd_bare.toFixed(2)}, sleeve ${ev.same.sd_sleeve.toFixed(2)}, difference ${ev.same.sd_diff.toFixed(2)}. Fitted: bare ${ev.fitted.sd_bare.toFixed(2)}, sleeve ${ev.fitted.sd_sleeve.toFixed(2)}, difference ${ev.fitted.sd_diff.toFixed(2)}.
The formula: s1 and s2 are the spreads of the two measurements, rho is their correlation. From our numbers rho is ${rho(ev.same)} with one setting and ${rho(ev.fitted)} with fitting. People in EACH of the two separate groups, for the same exactness as n pairs: (s1² + s2²) / sd² times n, that is ${ev.same.ratio.toFixed(2)} with one setting and ${ev.fitted.ratio.toFixed(2)} with fitting; in total twice as many. For equal spreads the factor for each group is 1 / (1 - rho), so 10 with rho = 0.9. Here the two spreads are not equal, and the factor is smaller. In our model the two arms of a person are equally strong and make the same pauses. With real people rho is smaller.
So pairs do not repair a device that suits some people and not others. Fitting does.
Both arms at the same time are pairs. A crossover trial makes pairs, too, one condition after the other. It works only if the first does not change the second. For training it does.
CONSORT, the common list of what a trial must report, has an own extension for crossover trials (Dwan and others, 2019): order, pause, carry-over, and analysis in pairs.
D2.G23 compares two robots in pairs with the same idea.`,
  );
  await H.fig(s, A + 'E7_G9_pairs.png', 'Spread of the difference between sleeve and bare arm: with one setting for all it is nearly the same for two different people and for two arms of one person, with fitting it is smaller, and clearly smaller inside one person');
  H.formula(s, E + 'pair', '', 5.7, 5.65, 7.03, 0.78, { fs: 19 });
  src(s, 'Own calculation, 400 model people. Reporting: ' + cites('dwan2019') + '.', 5.7, 6.55, 7.03);

  // FIGURE E7_G9_order.png | E7/E7_deeper_pictures.py order
  s = D.deep(
    'E7.G9',
    'Text left',
    'Order, and what stays behind',
    [
      'A measurement is a sum: the person, the order, the sleeve, what is left over from before, and chance.',
      'Suppose the second half is 8 points harder, because people are tired. If the sleeve always comes first, it looks 8 points better than it is.',
      'Half and half: the order cancels.',
      'But if practice with the sleeve **stays** and also helps the bare arm afterwards, half and half is wrong, too.',
    ],
    `ORDER
4,000 invented studies with 24 people each; the value that we built in: ${f0(ev.mean, 1)} per cent, spread ${ev.sd.toFixed(1)}.
Always first: ${f0(ev.order['sleeve always first'].mean, 1)}. Half and half: ${f0(ev.order['half and half'].mean, 1)}. With carry-over of 5 points for those who start with the sleeve: ${f0(ev.order['half and half, carry-over'].mean, 1)}, which is half of the carry-over too little.
A pause between the halves removes tiredness. It does not remove learning.
One can look for carry-over: compare the two orders. But this test is weak, because it compares different people.
When you expect that something stays, use two separate groups.`,
  );
  await H.fig(s, A + 'E7_G9_order.png', 'Three bars with the average result of invented studies and a line at the true value: always first is too good, half and half is right, half and half with practice that stays is wrong in the other direction');
  H.formula(s, E + 'cross', '', 5.7, 5.5, 7.03, 0.8, { fs: 15 });
  src(s, 'Own calculation.', 5.7, 6.5, 7.03);

  s = D.deep(
    'E7.G9',
    'Title only',
    'How many people do we need?',
    null,
    `HOW MANY PEOPLE?
d-bar is the average difference, s the standard deviation of the differences, n the number of people, h the half width of the interval, t about 2.2 for 12 people and 1.96 for many.
Spread of our model people: ${ev.sd.toFixed(1)} points with one setting for all, ${N.groups.fitted.sd.toFixed(1)} with fitting.
The table gives the smallest n for which t x s / root(n) is not larger than h. t depends on n, so a program tries n = 2, 3, 4 ... (E7_deeper_numbers.py evidence).
Half the width costs about four times the people.
This is about exactness. To show an effect with a wanted safety one also chooses the risk of missing it (power), and needs more people.
In a real trial one plans with the smallest effect that would matter to the people (0.16 m/s in E7.5), not with the effect one hopes for, and adds people who will stop.
RATULS calculated 216 people with a complete result in each of its three groups, and took in 770.`,
  );
  gain(s, 'Here you can calculate the size of a test before you begin.');
  H.formula(s, E + 'ci', 'left: the interval; right: people for a half width h', 0.6, 1.75, 12.13, 1.05, { fs: 22, split: 7.2, size: 16 });
  D.table(
    s,
    [
      ['The interval should be', 'One setting for all', 'Fitted to each person'],
      ...['10', '5', '2.5'].map((h) => [`± ${h} points`, `${ev.need[h]} people`, `${ev.need_fitted[h]} people`]),
    ],
    { x: 0.6, y: 3.05, w: 12.13, colW: [4.4, 3.9, 3.83], fs: 19, rowH: 0.58 },
  );
  wide(s, 'Half the width needs about **four times** the people. A device that fits reduces the spread, and that is cheaper.', 5.6, 0.85, 18.5);
  src(s, 'Own calculation with the spread of the model people.', 0.6, 6.55);

  // FIGURE E7_G9_next.png | E7/E7_deeper_pictures.py next
  s = D.deep(
    'E7.G9',
    'Text left',
    'And the next person?',
    [
      'Here you see what a test can promise to one person: much less than to the average.',
      `From our second group we calculate a 95% interval for the **average** of all people like these: ${f0(ev.next.ci[0])}% to ${f0(ev.next.ci[1])}%. This one interval may miss it.`,
      `The **next single person** can expect something between ${f0(ev.next.pi[0])}% and ${ev.next.pi[1] > 0 ? '+' : ''}${f0(ev.next.pi[1])}%. This is the prediction interval.`,
      'With more people the first line shrinks towards a point. The second does not: people stay different.',
      'So offer a **trial at home**, and a way to give it back.',
    ],
    `THE NEXT PERSON
Group 3 of the exercise: average ${f0(ev.next.mean, 1)}, standard deviation ${ev.next.sd.toFixed(1)}, n = 12, t = 2.20.
The 95 per cent belong to the method, not to this one interval (E7.5). The average of 12,000 model people is ${f0(N.reference.mean, 0)} per cent, so here the interval misses it.
Average: s/sqrt(n). Next person: s x sqrt(1 + 1/n). For large n the first goes to zero, the second to s.
Both assume a bell curve. With twelve dots nobody can check this well.
In a review the same difference exists between "the average effect of all trials" and "what a new hospital can expect".
In practice doctors and engineers look for signs that tell in advance who will benefit. Such rules must be tested on new people, as every learned rule (D0).`,
  );
  await H.fig(s, A + 'E7_G9_next.png', 'Twelve dots with two intervals below them: a short one for the average and a long one, which crosses zero, for the next single person');
  H.formula(s, E + 'next', 'next person', 5.7, 5.5, 7.03, 0.85, { fs: 19, split: 4.6, size: 16 });
  src(s, 'Own runs in Webots, group 3; own calculation.', 5.7, 6.5, 7.03);

  // ──────────────── G10
  s = D.deep(
    'E7.G10',
    'Title only',
    'Four classes in Europe',
    null,
    `CLASSES IN THE EUROPEAN UNION
Regulation (EU) 2017/745, Article 51 and Annex VIII, text in force on 9 November 2026, read in December 2026.
The examples are our reading of the rules, not a decision. Rule 1: devices that do not enter the body are class I unless another rule applies. Rule 9: active therapeutic devices that exchange energy with the body are IIa, or IIb if this can be dangerous. Rule 13: other active devices are class I. Whether a driven exoskeleton is I or IIa is discussed case by case.
Class I: the maker declares it alone. Three kinds need a notified body for one part: sterile devices, devices with a measuring function, and surgical instruments that are used again.\nClass III, Rule 8: implants are IIb, and III for example when they are meant to touch the heart, the central circulation or the central nervous system.
A device does not get a class because of its motor, but because of its purpose and its risk.
The Commission proposed a revision of the regulation in December 2025 (procedure 2025/0404). The text of 9 November 2026 does not contain it.
No legal advice.`,
  );
  gain(s, 'Here you see how the risk of a device decides who has to check it.');
  D.table(
    s,
    [
      ['Class', 'Risk', 'Examples, our reading', 'Who checks'],
      ['I', 'low', 'walking frame, wheelchair without a motor', 'the maker declares it; a few kinds need more'],
      ['IIa', 'medium', 'many devices that give energy to the body', 'a notified body, too'],
      ['IIb', 'higher', 'the same, if the energy can be dangerous', 'a notified body, more documents'],
      ['III', 'highest', 'many implants in contact with the heart or the brain', 'a notified body, usually with studies on people'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [1.2, 1.5, 5.2, 4.23], fs: 17.5, rowH: 0.68 },
  );
  wide(s, 'Two questions decide: **what is it for**, and **what can it do to a body**?', 5.5, 0.8, 20);
  src(s, cites('eu2017mdr') + ', Art. 51, 52, 61 and Annex VIII, seen in December 2026. No legal advice.', 0.6, 6.45);

  s = D.deep(
    'E7.G10',
    'Title only',
    'Three places, one idea',
    null,
    `THREE PLACES
USA: 21 CFR 890.3480, "powered lower extremity exoskeleton", a device on prescription for weak or paralysed legs, for medical purposes; class II with special controls: tests of the materials, of electrical safety and battery, of the software, of strength and wear; clinical testing; a training programme; a label with warnings. FDA page on classes, 26 August 2026: about 1,700 kinds of devices in three classes.
Surgical robots in the USA: most came to the market by showing that they are equivalent to an earlier device. For certain operations that are often done in people with cancer the FDA writes that its clearances were based on 30 days of follow-up, and that no such device is authorised specifically for the prevention or treatment of cancer.
Türkiye: Tıbbi Cihaz Yönetmeliği, Resmî Gazete of 2 June 2021, number 31499, last changed on 17 August 2024. Same classes and the same article numbers as the European regulation.
Standards: IEC 80601-2-77 for robots in surgery, IEC 80601-2-78 for robots in rehabilitation. ISO 13482 for service robots (E3) leaves medical devices out.
Numbers and dates as seen in December 2026. No legal advice.`,
  );
  gain(s, 'Here you find where to look first in Europe, in the USA and in Türkiye.');
  D.table(
    s,
    [
      ['Place', 'Rule', 'Classes', 'What to know'],
      ['European Union', 'Regulation 2017/745', 'I, IIa, IIb, III', 'a revision was proposed in December 2025'],
      ['Türkiye', 'Tıbbi Cihaz Yönetmeliği, 2 June 2021', 'I, IIa, IIb, III', 'follows the European text'],
      ['USA', '21 CFR, authority: FDA', 'I, II, III', 'a driven leg exoskeleton on prescription: class II, special controls'],
    ],
    { x: 0.6, y: 1.8, w: 12.13, colW: [2.2, 4.1, 2.2, 3.63], fs: 17.5, rowH: 0.75 },
  );
  wide(s, 'The same device can have **another class** in another place. Ask before you design, not after.', 5.2, 0.85, 19);
  src(s, cites('eu2017mdr', 'tr2021device', 'cfr890exo', 'fda2026classes') + '. Standards: ' + cites('iec80601-2-77', 'iec80601-2-78') + '. Seen in December 2026.', 0.6, 6.35);

  s = D.deep(
    'E7.G10',
    'Title only',
    'Duties begin before the first sale and never end',
    null,
    `DUTIES
In the European regulation: risk management as a continuous process (Annex I), clinical evaluation (Article 61: clinical data from own studies, from the literature or from a device that is shown to be equivalent; if clinical data are not appropriate, tests without people alone can be enough, but the maker must justify this, and the rules of Article 61(4) for implants and class III stay, see 61(10)), clinical investigations with ethics review and consent (Articles 62 and following), surveillance after the sale (Article 83), reports of serious incidents (Article 87).
Harmonised standard for risk management: EN ISO 14971, listed by the Commission for this regulation (Decision (EU) 2022/757). We read the decision, not the standard. E3 has the same steps for machines.
For students: a study with classmates and a self-made sleeve is research with people. The Declaration of Helsinki (October 2024) asks for a plan, an independent committee and a free and informed agreement, also from healthy people.
Data that say something about the health of a person who can be recognised are health data and need special protection (E3).
No legal advice.`,
  );
  gain(s, 'Here you get the list of duties that a maker has during the whole life of a device.');
  H.rows(
    s,
    [
      ['Risk', 'List what can go wrong, make it less likely or less bad, tell the rest. Repeat with every change.', X.A],
      ['Evidence', 'Show with clinical data that it does what you say. Exceptions need a written reason.', X.S],
      ['Studies', 'Independent committee, informed and documented consent; a person may stop at any time without a reason.', X.S],
      ['Label', 'Purpose, limits, warnings, training, in the languages that the country asks for.', X.T],
      ['Watch', 'Collect problems after the sale. Report serious ones to the authority. Call devices back.', AMBER],
    ],
    0.6, 1.8, 12.13, 0.72, 0.1, 1.8, { f1: 19, f2: 17.5 },
  );
  src(s, cites('eu2017mdr', 'eu2022harmonised', 'wma2024helsinki') + ', seen in December 2026. No legal advice.', 0.6, 6.2);

  const out = path.join(__dirname, '../decks/E7_Does_It_Really_Help.pptx');
  await D.save(out);
  await dashes(out);
})();
