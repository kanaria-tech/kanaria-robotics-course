// Lecture C0 "Can you see it without a network?", one deck.   node C0/C0_deck.js   ->  decks/C0_Can_You_See_It_Without_a_Network.pptx
// Order: opening, C0.1 to C0.6, exercise, wrap-up, Go deeper (C0.G1 to C0.G11).
// Numbers: C0/C0_numbers.py, C0_methods.py, C0_network.py, C0_deeper.py. Pictures: see README.md in this folder.
const path = require('path');
const H = require('../lib/head.js')('C0', 'Can you see it without a network?', 0, 'C0_title_picture.jpg');
const { D, X, A, G, W, src, opener } = H;
const NET = require('./C0_network.json');
const AMB = 'B9770E'; // darker amber for text
const P = (n) => A + 'C0_' + n + '.png';
const M = (n) => G + 'C0_' + n + '.gif';
const OWN = 'Own measurement in the world of the exercise, programs in source/C0.';
const TEN = 'Ten shifts, 460 good and 180 bad biscuits. Programs in source/C0.';

// a number and its unit stay on one line
const nb = (t) => (typeof t === 'string' ? t.replace(/(\d(?:\*\*)?) (mm²|mm|cm|m|ms|s|pixels|pixel|biscuits|shifts|pictures|bar|of \d)/g, '$1\u00a0$2') : Array.isArray(t) ? t.map(nb) : t);
const _slide = D.slide,
  _txt = D.txt;
D.slide = (layout, title, body, notes) => _slide(layout, title, nb(body), notes);
D.txt = (s, t, o) => _txt(s, nb(t), o);

const key = (s, t, y = 5.85, h = 0.8, fs = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs, valign: 'middle' });
};
// a row of cards with a heading and a text: [[head, text, colour]]
const cards = (s, list, y, h, o = {}) => {
  const n = list.length,
    gap = 0.2,
    w = (12.13 - gap * (n - 1)) / n;
  list.forEach((r, i) => {
    const x = 0.6 + i * (w + gap);
    D.card(s, x, y, w, h, o.line ? { line: r[2], lw: 2 } : {});
    D.txt(s, r[0], { x: x + 0.25, y: y + 0.18, w: w - 0.5, h: 0.45, fontSize: o.f1 || 21, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: y + 0.75, w: w - 0.5, h: h - 0.9, fontSize: o.f2 || 17, paraSpaceAfter: 6 });
  });
};
// possible answers for "Predict first"
const choices = (s, list, y = 2.6, h = 0.8, step = 0.95) =>
  list.forEach((t, i) => {
    D.card(s, 0.6, y + i * step, 12.13, h);
    D.dot(s, 0.85, y + i * step + (h - 0.6) / 2, 0.6, X.A, 'ABCD'[i], { fs: 20 });
    D.txt(s, t, { x: 1.75, y: y + i * step, w: 10.7, h, fontSize: 19, valign: 'middle' });
  });
const open = async (no, title, lines, time, pic, alt, notes) => {
  const s = opener(no, title, lines, time, notes);
  await D.fit(s, P(pic), 7.5, 0.95, 5.3, 5.5, alt);
  return s;
};
// results of the network: the mean of wrong decisions of all trained networks
const wrong = (n, k) => NET[n].filter((r) => k in r).map((r) => (typeof r[k] === 'object' ? r[k].wrong : r[k]));
const mean = (n, k) => wrong(n, k).reduce((a, b) => a + b, 0) / wrong(n, k).length;
const m0 = (n, k) => Math.round(mean(n, k)).toLocaleString('en-US');

(async () => {
  let s;
  // ═════════════════════════════ OPENING
  D.section('Opening', '');

  D.slide(
    'Opening',
    [{ text: 'Can you see it without a network?', options: { fontSize: 38 } }],
    ['Introduction to Robotics, lecture C0'],
    `WELCOME (2 min)
The title picture is the whole lecture: a camera looks down on a belt, a program turns the picture into white and black, and a boxing glove waits for its order. The biscuit with the bite is under the camera. The burnt one gets the glove.
First question to the class: "How do you see that a biscuit is burnt?" Collect the words: dark, brown, black. Then: "And how do you explain this to somebody who knows only numbers?" This is the job of today.
Needed from before: the camera of A3 (what a pixel is), and the tables of numbers of A0. Whoever knows D0 can compare: there a network learned such a rule from examples. Here a person writes the rule.

200 MINUTES (four hours of 50 min; the minutes stand in the notes of each slide)
Hour 1, 45 min: opening 8, C0.1 24, first part of C0.2 13 (up to the automatic threshold that always answers).
Hour 2, 44 min: rest of C0.2 14, C0.3 23, first slides of C0.4 7 (up to the middle).
Hour 3, 46 min: rest of C0.4 22, first part of C0.5 24 (up to the price of the mistakes).
Hour 4, 47 min: rest of C0.5 5, C0.6 24, start of the exercise 8, end 10.
The exercise is homework or a laboratory lesson. The slides with its results (8 min) open the next lesson.

TWO LAYERS
The main slides are for everybody. The violet slides at the end (Go deeper, C0.G1 to C0.G11) are for readers who want formulas, proofs and the original papers. The main slides never need them.

90 MINUTES
Opening 5. C0.1 13: table, histogram, the hidden biscuit, the sun. C0.2 17: threshold, three thresholds, automatic, colour. C0.3 11: shrink, grow, things. C0.4 14: numbers, middle, rubber band, votes. C0.5 15: millimetres, two mistakes, cost. C0.6 15: the bet, the wish, both together, safety.`,
  );

  s = D.slide(
    'Title only',
    'Six questions for today',
    null,
    `ROADMAP (1 min)
Read only the six questions aloud. They follow the picture through the program: numbers, white and black, clean, measure, decide. The last one asks when all this is not enough.
Each of the first five steps is one function in the program of the exercise. The whole program has about 30 lines that matter.`,
  );
  H.roadmap(
    s,
    [
      ['C0.1', 'What does the program get from the camera?', 'A table of numbers, and the light that makes them', '24 min', X.S],
      ['C0.2', 'Which pixels belong to the biscuit?', 'One comparison for each pixel: the threshold', '27 min', X.S],
      ['C0.3', 'How do we clean the picture?', 'Noise, dots, gaps, crumbs', '23 min', X.OK],
      ['C0.4', 'Which thing is it, and how does it lie?', 'Middle, direction, shape, and points that vote', '29 min', X.T],
      ['C0.5', 'How large is it, and where is the limit?', 'Millimetres, two kinds of mistakes, and their price', '29 min', AMB],
      ['C0.6', 'When do you need a network?', 'Rules and a small network, on the same pictures', '24 min', X.A],
    ],
    12.13,
    0.84,
    0.91,
    1.3,
  );

  s = D.slide(
    'Text left',
    'The job: a boxing glove that can see',
    [
      'Biscuits travel on a blue belt. A camera looks down. For each picture the program says one word: **tray** or **glove**.',
      'In one shift 60 places pass by: **46 good** biscuits and **18 bad** ones. Two that grew together are good, too.',
      'There is no network in this program. A person writes every rule and can read it.',
      'All of this is invented. The kind of job is real: a camera at a belt checks parts.',
    ],
    `THE JOB (2 min)
The whole lecture and the exercise use this one small world, so every number can be repeated.
Count with the class: 38 single good ones, 4 pairs (8 biscuits), 6 burnt, 6 broken, 6 with a bite. 38 + 4 + 18 = 60 places on the belt. 38 + 8 = 46 good biscuits.
Crumbs lie beside about two of three biscuits. They will make trouble soon.
In the photo a program with better values is at work, not the delivered one. Red plates mark its mistakes: biscuits with a bite in the tray. Do not tell the results of the exercise yet.
A real machine would use a small push of air or a flap. The glove is slower and better to see.
History: a vision system called Consight sorted castings from a moving belt at a foundry of General Motors in Canada (described in 1982). It fed three robots and knew up to six kinds of castings. There was no neural network in it.
SAFETY, to be said once here and again in C0.6: nobody reaches into a running belt, and nobody tries out what the camera does with a hand. This camera decides about biscuits. It protects no hand.`,
  );
  await H.fig(s, P('opening_job'), 'The world of the exercise: a camera above a blue belt with biscuits, a red boxing glove, a tray and a bin; below, the five kinds: 38 good, 4 pairs, 6 burnt, 6 broken, 6 with a bite', {
    key: 'Good ones in the bin are waste. **Bad ones in the tray are complaints.**',
    src: `A real case: ${D.cite('baumann1982')}`,
  });

  s = D.slide(
    'Text left',
    'One biscuit, five steps',
    [
      '**1** Light becomes numbers, one table for each picture.',
      '**2** Each pixel becomes white or black.',
      '**3** The program cleans up: crumbs do not count.',
      '**4** It measures what is left: area, middle, shape.',
      '**5** A few comparisons decide: tray or glove.',
      'Each step throws something away. In the end 12,288 pixels have become **one word**.',
    ],
    `FIVE STEPS (2 min)
Let the animation run twice. It is a real picture of the exercise: shift 1, the first biscuit with a bite. All masks and numbers come from the program.
12,288 = 128 x 96 pixels, with three numbers each: 36,864 numbers go in.
Such a chain has a name: image processing pipeline. Its strength: you can look at the picture after every step. If something goes wrong, you see where.
Its weakness: a mistake in step 2 cannot be repaired in step 4. What is black stays black.
Ask: "Which step would you like to do yourself, by hand?" Most people say step 2. It is the hardest one.`,
  );
  await H.fig(s, M('opening_steps'), 'Animation: the camera picture of a biscuit with a bite becomes white and black, then the crumbs disappear, a rubber band and the middle are drawn, and the boxing glove comes', {
    key: 'After every step there is a picture. **So you can see where it goes wrong.**',
    src: OWN,
  });

  D.courseMap(
    'C0',
    `COURSE MAP (1 min)
From before: the camera as a sensor (A3), tables of numbers (A0), and a first network that reads 16 pixels (D0).
After it: C3 lets networks find and mask things in pictures of whole rooms. D1 turns a middle in the picture into a place for the hand. D4 asks how fast all this must be.
C0 stands before C3 on purpose. Whoever has seen what a threshold can do knows better what a network is for.`,
  );

  // ═════════════════════════════ C0.1
  D.section('C0.1  Numbers from the camera', 'C0.1');
  s = await open(
    'C0.1',
    'What does the program get from the camera?',
    ['You see a face. The program gets a table with numbers.'],
    'About 24 minutes',
    'topic1_opener',
    'A biscuit under a magnifying glass: on the left coloured pixels, on the right a table with the brightness of each pixel',
    `TOPIC C0.1 (1 min)
On the right side every third pixel is shown with its brightness. Ask the class to find an eye of the face in the numbers: it is where 69, 78 and 73 stand between numbers above 130.
The belt has numbers around 69, too. This will become the main problem of the lecture. Do not say it yet.`,
  );

  s = D.slide(
    'Text left',
    'A picture is a table of numbers',
    [
      'The camera divides the picture into small squares, the **pixels**. Ours has 128 in a row and 96 rows.',
      'Each pixel has a **brightness**: 0 is black, 255 is as bright as the camera can say.',
      'Why 255? One number gets 8 bits, and 8 bits can count from 0 to 255.',
      'The program has never seen a biscuit. It can only **compare numbers**.',
    ],
    `TABLE (2 min)
The table on the right is a real piece of the picture, 11 x 11 pixels around one eye.
Phone cameras have about 4,000 pixels in a row. We use few pixels on purpose: you can count them, and the program needs only simple Python. The recipe is the same.
8 bits: 2 x 2 x ... eight times = 256 different numbers, from 0 to 255. Good industrial cameras can send 10 or 12 bits: 0 to 1,023 or 0 to 4,095.
In which order do the rows come? From the top. Row 0 is the highest one. A picture has its zero at the top left, and y grows downwards.`,
  );
  await H.fig(s, P('topic1_table'), 'The camera picture of a biscuit; one eye is marked and shown as a table of 11 times 11 numbers: about 140 for the biscuit, 54 to 70 inside the eye', {
    key: 'Cover the left picture. **Could you find the eye in the numbers?** The program must.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'A colour camera sends three numbers for each pixel',
    [
      'How much **red**, how much **green**, how much **blue**: together RGB.',
      'If you need one number, take the mean of the three. We call it the **brightness**.',
      'The belt is blue: 103 is the largest of its numbers.',
      'The burnt biscuit is brown: 83 red, only 48 blue.',
      'Look at the last line. **142 is far from the others. 69 and 65 are not.**',
    ],
    `THREE NUMBERS (3 min)
These are the colours of our world in the morning, measured in the exercise: middle values over many pixels.
Other programs use other weights for the brightness, for example more green, because our eyes are most sensitive to green. The plain mean is good enough here and easy to check by hand.
Ask for (43 + 61 + 103) / 3 = 69 and (83 + 65 + 48) / 3 = 65. All numbers in the picture are rounded middle values. For a single pixel the program of the exercise drops the part behind the point: 141.7 becomes 141.
Black is not black: the burnt biscuit still sends back light. And the dark blue belt is nearly as dark as the burnt biscuit.`,
  );
  await H.fig(s, P('topic1_rgb'), 'Three cards: belt 43, 61, 103, brightness 69; good biscuit 183, 150, 92, brightness 142; burnt biscuit 83, 65, 48, brightness 65', {
    key: 'From three numbers to one: **something is lost.** Here it is the colour.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Count the pixels: the histogram',
    [
      'Take all 12,288 pixels. How many have the brightness 69? How many have 70? Draw one bar for each group.',
      'This chart is called a **histogram**. It forgets where the pixels are and shows only **which numbers** there are.',
      'Many dark pixels of the belt make a high hill on the left.',
      'The pixels of the biscuit make a small hill on the right.',
    ],
    `HISTOGRAM (3 min)
Let the animation run. The orange line reads the picture row by row. The second hill begins to grow when the line reaches the biscuit.
Each bar counts three neighbouring numbers. The hill of the belt is cut off at 600; it goes on to more than 2,500.
The biscuit covers about 1,230 pixels, one tenth of the picture.
Between the hills there is a valley, and it is nearly empty: a few pixels at the rim are half belt, half biscuit. The small bars around 65 also contain the eyes and the mouth. Nobody can see this in the histogram.`,
  );
  await H.fig(s, M('topic1_fill'), 'Animation: row by row the picture is counted, and a histogram grows with a high hill near 69 for the belt and a small one near 138 for the biscuit', {
    key: 'Two hills with a valley between them: **the program has a chance.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: a burnt biscuit comes',
    null,
    `PREDICT (2 min)
Give half a minute alone, then hands. Most people vote for B: burnt is the darkest thing in the picture.
Remind them of the last line of the slide with the three colours, but only if nobody finds it.`,
  );
  D.txt(s, ['The next biscuit is burnt. You see it at once: it is nearly black.', 'What will the **histogram of the brightness** look like?'], { x: 0.6, y: 1.35, w: 12.13, h: 1.1, fontSize: 21, valign: 'middle' });
  choices(s, ['Two hills: the belt on the left, the biscuit on the right', 'Two hills: the biscuit on the left, the belt on the right', 'One hill', 'Three hills']);

  s = D.slide(
    'Text left',
    'The burnt biscuit hides in the numbers',
    [
      '**One hill.** The burnt biscuit has a brightness of 65, the belt of 69.',
      'All numbers of the camera jump up and down a little, and the two groups lie on top of each other.',
      'Your eye uses the **colour**: brown on blue. The lower picture shows only the brightness. There, you have to search, too.',
      'So no threshold for the brightness can part its pixels from the belt.',
    ],
    `RESULT (2 min)
Compare with the votes.
In the lower picture you still find the biscuit, because of its dark rim and its face. The numbers along the rim are a little lower. But no single comparison "darker than ..." takes out the biscuit and leaves the belt.
Do not solve the problem here. C0.2 does it with the colour.
One hill does not mean that nothing can be done. A histogram forgets where the pixels are. Neighbours together, a rim or a pattern can still show the thing. It means: ONE comparison of the brightness for each pixel is not enough. Brightness alone can do more: a program can count the pixels above 100. Burnt places have 0 to 80 of them, all others at least 652 (600 pictures). But this works only if it knows that a biscuit lies on every place.
The hill of all pixels is cut off at 2,500.`,
  );
  await H.fig(s, P('topic1_hidden'), 'Left: a burnt biscuit in colour and as brightness only, where it nearly disappears. Right: a histogram with one hill near 69; the pixels of the biscuit lie inside it', {
    key: 'What **you** see easily can be missing in the numbers. Look at the numbers first.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Too short: dark. Too long: white',
    [
      'The camera collects light for a short time, the **exposure**. Ours needs 4 ms, four thousandths of a second.',
      '**1 ms:** all numbers are small. The two hills move together, and noise becomes important (C0.3).',
      '**16 ms:** belt and biscuit are both near 255.',
      'Twice the time means twice the numbers, until a pixel is **full**.',
    ],
    `EXPOSURE (2 min)
All three pictures show the same biscuit.
Twice the time, twice the light, twice the number: this holds for our camera and for the raw numbers of most sensors. Cameras in phones bend the curve and choose the exposure by themselves in every picture. This is nice for photos and bad for measuring: a threshold that worked a second ago does not work now. In a factory the exposure is fixed.
Why not always take a long exposure and little light? The belt moves (C0.G9): at 0.4 m/s a biscuit travels 1.6 mm in 4 ms. In our world the belt stops for each picture.`,
  );
  await H.fig(s, P('topic1_exposure'), 'The same biscuit with 1, 4 and 16 milliseconds, and its three histograms: squeezed together at the left, two clear hills, pushed against 255', {
    key: 'A fixed exposure and fixed light: **then a number means the same tomorrow.**',
    src: OWN,
  });
  D.deeper(s, 'C0.G9', 'Light, lens and time');

  s = D.slide(
    'Text left',
    'A full pixel tells nothing',
    [
      'A pixel cannot say more than 255. With 16 ms the biscuit should send 732, 600 and 368. The camera says 255, 255, 255: **white**.',
      'With 8 ms red and green are full already, and the brown has become yellow.',
      'The difference between red and blue shrinks from 91 to 0. **No program can calculate it back.**',
      'So check first: how many pixels are at 255?',
    ],
    `FULL (2 min)
The word in books is saturation or clipping: the pixel is full, like a glass of water. In C0.2 the word saturation has another meaning (how strong a colour is).
Calculate: 183 x 4 = 732.
Colours change before the picture is completely white, because the three numbers become full one after the other.
A practical habit: choose the exposure so that the brightest thing you care about has about 200, and a white sheet of paper stays below 255.
The other end is bad, too: at 0 everything is lost in the same way.`,
  );
  await H.fig(s, P('topic1_full'), 'Bars for red, green and blue of a biscuit at 4, 8 and 16 milliseconds; everything above 255 is cut off, and red minus blue falls from 91 to 71 to 0', {
    key: 'Too dark can partly be repaired. **Full is lost for ever.**',
    src: 'Calculated from the measured colour of a good biscuit at 4 ms.',
  });

  s = D.slide(
    'Text left',
    'In the afternoon the sun comes in',
    [
      'A patch of sunlight wanders over the belt.',
      'The belt in the sun has a brightness of **137**, a burnt biscuit in the sun **138**, a good one in the shade **142**.',
      'So the number 140 can mean three different things. Which one, only the **place** tells.',
      'The program worked well all morning. Nobody has changed a line, and now it is wrong.',
    ],
    `THE SUN (2 min)
A real story in many factories: a system is set up in winter, and in March the sun reaches the belt for the first time at four in the afternoon.
The photo is from our world, the numbers are the middle values of many pixels.
Ask: "What would you do?" Collect answers and keep them: a better threshold, another number, curtains, a roof. The next slide has the answer of people who do this for a living.
A cloud, a white shirt of somebody walking by, a new lamp in the hall: all of them change the numbers.`,
  );
  await H.fig(s, P('topic1_sun'), 'A photo of the belt, half in the sun, and bars of brightness: belt in the shade 69, burnt 65, belt in the sun 137, burnt in the sun 138, good in the shade 142, good in the sun 216', {
    key: 'The numbers show the **light and the thing** together. They never come apart by themselves.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Half of the program is the light',
    null,
    `LIGHT (2 min)
In a well-made inspection station the picture is easy before the program begins. Money for a lamp and a piece of sheet metal is well spent.
The hood: the exercise has one. With it, our world in the afternoon gives the same result as in the morning, biscuit by biscuit.
The strong lamp: if your lamp is much stronger than the sun, the sun hardly counts. A flash together with a very short exposure does this best (C0.G9).
From below: only outlines are left, black on white. Perfect for holes, screws and threads. The colour is gone, so our burnt biscuit would look like a good one.
From the side: a flat surface stays dark or even, and scratches, printed letters and bumps throw small shadows (C0.G11).
Not on the slide: filters for one colour of light, and polarising filters against reflections on metal and foil.`,
  );
  await D.fit(s, P('topic1_lights'), 0.6, 1.35, 12.13, 3.65, 'Four arrangements: a hood over the camera, strong lamps from above, light from below, light from the side');
  key(s, 'A piece of sheet metal can be worth more than a hundred lines of code. **Change the light first, then the program.**', 5.3, 0.95, 21);
  src(s, `More on light and lenses for inspection: ${D.cite('steger2018')}`, 0.6, 6.45);

  s = D.slide(
    'Title only',
    'Look at the picture before you write the program',
    null,
    `CHECKLIST (3 min)
This is the slide that saves the most time later.
Do it with the class for another job: a camera above a box with screws. What is the thing, what is the ground? Metal shines: some pixels are full.
"The worst day": ask who will be in the hall on that day, which season, which lamp is broken. Take pictures on such a day before you write the first line. In D0.6 we saw the same thing with examples: tomorrow does not look like today.
In the exercise the panel shows the histogram of the last picture during the whole run.`,
  );
  H.rows(
    s,
    [
      ['Take twenty pictures', 'Good things, bad things, and an empty belt. Keep them', X.S],
      ['Look at the numbers', 'Which numbers has the thing, which has the ground? Draw the histogram', X.S],
      ['Look for full pixels', 'Is 255 or 0 in the thing? Then change the light or the exposure', AMB],
      ['Find the best number', 'Brightness, or a difference of colours: where do the two hills lie apart?', X.T],
      ['Ask for the worst day', 'Sun, night, dust on the lens, a new belt. Take pictures then, too', X.A],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    3.5,
    { f1: 19, f2: 18 },
  );
  key(s, 'If no number parts the hills, one threshold cannot do the job. **Go back to the light first.**', 6.12, 0.58, 19);

  // ═════════════════════════════ C0.2
  D.section('C0.2  White or black', 'C0.2');
  s = await open(
    'C0.2',
    'Which pixels belong to the biscuit?',
    ['One comparison for each pixel. It sounds too simple, and it does half of the job.'],
    'About 27 minutes',
    'topic2_opener',
    'A biscuit with a bite: the left half as the camera shows it, the right half in white and black',
    `TOPIC C0.2 (1 min)
Left: the camera. Right: after one comparison. Ask what is missing on the right side: the mouth is black, like the belt.`,
  );

  s = D.slide(
    'Text left',
    'One comparison for each pixel',
    [
      'Choose a number, the **threshold**. Pixels above it become white, all others black.',
      'White means: “I belong to the thing.”',
      'In the program it is one line:',
      '**white = value > threshold**',
      'Watch the line move from left to right. At first everything is white, then the belt falls away, in the end the biscuit does, too.',
    ],
    `THRESHOLD (2 min)
Let the animation run twice. The line in the histogram and the picture on the left belong together: white bars are white pixels.
Between 85 and 105 nothing much changes. This is the valley between the two hills. A threshold in a wide valley forgives small changes of the light.
Outside the valley every step costs pixels.
Books call the result a binary image or a mask. "Mask" comes back in C3.5, where a network makes such pictures.`,
  );
  await H.fig(s, M('topic2_threshold'), 'Animation: a threshold moves through the histogram from 45 to 160 and back to 100, and the black and white picture changes with it', {
    key: 'A good threshold lies **in the valley**, far from both hills.',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: 60, 100 or 140?',
    null,
    `PREDICT (2 min)
The belt has about 69, the good biscuit about 142. All numbers jump by a few steps.
Let them draw the three pictures on paper: black square, white shape. This takes one minute and shows at once who has understood the threshold.
Then ask for the mm²: a round biscuit of 60 mm has 2,827 mm² (3.14 x 30 x 30).`,
  );
  D.txt(s, 'The belt has a brightness of about **69**, a good biscuit of about **142**. The program takes the largest white thing and measures its area. The true area is 2,776 mm².', { x: 0.6, y: 1.35, w: 12.13, h: 1.0, fontSize: 21, valign: 'middle' });
  D.table(
    s,
    [
      ['Threshold', 'Draw the white and black picture', 'Area of the largest thing: right, too small, too large?'],
      ['60', '', ''],
      ['100', '', ''],
      ['140', '', ''],
    ],
    { x: 0.6, y: 2.65, w: 12.13, colW: [1.9, 4.6, 5.63], fs: 19, rowH: 0.8 },
  );

  s = D.slide(
    'Text left',
    'Too low, about right, too high',
    [
      '**60:** nearly every pixel is above it. The program finds one huge thing: the belt.',
      '**100:** one biscuit. But eyes, mouth and the dark rim are missing, so the area is **155 mm² too small**.',
      '**140:** most pixels of this biscuit are not above 140. It falls into 32 pieces.',
      'Even a good threshold gives a white thing that is **not exactly** the biscuit.',
    ],
    `RESULT (3 min)
Compare with the drawings.
60: the black dots are pixels of the belt that happened to be a little darker.
100: 2,621 instead of 2,776 mm². The missing part has two reasons: the face, and the rim, where a pixel is half biscuit and half belt or where the edge of the biscuit is baked darker. The next topics come back to both.
140: this biscuit is a little darker than most (mean 129 with rim and face), and only 190 of its 1,236 pixels are above 140. So 85% of it disappears.
Ask: "Would the program see the mistake at 60?" Only if it knows that no biscuit is 27,405 mm² large. A simple check of the result finds many wrong thresholds.`,
  );
  await H.fig(s, P('topic2_three'), 'Three black and white pictures of the same biscuit: above 60 all white, 27,405 mm²; above 100 one biscuit, 2,621 mm²; above 140 many pieces, the largest 104 mm²', {
    key: 'Check the answer, too: **a biscuit of 27,405 mm² cannot be right.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Let the program choose the threshold',
    [
      'It tries all thresholds. Each one divides the pixels into two groups: below and above.',
      'It keeps the one that **parts the two groups best**: their means lie far apart, and both groups are large enough.',
      'Here it takes 98. For 380 good biscuits it took 95 to 109.',
      'This is the method of **Otsu** (1979). It needs no examples, only the histogram.',
    ],
    `AUTOMATIC (3 min)
Lower chart: the value that Otsu's method makes as large as possible: share of the dark group x share of the bright group x (difference of the two means) squared. The largest value is set to 1 here.
The curve is flat between 85 and 110. That is the valley again: many thresholds are nearly equally good.
If the lamp gets 20% weaker, all numbers shrink, and the automatic threshold goes with them. A fixed 100 does not.
Works well: two hills, one lamp, the thing not too small. If the thing covers less than about 0.2% of the picture, the small hill has no weight any more (C0.G2).
Nobuyuki Otsu published it in 1979. OpenCV and most other image programs have it built in.`,
  );
  await H.fig(s, P('topic2_otsu'), 'Above: the histogram with two hills and a line at 98. Below: a curve that says how well each threshold parts the two groups, with its highest point at 98', {
    key: 'It follows the light. **But only if there are two hills.**',
    src: `${OWN} Method: ${D.cite('otsu1979')}`,
  });
  D.deeper(s, 'C0.G2', 'The automatic threshold');

  s = D.slide(
    'Text left',
    'It gives an answer even when there is none',
    [
      'A burnt biscuit comes: one hill. The program still looks for the best threshold, and it **always finds one**: here 67.',
      '67 lies in the middle of the hill of the belt. So 61% of all pixels become white, by chance.',
      'Nothing in the program says “I do not know”.',
      'You must ask: Are the two groups really far apart? If not, the answer is **“not sure”**: to a person, or into the bin.',
    ],
    `NO ANSWER (2 min)
Many methods in this lecture and in the whole course behave like this: they give the best answer they can, also to a senseless question. The network of D0 does it, too.
An empty belt is the same case.
A cure in one line: if the two means differ by less than, say, 30, the answer is "not sure". Here the means are about 6 apart, with a good biscuit about 63. In our ten shifts this catches 56 of the 60 burnt ones, and no other biscuit.
"Not sure" is an answer of its own: the biscuit goes to a person or into the bin. It must never end like "the place is empty", because our program lets an empty place pass, and then the burnt biscuits would land in the tray.
A second question helps, too: is the area possible for a biscuit?
Ask: "Where else have you met an answer to a senseless question?" A navigation program without a signal, a scale with nothing on it.`,
  );
  await H.fig(s, P('topic2_nothing'), 'A burnt biscuit on the belt, and beside it the result of the automatic threshold: a snow of white and black dots in which the face can only be guessed', {
    key: 'The best of all bad answers is still a bad answer. **Always check it.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Compare another number: red minus blue',
    [
      'Brightness fails for the burnt biscuit. So give the threshold a better number.',
      '**Red minus blue** is −60 for the blue belt, 35 for the burnt biscuit and 91 for a good one.',
      'Now there are three hills, and the belt lies alone. The threshold can be **0**: “more red than blue”.',
      'The step stays the same: one comparison. Only the number is another one.',
    ],
    `COLOUR DIFFERENCE (3 min)
This is the main trick of the lecture: do not search for a better threshold, search for a better number.
Numbers: 43 - 103 = -60. 83 - 48 = 35 (rounded middle values). 183 - 92 = 91.
The price: a difference has more noise than a mean (standard deviation 8.5 against 3.5 in our camera), because two noisy numbers are subtracted instead of three averaged. Here the hills lie so far apart that it does not matter.
The belt is blue because we made it so. In real factories blue belts are popular for food: hardly any food is blue. So the choice of the belt is a part of the program, too.
Finding the burnt biscuit is not the same as throwing it away. For that the program needs a second rule: "a good one is brighter than 100".`,
  );
  await H.fig(s, P('topic2_colour'), 'Red minus blue as pictures of a good and a burnt biscuit, and a histogram with three separate hills: belt near minus 60, burnt near 35, good near 91, threshold at 0', {
    key: 'If no threshold works, **look for a better number, not for a better threshold.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'Which colour, how strong, how bright?',
    [
      'The same three numbers can be written in another way:',
      '**hue**: which colour, an angle on the wheel',
      '**saturation**: how strong, from grey to pure',
      '**value**: how bright, the largest of the three',
      'Good and burnt have nearly the same hue. They differ in value.',
      'Belt and biscuit lie on opposite sides of the wheel. In the sun the hue stays, saturation and value change.',
    ],
    `HSV (2 min)
Alvy Ray Smith described this way of writing colours in 1978 for programs that draw. It is called HSV.
It is useful for rules like "find everything that is orange": a range for the hue, a lowest saturation, a lowest value.
Traps:
- Red lies at 0° and at 360°. A range for red has two parts.
- A grey or very dark thing has no reliable hue. A few steps of noise turn it anywhere (C0.G8).
- In OpenCV the hue of 8-bit pictures goes from 0 to 179, half of the angle, and saturation and value go to 255.
Values here: belt 222°, 58%, 40%. Belt in the sun 216°, 34%, 65%. Good 38°, 50%, 72%. Burnt 30°, 42%, 32%.`,
  );
  await H.fig(s, P('topic2_hsv'), 'A colour wheel with four points: belt and belt in the sun on the blue side, good and burnt biscuit close together on the orange side; a table with hue, saturation and value', {
    key: 'Hue parts belt and biscuit. **Value parts good and burnt.**',
    src: `The idea: ${D.cite('smith1978')}. Colours: own measurement.`,
  });
  D.deeper(s, 'C0.G8', 'The colour formulas');

  s = D.slide(
    'Text left',
    'The sun again: brightness fails, colour works',
    [
      'Half of the belt is in the sun, half in the shade.',
      '**Brightness:** the sunny belt is above 100. Belt and biscuit become one thing of 14,638 mm².',
      'The automatic threshold does not help either: one limit for the brightness cannot fit two kinds of light.',
      '**Red minus blue:** a sunny blue belt is still more blue than red. The biscuit is measured with an error of 2 mm².',
    ],
    `SUN (2 min)
The table below the pictures: all 64 biscuits of shift 1 in the afternoon. Both lines have the same other rules: crumbs below 100 mm² do not count, a good one has at least 2,500 mm² and at least brightness 100. Only the number for each pixel is different.
With brightness 14 good ones are thrown away and 17 of 18 bad ones pass. Why do so many pass? The sunny patch makes everything large and bright, and the rules ask only for "large enough" and "bright enough".
With red minus blue, no good one is thrown away in this shift, and 6 bad ones pass, all of them with a bite. In other shifts burnt ones pass, too: a burnt biscuit in the sun is as bright as a good one in the shade. So one fixed limit for the brightness fails (28 of 60 burnt ones pass in ten shifts). There are two ways out: the hood (experiment 7), or comparing the biscuit with the belt beside it. We tried the second way: brightness of the biscuit divided by the brightness of the belt in the same columns of the picture. Burnt ones reach at most 1.1, all others at least 1.4. With a limit of 1.25 no burnt one passed and no good one was lost, also in 30 new shifts.
The belt in the sun: 110 - 167 = -57, nearly the same as in the shade. Strong light multiplies all three numbers and adds the colour of the lamp. The sign of the difference survives.`,
  );
  await H.fig(s, P('topic2_sun'), 'A biscuit half in the sun; with brightness above 100 the sunny belt and the biscuit are one white area; with red minus blue only the biscuit is white. In one shift: 14 thrown and 17 passed against 0 and 6', {
    key: 'A good number changes little when the light changes.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'A threshold for each neighbourhood',
    [
      'Compare each pixel with the **mean of its neighbours** instead of one fixed number.',
      'For thin things this is excellent: the scale of a gauge, letters on a page, a crack. Half of the gauge lies in the shade, and all lines are found.',
      'Large things get holes: inside the biscuit every neighbour is bright, too.',
      'The neighbourhood must be **larger than the thing**.',
    ],
    `ADAPTIVE THRESHOLD (2 min)
Upper row: a gauge that we drew with a program, a shadow falls over its right half. Lower row: a biscuit in our sun.
Here: a window of 21 x 21 pixels. A pixel is white if it is brighter than the mean minus 14 (gauge) or plus 9 (biscuit).
At the edge of the shadow the method makes a thick wrong line: there the mean jumps, too. In flat regions with nothing in them it finds noise. This is why one adds or subtracts a number.
Measured for biscuits in the sun, always with the mean plus 9 as in the picture: with windows of 15, 21, 31 and 61 pixels, 5.7, 6.3, 7.4 and 10.6% of all pixels differ from the mask of red minus blue, which we took as the reference. With one threshold of 100 it is 40%. The same 114 pictures of three afternoons. A larger window fills the holes in the biscuit better, but the wrong line along the edge of the sun becomes wider.
Bradley and Roth (2007) show how the mean of a window can be calculated with four look-ups in a table of sums, however large the window is. They also say that the middle of a thing that is larger than the window becomes ground.`,
  );
  await H.fig(s, P('topic2_local'), 'A gauge half in the shade and a biscuit half in the sun, each with one threshold and with a threshold from the neighbourhood; the lines of the gauge survive, the biscuit gets holes', {
    key: 'Good for **thin** things on uneven light, bad for large ones.',
    src: `Gauge: own drawing. Method: ${D.cite('bradley2007')}`,
  });

  s = D.slide(
    'Text left',
    'Take the empty belt away',
    [
      'Store one picture of the **empty** belt. Subtract it from each new picture.',
      'What is left has changed: that must be the biscuit, **whatever colour it has**.',
      'In the morning this finds even the burnt one.',
      'In the afternoon the light has changed as well. Now the sunny part of the belt counts as a thing, too.',
    ],
    `DIFFERENCE (2 min)
The camera and the ground must not move. A robot that drives cannot use this method. A camera above a table or in a corridor can.
Rule in the picture: largest change of the three colours above 25, then the median of nine neighbours (C0.3).
Our reference is the mask of red minus blue. For the same 114 good biscuits, 0.04% of all pixels differ from it in the morning and 40% in the sun. For the burnt ones we counted something else: in 18 morning pictures the method finds 99.8% of the pixels of that mask (biscuit and crumbs).
Real programs renew the stored picture all the time, slowly, so that they follow the daylight. Then a cup that somebody forgot becomes a part of the table after an hour.
Two pictures one after the other instead of a stored one: that shows what moves.`,
  );
  await H.fig(s, P('topic2_difference'), 'Camera picture minus stored empty belt gives the change: in the morning exactly the burnt biscuit, in the afternoon the sunny half of the belt as well', {
    key: 'It finds every change. **Light is a change, too.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Which threshold for which job?',
    null,
    `OVERVIEW (3 min)
Cover the third column and ask for the weakness of each method.
Start at the top. Take the next line only if the one above fails. Many jobs in real factories are done with the first line and good light.
For the class: which line for a black screw on white paper? (The first or the second.) For the letters of a receipt with a shadow on it? (Neighbourhood.) For a red ball in a room? (Colour, and be careful with the red T-shirt.)`,
  );
  D.table(
    s,
    [
      ['Method', 'Good for', 'Fails when'],
      ['One fixed threshold', 'fixed lamp, fixed exposure, clear valley', 'the light changes'],
      ['Automatic threshold', 'the lamp gets weaker, two clear hills', 'there is only one hill, or two kinds of light'],
      ['Another number: a colour difference', 'things and ground of different colours', 'grey or metal things, coloured light'],
      ['A threshold for each neighbourhood', 'thin lines, letters, scales', 'things are larger than the neighbourhood'],
      ['Difference to the empty place', 'fixed camera, unknown things', 'the camera moves, or the light changes'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 4.2, 3.93], fs: 18, rowH: 0.68 },
  );
  key(s, 'Try them from top to bottom, and stop as soon as one works **on your worst day**.', 5.75, 0.75, 20);

  // ═════════════════════════════ C0.3
  D.section('C0.3  Cleaning', 'C0.3');
  s = await open(
    'C0.3',
    'How do we clean the picture?',
    ['Dots, holes and crumbs: small things that are not the thing.'],
    'About 23 minutes',
    'topic3_opener',
    'A brush sweeps white dots away from a black and white biscuit face',
    `TOPIC C0.3 (1 min)
The brush is a good picture for this topic: it takes away what is small. Too large a brush takes away the eyes, too.`,
  );

  s = D.slide(
    'Text left',
    'The same belt twice: the numbers differ',
    [
      'Take two pictures and move nothing. The numbers still differ. This is **noise**.',
      'Light arrives in small portions, and the electronics add their own small errors.',
      'In our camera two of three pixels lie within **3.5 steps** of their mean, the others further away.',
      'With little light the noise stays and the signal shrinks. Then single pixels jump over the threshold: **dots**.',
    ],
    `NOISE (2 min)
The standard deviation (A0.5) of the brightness is 3.5 here. If the noise forms the usual bell curve, 68 of 100 values lie within one standard deviation.
Our noise is made by the program: 6 steps for each colour, the same for bright and dark pixels. The mean of three colours has 6 / √3 = 3.5. In a real camera the part that comes from the light grows with the brightness. The standard EMVA 1288 says how camera makers measure it.
Lower box: exposure 1 ms instead of 4. Red minus blue of the belt is then -15 instead of -60, with a noise of 8.5. The threshold 0 is less than two standard deviations away, and 3.6% of the pixels of the belt jump over it: 376 white pixels in a picture on average (20 pictures, 322 to 412).`,
  );
  await H.fig(s, P('topic3_noise'), 'Two small tables with the same 35 pixels of the belt and different numbers, and a histogram around 69 with a width of plus and minus 3.5', {
    key: 'Noise is not a fault of your program. **Your program must live with it.**',
    src: `${OWN} How cameras are measured: ${D.cite('emva1288')}`,
  });

  s = D.slide(
    'Text left',
    'Ask the neighbours: mean or median',
    [
      'A pixel seldom lies alone. Look at it together with its **8 neighbours**.',
      '**Mean:** add the nine numbers, divide by nine. Every number pulls a little, a wrong one pulls hard.',
      '**Median:** put the nine numbers in order and take the one in the middle. A single wrong number stands at the end of the row and hardly matters.',
      'Do this for every pixel, and you have a **filter**.',
    ],
    `MEAN AND MEDIAN (3 min)
Do the example by hand: 69 + 71 + 66 + 70 + 240 + 68 + 72 + 67 + 69 = 792, divided by 9 is 88. In order: 66 67 68 69 69 70 71 72 240. The fifth is 69.
Against normal noise the mean is a little better: it makes 3.5 to 1.1, the median to 1.5 (measured in our pictures). Against single wrong pixels the median is far better.
A wrong number can still move the median by one place: with 1, 2, ... 9 it is 5; if the 1 becomes 240, it is 6.
The simple way for the median is to sort the nine numbers for each pixel. Huang and others (1979) found a fast way: when the window moves by one, most numbers stay.
A3 has the same idea for a row of numbers over time.`,
  );
  await H.fig(s, P('topic3_nine'), 'Nine numbers with one wrong value of 240: the mean is 88, the median is 69', {
    key: 'The mean is good against small noise, **the median against single wrong pixels.**',
    src: `A fast way for the median: ${D.cite('huang1979')}`,
  });
  D.deeper(s, 'C0.G1', 'Filters as small tables');

  s = D.slide(
    'Text left',
    'The mean blurs an edge, the median keeps it',
    [
      'The left half is belt, the right half is biscuit, and some pixels are wrong.',
      '**Mean:** the dots become grey spots, and the sharp edge becomes a ramp. Where is the edge now?',
      '**Median:** the dots are gone, and the edge is where it was.',
      'But the median rubs out **thin lines**: in a window of nine, a line of one pixel is always the minority.',
    ],
    `EDGE (2 min)
The picture is made by a program, with the brightness of our belt and biscuit, noise of 3.5 and seven wrong pixels.
At the edge the window contains pixels of both sides. The mean mixes them. The median takes the side that has more pixels, so the step stays a step. The median never invents a grey value that no neighbour has.
Corners are rounded a little by both.
Ask: "Which filter for a scratch?" Neither. For thin things use C0.G11.
A larger window removes more noise and more of the thing. This trade comes back on every slide of this topic.`,
  );
  await H.fig(s, P('topic3_edge'), 'A dark and a bright half with single wrong pixels, then after the mean of nine with spots and a soft edge, then after the median of nine clean and sharp; below, the brightness along one row', {
    key: 'Cleaning always costs something. **Ask what it takes away.**',
    src: 'Own drawing with calculated filters.',
  });
  D.deeper(s, 'C0.G11', 'Thin lines and scratches');

  s = D.slide(
    'Text left',
    'Shrink, then grow: dots go away',
    [
      'Now the picture is white and black. Two simple steps clean it.',
      '**Shrink:** a white pixel stays white only if all 8 neighbours are white. Dots vanish, the thing loses its rim.',
      '**Grow:** a black pixel becomes white if one neighbour is white. The thing gets its rim back. The dots do not come back, because nothing of them is left.',
      'Together this is called **opening**.',
    ],
    `OPENING (3 min)
Let the animation run twice and stop it after the first step. The teal square is the window.
The names in books: erosion (shrink), dilation (grow), opening (first shrink, then grow). The field is called mathematical morphology.
One step removes dots up to 2 pixels wide. Two steps remove dots up to 4 pixels wide, because each step eats from both sides.
Look at the corner pixel at the top right of the thing. It touches the thing at one corner and is still taken away: it has no full neighbourhood.
Haralick, Sternberg and Zhuang (1987) wrote it up for engineers, with proofs, and say that these operations suit the inspection of parts better than the filters of signal processing.`,
  );
  await H.fig(s, M('topic3_open'), 'Animation on a small grid: a window moves over the picture, first the rim and all small dots are taken away, then the rim comes back, and the dots stay away', {
    key: 'What is **smaller than the window** disappears. The rest gets nearly its old shape back.',
    src: `${D.cite('haralick1987')}`,
  });

  s = D.slide(
    'Text left',
    'Grow, then shrink: gaps are filled',
    [
      'The same two steps in the other order. This is called **closing**.',
      '**Grow:** holes and gaps are filled from all sides.',
      '**Shrink:** the outside goes back to its old size. The holes stay closed.',
      'Look at the right side: single dots have grown together into a chain. Closing also **connects** things that should stay apart.',
      'So most programs open first and close afterwards.',
    ],
    `CLOSING (2 min)
Opening for the white dots, closing for the black ones: closing does with the black pixels what opening does with the white ones.
In our exercise the number CLEAN says how many steps the program takes: first shrink and grow, then grow and shrink.
What is a hole for one job is the thing for another: in the inspection of a metal plate the holes are the interesting part.`,
  );
  await H.fig(s, M('topic3_close'), 'Animation on the same grid: the white areas grow, the holes in the thing close, then the outside shrinks back; some dots on the right have become a chain', {
    key: 'Closing repairs a face with holes. **It also glues neighbours together.**',
    src: `${D.cite('haralick1987')}`,
  });
  D.deeper(s, 'C0.G4', 'Shrink and grow as sets');

  s = D.slide(
    'Title only',
    'Predict first: how much cleaning is good?',
    null,
    `PREDICT (2 min)
The smile of the biscuit is a line about 2 pixels wide, the eyes are about 5 pixels wide, a biscuit has 40 pixels.
Let the class vote for the best number and for the worst one.`,
  );
  D.txt(s, 'Our program throws a biscuit away if it finds **more than one thing**, and crumbs are things, too. So it cleans first: it shrinks and grows by some pixels. **Which number leaves the fewest good biscuits in the bin?**', { x: 0.6, y: 1.35, w: 12.13, h: 1.25, fontSize: 21, valign: 'middle' });
  choices(s, ['1 pixel', '2 pixels', '6 pixels: the more, the better', 'It makes no difference'], 2.8);

  s = D.slide(
    'Title only',
    'Two pixels help, six rub out the biscuit',
    null,
    `RESULT (3 min)
One shift: 46 good biscuits, 18 bad ones. Brightness above 100.
The colours show the things that the program found, not the picture.
6 pixels: a white piece survives only if a full white square of 13 x 13 pixels fits into it. Between eyes, mouth and rim there is hardly room for one. In this picture one square survives, in many others nothing.
Why are only 14 good ones thrown away then? The program believes that a place without any thing is empty, and lets it pass. So a vanished biscuit goes into the tray, good or bad.
Why do 13 bad ones pass with 2 pixels? The 6 burnt ones are as dark as the belt and are never seen. The limit for the area is still low (2,000 mm²), so bites pass, too. The next topics deal with both.
The first picture has no numbers on purpose: it is the first run of the exercise, and the class will guess its result. Do not tell it.`,
  );
  await D.fit(s, P('topic3_clean'), 0.6, 1.35, 12.13, 3.65, 'The things that the program finds with no cleaning, 1, 2 and 6 pixels, and the mistakes in one shift: 16 good ones thrown away and 9 bad ones let through with 1 pixel, 0 and 13 with 2, 14 and 15 with 6');
  key(s, 'With 2 pixels no good biscuit is lost. With 6 pixels most biscuits vanish, **and the program takes the place for an empty belt.**', 5.25, 0.95, 20);
  src(s, 'Own measurement, shift 1: 46 good and 18 bad biscuits. Brightness above 100, area at least 2,000 mm².', 0.6, 6.4);

  s = D.slide(
    'Text left',
    'Which pixels hang together?',
    [
      'So far there are only white pixels. The program does not know yet that 1,200 of them are **one biscuit**.',
      'It reads the picture row by row. A white pixel gets the **name of its white neighbour**. If it has none, it gets a new name.',
      'If two names meet, they become one.',
      'At the end each group is a **thing**: it can be counted and measured.',
    ],
    `GROUPS (3 min)
The name in books: connected components. Rosenfeld and Pfaltz described the row by row method in 1966.
Question of taste with consequences: do two pixels touch if only their corners meet? Here: yes. The single pixel at the top right belongs to thing 1 because of its corner. If white pixels touch at corners, black ones must not, otherwise a thin white line would not divide the black ground.
Our program is faster: it takes whole runs of white pixels in a row instead of single ones.
Suzuki and Abe (1985) walk around the rim instead and get the outline of each thing. OpenCV uses their way in findContours.`,
  );
  await H.fig(s, M('topic3_label'), 'Animation: the small picture is read row by row, white pixels that hang together get the same colour, and at the end ten things have numbers', {
    key: 'From pixels to things: **now there is something to measure.**',
    src: `${H.cites('rosenfeld1966', 'suzuki1985')}`,
  });

  s = D.slide(
    'Text left',
    'Small groups are crumbs',
    [
      'With red minus blue the program finds 167 things for 60 places in shift 1. Most of them are crumbs.',
      'The largest crumb has 65 mm², the smallest piece of a biscuit 1,568 mm². Between them there is **nothing**.',
      'So one rule is enough: below 100 mm² it does not count.',
      'Compared with shrinking and growing, this rule **leaves the shape of the biscuit alone**.',
    ],
    `CRUMBS (2 min)
107 crumbs and 60 biscuits (a pair counts as one thing). Found with red minus blue.
The scale at the bottom grows by a factor of ten in equal steps. Otherwise the crumbs would be one bar at the left end.
A wide empty space is the best place for a limit: 70 or 1,500 would do the same.
When is shrinking better? If dots touch the thing, or if two things hang together by a thin bridge. A limit for the area cannot cut anything.
With this rule alone (brightness above 100, below 100 mm² does not count) the shift ends with 0 good ones thrown away and 12 bad ones passed.`,
  );
  await H.fig(s, P('topic3_crumbs'), 'A histogram of the area of all things: 107 crumbs up to 65 mm² on the left, an empty space, and 60 biscuits from 1,568 mm² on the right, with a limit at 100', {
    key: 'A limit is easy to choose **where nothing is.**',
    src: OWN,
  });

  // ═════════════════════════════ C0.4
  D.section('C0.4  Measuring the thing', 'C0.4');
  s = await open(
    'C0.4',
    'Which thing is it, and how does it lie?',
    ['A few hundred white pixels become a few numbers: where, how large, how long, which direction, what shape.'],
    'About 29 minutes',
    'topic4_opener',
    'A biscuit with a bite and an orange rubber band around it',
    `TOPIC C0.4 (1 min)
The rubber band is the most useful picture of this topic. Ask what it does at the bite. It does not follow. Leave it there.`,
  );

  s = D.slide(
    'Text left',
    'One thing becomes eight numbers',
    [
      'The program walks once through the white pixels and adds. This gives nearly all of these numbers.',
      '**Area:** count the pixels. **Light:** the mean of their brightness.',
      '**Middle, length, width, angle:** next slides.',
      '**Full:** put a rubber band around the thing. How much of the inside is thing?',
      'From now on the program looks at the numbers only, never at the picture again.',
    ],
    `EIGHT NUMBERS (3 min)
Area, light, x and y of the middle, length, width, angle, full. In the exercise a thing also has holes: the number of black islands inside.
This one is a broken biscuit from shift 1. 792 pixels x 2.25 mm² = 1,782 mm².
Such numbers are called features. Choosing them is the art of this kind of program: for a decision they must differ between good and bad, and stay the same when the thing is moved or turned. Middle and angle change. They are for the gripper, not for the decision.
In a network nobody chooses them; it finds its own numbers from examples (D0.5). Usually nobody can say what they mean.
"Full" is 97% here. So the rubber band does not notice a straight break! The area does. Ask why: a half circle has no dent.
The sums give all numbers except "full". For the rubber band the program sorts the points of the rim and walks around them.
Books call the rubber band "convex hull", and "full" (area of the thing divided by the area inside the rubber band) is called solidity.`,
  );
  await H.fig(s, P('topic4_numbers'), 'A broken biscuit with its middle, length and width, and a list: area 1,782 mm², light 140, middle, length 61 mm, width 38 mm, angle minus 89 degrees, full 97 percent', {
    key: 'To judge a thing, use numbers that **stay the same when it is moved or turned.**',
    src: `${OWN} A fast rubber band: ${D.cite('andrew1979')}`,
  });

  s = D.slide(
    'Text left',
    'The middle: where would it balance?',
    [
      'Cut the thing out of cardboard. The point where it balances on a pencil is its **middle**.',
      'In numbers: the mean of all x, and the mean of all y.',
      'Each pixel is 1.5 mm wide. The middle is still wrong by less than **0.2 mm** in all 380 single good biscuits.',
      'Why? More than 1,000 pixels vote together. Their small errors cancel.',
    ],
    `MIDDLE (3 min)
The physical word is centre of mass, for a plate of even thickness. In image processing: centroid.
Example by hand on the board: three pixels at x = 2, 3, 7 have their middle at 4, although no pixel is there.
The points: difference between the measured and the true middle. The square is ONE pixel. Largest distance 0.17 mm, standard deviation 0.05 mm in each direction.
For the robot: this is where a suction cup should go. To move there, the robot must know where the camera is (D1.4).
Weakness: a biscuit with a bite has its middle a little further from the bite, a broken one far away from the middle of the old circle. The voting circle at the end of this topic does better.`,
  );
  await H.fig(s, P('topic4_middle'), 'A biscuit balances on a pencil; beside it 380 points of errors, all within a small spot in the middle of a square that is one pixel wide', {
    key: 'One pixel is coarse. **The mean of a thousand is fine.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The direction: how does it lie?',
    [
      'Two biscuits grew together. How must a gripper turn to take them?',
      'The program looks for the direction in which the pixels are **spread most**. This is the length. The width lies across it.',
      'For all 40 pairs the angle was wrong by **less than 0.4°**.',
      'The same calculation says 131 mm long and 60 mm wide: a pair. A single biscuit has about 60 mm in both directions.',
    ],
    `DIRECTION (3 min)
The spread is measured by the squares of the distances from the middle (C0.G5). Such sums are called moments. They come from mechanics; Hu used them in 1962 to recognise shapes in pictures.
The largest error of the 40 pairs was 0.34 degrees, rounded up on the slide.
131 mm is not what a ruler shows: a pair is about 120 mm long. The program gives the length of an ellipse with the same spread. The number is good for comparing. It is a true length only for ellipses.
Zero degrees points to the right, positive angles turn counter-clockwise, as in A2.
The gripper closes across the length, because that is the short way.`,
  );
  await H.fig(s, P('topic4_direction'), 'Two pairs of biscuits with a line along their length, minus 9 degrees and 74 degrees, and a drawn gripper that closes across the length', {
    key: 'Middle and direction are all that a simple gripper needs.',
    src: `${OWN} Such sums for shapes: ${D.cite('hu1962')}`,
  });
  D.deeper(s, 'C0.G5', 'Middle, spread, direction');

  s = D.slide(
    'Text left',
    'Careful: a round thing has no direction',
    [
      'The program gives an angle for a round biscuit, too. It is **chance**: a width of 59 or 60 mm in some direction.',
      'The face knows the direction. But the face was rubbed out when we made white and black.',
      'A long thing has two ends. The screw lies at 26°, or at 206°. The angle does not say where its head is.',
      'You need a second rule: “the head is on the wider side”.',
    ],
    `ROUND THINGS (2 min)
A check that costs one line: use the angle only if the length is at least 1.2 times the width.
Ask: "Why did nobody notice this in the picture of the pair?" Because there the result is right. Test your program also with the things for which it was not made.
Rule for the end: compare the middle of the area with the middle between the two ends. For a screw the area pulls towards the head.
For the direction of the face one can compare with a stored picture (C0.G7), or look for the mouth, as in C0.6.
A robot that puts screws the wrong way round has this problem.`,
  );
  await H.fig(s, P('topic4_round'), 'Three round biscuits with an orange line for the calculated length and a teal arrow for the real top of the face, which do not agree; a drawn screw with two possible angles', {
    key: 'A number always comes out. **Ask whether the question made sense.**',
    src: OWN,
  });

  s = D.slide(
    'Title only',
    'Predict first: which number finds the bite?',
    null,
    `PREDICT (2 min)
Half a minute alone, then hands. Many vote for the area. Let somebody explain why it might fail: good biscuits are not all equally large.
A good single biscuit in our world has 2,601 to 3,128 mm². A bite takes about 130 mm² away.`,
  );
  D.txt(s, ['Some biscuits have a bite. It takes away about 130 mm² of 2,800 mm². Good biscuits are not all equally large.', '**Which number will find the bite best?**'], { x: 0.6, y: 1.35, w: 12.13, h: 1.1, fontSize: 21, valign: 'middle' });
  choices(s, ['The area: something is missing', 'The mean brightness: there is less biscuit', 'Length and width: it is not round any more', 'How much of the rubber band is full']);

  s = D.slide(
    'Text left',
    'The rubber band finds the bite',
    [
      '**Area:** a large biscuit with a bite is as large as a small whole one. The two hills lie on top of each other.',
      '**Rubber band:** it goes straight over the bite. So a part of its inside is empty, in a large biscuit and in a small one.',
      'Good biscuits fill 95.9 to 97.3%, bitten ones 92.2 to 95.6%.',
      'The hills hardly touch. A limit at 95.5% makes **2 mistakes in 440**.',
    ],
    `RESULT (3 min)
Compare with the votes.
Why not 100% for a good biscuit? The rim made of pixels has small steps, and the rubber band goes over them.
The limit of 95.5% was chosen with other biscuits (shift 11) and then tested with these ten shifts. Two bites of 60 are above it.
Area: 2,601 to 3,128 mm² against 2,516 to 2,950. Length and width change by 1 or 2 mm only, less than from one biscuit to the next.
The rubber band is a ratio: area divided by area. Ratios forget the size, and often this is what one wants.
It cannot see a straight break: use the area for that. And it says "not full" for a pair, which is good. So the pair needs a rule of its own.`,
  );
  await H.fig(s, P('topic4_full'), 'Two histograms: by area the hills of good and bitten biscuits overlap completely, by the filled part of the rubber band they lie side by side with a limit at 95.5 percent', {
    key: 'The right number makes the decision easy. **Finding it is the real work.**',
    src: 'Own measurement: 380 single good biscuits and 60 with a bite.',
  });

  s = D.slide(
    'Text left',
    'An edge: where the brightness jumps',
    [
      'Another way to see a thing: look for its **outline** instead of its area.',
      'Subtract neighbouring pixels. In the belt the difference is about 0. Where the belt ends, it jumps to more than 20.',
      'The picture on the right shows the size of the jump. It is a drawing with lines.',
      'Edges survive slow changes of the light. A fixed threshold does not.',
    ],
    `EDGES (3 min)
Along the orange line: brightness on the left, size of the jump on the right. Four peaks: rim, the two sides of the mouth, rim. The numbers of the picture are made a little smoother before the subtraction (blur with sigma 0.8, then the third filter of C0.G1). A plain difference of two neighbours is larger and more restless, up to 58 here.
Everything that is not an edge is thrown away here: no area any more, no inside.
An edge of the sun patch is an edge, too. The method finds every jump, whatever its reason.
The well-known method of Canny (1986) makes these thick lines one pixel thin and keeps weak pieces only if they hang on a strong one (C0.G3).
Gradients in both directions, corners, and points that can be found again in the next picture: C3.G2.`,
  );
  await H.fig(s, P('topic4_edges'), 'Left the brightness of a biscuit picture and its values along one line, right the size of the jump: a drawing of rim, eyes and mouth, with peaks along the line', {
    key: 'A threshold asks “how bright?”. **An edge asks “how different from the neighbour?”**',
    src: OWN,
  });
  D.deeper(s, 'C0.G3', 'Thin edges after Canny');

  s = D.slide(
    'Text left',
    'Points vote for a line: reading a gauge',
    [
      'A robot on its round reads an old gauge. Where does the needle point?',
      'Every dark point **votes for all straight lines** that pass through it.',
      'A line along the needle gets 47 votes, because many points lie on it. Any line across it gets only a few.',
      'The winner is the needle: **6.37 bar**, set were 6.40. Dirt and gaps have few votes and do not matter.',
    ],
    `VOTING (3 min)
Let the animation run twice. It draws a few of the lines for some of the points; the counts are the real ones for all 116 dark points in the ring between the middle and the scale.
The gauge is drawn by a program: 0 to 10 bar over 270 degrees, 160 x 160 pixels, with noise. In 200 pictures the error was usually 0.03 bar, at most 0.12.
Then the dark side of the method: the same 200 gauges with 60% of the light and the same threshold for "dark" (125). The white face now has about 129, only a little above 125, and the noise pushes a quarter of the pixels in the ring below it (24%, before 1.5%). All of them vote, and 90 of 200 readings are wrong by more than half a bar. If the threshold goes down with the light, to 75, the largest error is 0.12 bar again. So the voting was fine, and the threshold before it was not.
The needle is longer on one side. This says which of the two ends points to the scale.
History: patent of Paul Hough 1962, for tracks of particles in physics. Duda and Hart (1972) gave it the form with an angle and a distance that is used today.
The same with a real gauge: glass reflects, the camera stands at an angle, and the picture must be straightened first (C3.G4).`,
  );
  await H.fig(s, M('topic4_gauge'), 'Animation: dark points of the needle of a gauge vote for lines; the line along the needle collects 47 votes, a line across it 4; the program reads 6.37 bar', {
    key: 'Many weak hints, one clear winner. **Single mistakes are outvoted.**',
    src: `Gauge: own drawing. Method: ${H.cites('hough1962', 'duda1972')}`,
  });
  D.deeper(s, 'C0.G6', 'Votes for lines and circles');

  s = D.slide(
    'Text left',
    'Points vote for a circle: two or one?',
    [
      'Points on the rim can also vote for the **middle of a circle**, if we know its radius: 30 mm.',
      'A pair gets **two** clear winners. So the program knows that two biscuits grew together, and where each one is.',
      'A broken biscuit still has part of its round rim. Its votes give the middle of the **whole** circle, to 1 mm on average.',
      'The middle of its area lies 9 mm beside it.',
    ],
    `CIRCLES (3 min)
The points are the rim of the white thing (red minus blue). Each point votes in the direction of its edge, 20 pixels inwards. Without this hint every point would have to vote for a whole circle of possible middles; then more memory and more time are needed (C0.G6).
Second winner divided by the first: for the 40 pairs 87% on average, at least 67%; for single biscuits 0 to 27%. So a limit at 50% finds all pairs in these pictures.
Middle of broken biscuits: 1.0 mm on average by votes (2.2 mm at worst), 8.6 mm on average for the middle of the area.
Use it for screws, holes and coins. OpenCV has HoughCircles.
If the radius is not known, one votes in three dimensions: x, y and radius.`,
  );
  await H.fig(s, P('topic4_circle'), 'Left two biscuits that grew together with two teal circles and their middles; right a broken biscuit with one teal circle that completes it, and the middle of its area beside the middle of the circle', {
    key: 'Voting finds a shape **even if a part of it is missing.**',
    src: `${OWN} Method: ${D.cite('kimme1975')}`,
  });

  s = D.slide(
    'Title only',
    'Which tool for which question?',
    null,
    `TOOLS (3 min)
Cover the right column and ask for the trap.
A stored piece of a picture (template) is slid over the picture and compared at every place. It is good for things that always look the same and always lie the same way: a printed mark, a button on a screen. Ten degrees of turning cost much of the score (C0.G7).
The tools can be combined: first the area to find the thing, then edges inside it.
The same questions come back with networks in C3.5: a name, a box, a mask, points.`,
  );
  D.table(
    s,
    [
      ['You want to know', 'Tool', 'Trap'],
      ['Is something there, and how large?', 'area of the thing', 'a wrong threshold changes the area'],
      ['Where is it?', 'middle of the area', 'a missing part moves the middle'],
      ['How does it lie?', 'direction of the length', 'round things have none, long things have two'],
      ['Is a piece missing at the rim?', 'rubber band', 'it does not see a straight break'],
      ['Where is a needle, a hole, a screw?', 'edges that vote for lines and circles', 'the edges need good light, too'],
      ['Where is this printed mark?', 'compare with a stored piece', 'it must not be turned'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 3.9, 3.93], fs: 18, rowH: 0.63 },
  );
  D.deeper(s, 'C0.G7', 'Comparing with a template');

  // ═════════════════════════════ C0.5
  D.section('C0.5  Limits and mistakes', 'C0.5');
  s = await open(
    'C0.5',
    'How large is it, and where is the limit?',
    ['A number in millimetres is not yet a decision. For that you need a limit, and every limit makes mistakes.'],
    'About 29 minutes',
    'topic5_opener',
    'A smiling biscuit above a ruler from 0 to 60 mm',
    `TOPIC C0.5 (1 min)
Two halves: first measuring (four slides), then deciding. The second half works for every machine that has to say yes or no.`,
  );

  s = D.slide(
    'Text left',
    'From pixels to millimetres',
    [
      'Put a ruler under the camera once: 128 pixels show 192 mm. So one pixel is **1.5 mm** wide.',
      'Then the area of one pixel is 1.5 × 1.5 = **2.25 mm²**.',
      'Count the white pixels and multiply: 1,236 × 2.25 = 2,781 mm². The true area is 2,776 mm².',
      'With brightness it was 2,621 mm². **The better mask gives the better measurement.**',
    ],
    `SCALE (3 min)
At a real belt the ruler goes under the camera only when trained and authorised people have made the machine safe, after its written procedure (C0.6).
A length is multiplied by 1.5, an area by 1.5 squared. A common mistake is to use 1.5 for both.
Finding this number is called calibration. With a real lens it is not the same everywhere in the picture: lenses bend straight lines, mostly at the rim. A3 and the book by Szeliski show how a picture of a chessboard corrects this.
In the ten shifts, with red minus blue, the area was wrong by 0.1 ± 6.8 mm² (mean and standard deviation), 0.2% of a biscuit. The rim has about 125 pixels, and each of them is decided "in" or "out".`,
  );
  await H.fig(s, P('topic5_scale'), 'A biscuit in the camera picture with a scale of 128 pixels = 192 mm, and the calculation 1,236 times 2.25 = 2,781 mm²', {
    key: 'Lengths times 1.5, **areas times 1.5 × 1.5**.',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'The scale is right at one height only',
    [
      'Near things look larger. The camera hangs 400 mm above the **top of a biscuit**, and only there one pixel is 1.5 mm.',
      'The same disc flat on the belt, 8 mm lower, looks 2% smaller. Its area is wrong by 4%.',
      '50 mm nearer, on top of a box, its area is wrong by 31%.',
      'So measure at the height at which you have calibrated. Or measure the height, too.',
    ],
    `HEIGHT (3 min)
Calculation: the size in the picture is proportional to 1 / distance. 400 / 408 = 0.980, squared 0.961. 400 / 392 = 1.020, squared 1.041. 400 / 350 = 1.143, squared 1.306 (a surface 50 mm above the top of the biscuits).
4% of 2,800 mm² are 112 mm², nearly as much as a bite! So a biscuit that lies on another one passes, although a piece is missing.
Three ways out: hang the camera higher (then 8 mm matter less, but the pixels get larger), use a special lens that shows things in the same size within a certain range of heights (telecentric), or measure the height with a second camera or a depth camera (C3.1).
Corke and Szeliski derive the projection.`,
  );
  await H.fig(s, P('topic5_height'), 'A camera 400 mm above the top of a biscuit, and a list: the same disc of 60 mm looks 58.8 mm wide on the belt, 60.0 on the biscuit, 61.2 on another biscuit, 68.6 on a box of 50 mm', {
    key: 'A camera measures **angles**. Millimetres need a known distance.',
    src: 'Own calculation with a simple camera model.',
  });

  s = D.slide(
    'Text left',
    'Finer than a pixel',
    [
      'The rim runs through the middle of a pixel. That pixel is partly belt, partly biscuit, and its number **says how much**.',
      '116 lies between 69 and 142. So 64% of the pixel is biscuit, and the edge is at 3.36 pixels.',
      'In our calculation this makes the usual error six times smaller.',
      'It works only if the picture is sharp, not too noisy, and no pixel is full.',
    ],
    `SUBPIXEL (2 min)
Calculate with the class: (116 - 69) / (142 - 69) = 47 / 73 = 0.64. The biscuit begins in pixel 4 and fills 64% of it from the right: 4 - 0.64 = 3.36.
Errors as standard deviations: 0.29 pixels when one takes the nearest border of a pixel, 0.05 with the calculation (noise 3.5, 2,000 edges made by a program).
In the pictures of our exercise this trick brought nothing: both ways were wrong by 0.6 mm (standard deviation of the width of 380 biscuits). A probable reason: the simulated camera does not mix belt and biscuit in one pixel well enough. We have not tested this reason. A result that we did not expect. So test it with your own camera.
Industrial programs use several pixels across the edge and reach a tenth of a pixel under good conditions; the book by Steger and others describes it.`,
  );
  await H.fig(s, P('topic5_subpixel'), 'A row of seven pixels: the real edge lies inside pixel 4, the camera sends 69, 69, 69, 116, 142, 142, 142, and the calculation gives 3.36; the usual error falls from 0.29 to 0.05 pixels', {
    key: 'A grey pixel at the rim is **information**, not dirt.',
    src: `Own calculation. More: ${H.cites('tabatabai1984', 'steger2018')}`,
  });

  s = D.slide(
    'Text left',
    'The same biscuit, thirty times',
    [
      'The biscuit does not move. We take thirty pictures and measure thirty times.',
      'The results lie close together: 2,615 to 2,626 mm². The measurement **repeats well**.',
      'All of them are about 156 mm² too small. The measurement is **not true**.',
      'Taking the mean of thirty pictures helps only against the first kind of error. The second one needs another mask or a correction.',
    ],
    `REPEAT AND TRUE (3 min)
Measured with brightness above 100. Mean 2,620, standard deviation 3.3, true area 2,776.
The two kinds of error have names: random error (here small) and systematic error or bias (here large). See A0.5 and A3.
Always do this test before anything else with a new measuring system. It costs five minutes: one part, thirty pictures, nobody touches anything. Then take the part away, put it back, and repeat: this shows how much the place matters.
With red minus blue all thirty results are the same number, 2,781. A result that never changes looks perfect. It only says that no pixel at the rim is near the threshold.`,
  );
  await H.fig(s, P('topic5_thirty'), 'Thirty measured areas between 2,615 and 2,626 mm² in a narrow pile, and the true area of 2,776 mm² far to the right', {
    key: 'Close together does not mean right. **Test against something that you know.**',
    src: OWN,
  });
  D.deeper(s, 'C0.G10', 'Uncertainty and margin');

  s = D.slide(
    'Text left',
    'Every limit makes two kinds of mistakes',
    [
      'Rule: “smaller than the limit gets the glove”.',
      'Small good biscuits fall below the limit: **thrown away**.',
      'Large ones with a bite lie above it: **let through**.',
      'Move the limit to the right, and you lose more good ones. Move it to the left, and more bites pass.',
      'As long as the hills overlap, there is **no limit without mistakes**.',
    ],
    `TWO MISTAKES (3 min)
Let the animation run twice. Dark bars are mistakes.
At 2,700: 37 of 380 good ones thrown away, 28 of 60 bites let through.
You have met this pair of mistakes under other names: false alarm and missed case. In C3.5 the threshold of a detector makes the same trade, in D5 the limit of an alarm.
Ask for the price of each mistake: at an airport, in a hospital, in a spam filter, with a smoke detector.
Books on quality call them producer's risk and consumer's risk.`,
  );
  await H.fig(s, M('topic5_slide'), 'Animation: a limit moves over the areas of 380 good and 60 bitten biscuits; the number of good ones thrown away rises while the number of bites let through falls', {
    key: 'You can choose **which** mistake you make more often. You cannot choose none.',
    src: 'Own measurement, ten shifts: 380 single good biscuits, 60 with a bite.',
  });

  s = D.slide(
    'Title only',
    'Predict first: where would you put the limit?',
    null,
    `PREDICT (3 min)
Two groups: one half of the class is the bakery that wants to waste nothing, the other half is the shop that gets the complaints. Each group chooses a limit without calculating.
Then tell the price: a bad one in the tray costs as much as ten good ones in the bin. Do they change their limit?
The good ones have 2,601 to 3,128 mm² and 2,824 on average, the bitten ones 2,516 to 2,950 and 2,708 on average.`,
  );
  D.txt(s, ['A good biscuit in the bin costs **1**. A bad one in the tray costs **10**: a complaint, and a free bag of biscuits.', 'Bitten ones have 2,708 mm² on average, good ones 2,824 mm². **Which limit is the cheapest?**'], { x: 0.6, y: 1.35, w: 12.13, h: 1.3, fontSize: 20, valign: 'middle' });
  choices(s, ['About 2,600: hardly any good one is lost', 'About 2,700: in the middle', 'About 2,800: many good ones are lost', 'About 2,950: no bite passes'], 2.85);

  s = D.slide(
    'Text left',
    'One mistake falls, the other one rises',
    [
      'The two curves show both mistakes for every limit. They always run against each other.',
      'At **2,700** the bakery loses 37 good ones, and 28 bites pass.',
      'At **2,800** it loses 144 good ones, and only 9 bites pass.',
      'Below 2,600 no good one is lost, and nearly every bite passes. Above 2,950 no bite passes, and nearly all good ones are gone.',
    ],
    `BOTH CURVES (3 min)
Read both points aloud, then ask: "Which of the two is better?" Nobody can answer without a price. This is the point of the slide.
These are the numbers for single good biscuits and bites only. Broken ones are small and caught at every limit shown here. Burnt ones are caught by their brightness. The pairs are always large enough.
How sure are such numbers? 28 of 60 is 47%. With other 60 biscuits it could well be 40% or 55% (C2.G19 calculates such ranges).`,
  );
  await H.fig(s, P('topic5_limit'), 'Two curves over the limit: good ones thrown away rise from 0 to 350, bites let through fall from 60 to 0; at 2,700 the numbers are 37 and 28, at 2,800 they are 144 and 9', {
    key: 'The curves show what is possible. **They do not say what is best.**',
    src: 'Own measurement, ten shifts: 380 single good biscuits, 60 with a bite.',
  });

  s = D.slide(
    'Text left',
    'The price decides where the limit lies',
    [
      'Cost = good ones thrown away + price × bad ones let through.',
      'We tried all limits in steps of 10 mm². If both mistakes cost the same, **2,670** is cheapest.',
      'If a bad one costs ten times as much, it is **2,790**: compared with 2,700 we lose 87 more good ones and stop 18 more bites.',
      'The camera and the program are the same. **The people changed the price**, and the limit moved.',
    ],
    `COST (3 min)
Price 1: lowest cost 53. Price 10: lowest cost 224, for ten shifts, in steps of 10 mm². The answer depends on the choice: of the four buttons of the exercise 2,800 is cheapest (234), in steps of 1 mm² it is 2,791 or 2,792 (218).
From 2,700 to 2,790: 124 - 37 = 87 more good ones in the bin cost 87. 28 - 10 = 18 bites less save 180.
The curve for price 1 changes little from 2,500 to 2,670. Letting all bites pass costs 60, the cheapest limit 53 (17 good ones and 36 bites). That saves only 7. So at this price the rule with the area is hardly worth anything.
The cheapest limit was chosen with the same biscuits on which the cost was counted. On new biscuits it will be a little more expensive.
Who knows the price? Not the programmer. Ask the shop, the bakery, the quality department, and write the answer down next to the limit.
If a mistake can hurt people, a price is the wrong tool. Then the law and the safety standards decide (E3).`,
  );
  await H.fig(s, P('topic5_cost'), 'Two cost curves for limits in steps of 10 mm²: with the price 1 the lowest point is at 2,670, cost 53; with the price 10 it is at 2,790, cost 224', {
    key: 'A limit is a decision about **costs**. Ask the people who pay.',
    src: 'Own measurement, ten shifts: 380 single good biscuits, 60 with a bite.',
  });

  s = D.slide(
    'Text left',
    'One shift is a small sample',
    [
      'Shift 1 has only six bites. There, 2,700 costs 15 and 2,800 costs 17. A student would choose **2,700**.',
      'In nine other shifts 2,800 is cheaper seven times.',
      'All ten together: 317 against 234. Now **2,800** wins clearly.',
      'Nobody made a mistake. Six biscuits are too few to choose a limit.',
    ],
    `SAMPLE (3 min)
Costs for 2,700 and 2,800 in shifts 1 to 10: 15/17, 35/24, 43/30, 32/37, 34/10, 25/18, 32/22, 36/26, 31/34, 34/16.
Here the whole program is counted: red minus blue, crumbs below 100 mm², brightness at least 100, all 60 places of a shift.
Seven of ten shifts are not a strong proof by themselves: a fair coin shows seven or more heads in ten throws in 17% of the cases. The sums are more convincing, because the wins of 2,800 are larger. D2.G23 shows how to compare two methods on the same tests.
In real life: how many BAD parts have you seen? If one part in a thousand is bad, you need many thousands of parts to see a few. This is the most common reason for a wrong limit.`,
  );
  await H.fig(s, P('topic5_shifts'), 'Pairs of bars for ten shifts, cost with the limits 2,700 and 2,800: in shift 1, 4 and 9 the first is cheaper, in the seven others the second; sums 317 and 234', {
    key: 'Choose a limit with many bad examples, **and test it with new ones.**',
    src: OWN,
  });

  s = D.slide(
    'Text left',
    'A better number beats a better limit',
    [
      'The area alone costs at least 224, with limits in steps of 10 mm².',
      'Now ask for the **rubber band**, too: one thing, bright enough, large enough, 95.5% full. A pair has its own rule.',
      'No good biscuit is thrown away, and 2 of 180 bad ones pass. Cost: **20**.',
      'Five comparisons. A person can read and explain them.',
    ],
    `BETTER NUMBER (2 min)
The rule: (1) exactly one thing after the crumbs are gone, (2) light at least 95, (3) if the area is at least 4,249 it is a pair and good, otherwise (4) area at least 2,516 and (5) full at least 95.5%.
All limits were taken from ONE other shift (shift 11). Three of them part good from bad: brightness (from the burnt ones), smallest area (from the broken ones) and full (from the bites), each in the middle between the last bad and the first good single biscuit. The fourth, 4,249, parts good from good: it lies in the middle between the largest single biscuit (3,008 mm²) and the smallest pair (5,490 mm²) and only says which rule comes next. Then they were tested on shifts 1 to 10, which nobody had looked at for this purpose.
No good one thrown away in 460 does not mean "never". The 460 biscuits lay on 420 places, and each place is one decision. With 0 of 420, up to about 0.7% would still be possible (rule of three: 3 / 420). The two bad ones that pass both have a bite: 2 of 60.
This is the rule that the students can find in experiment 10. If you want them to find it alone, skip this slide until they have done the exercise.
It works because our biscuits are friendly: one kind, one belt, flat things that lie apart.`,
  );
  D.table(
    s,
    [
      ['Rule', 'Good ones thrown away', 'Bad ones let through', 'Cost'],
      ['Colour, crumbs, brightness, area at least 2,500', '0 of 460', '60 of 180', '600'],
      ['The same with 2,700', '37', '28', '317'],
      ['The same with 2,790, cheapest in steps of 10 mm²', '124', '10', '224'],
      ['**Five rules, with the rubber band**', '**0**', '**2**', '**20**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.93, 1.6, 1.5, 1.0], fs: 17, rowH: 0.75 },
  );
  D.card(s, 5.7, 5.35, 7.03, 1.0);
  D.txt(s, 'First the light, then the number, **then** the limit.', { x: 5.95, y: 5.35, w: 6.55, h: 1.0, fontSize: 20, valign: 'middle' });
  src(s, 'All rows: red minus blue above 0, crumbs below 100 mm², morning, 4 ms. Ten shifts.', 5.7, 6.5, 7.03);

  // ═════════════════════════════ C0.6
  D.section('C0.6  Rules or a network', 'C0.6');
  s = await open(
    'C0.6',
    'When do you need a network?',
    ['We have five rules that work. A network finds its rules in examples. Let both look at the same pictures.'],
    'About 24 minutes',
    'topic6_opener',
    'Left a sheet with five rules, right a heap of photos of biscuits: rules from a person or from examples',
    `TOPIC C0.6 (1 min)
In D0 a network learned from examples. Now we can compare fairly: same belt, same camera, same 600 pictures for the test.
The network here is small (58,529 numbers) and starts from nothing. It gets pictures with the answer "tray" or "glove" and nothing else.`,
  );

  s = D.slide(
    'Title only',
    'Predict first: rules against a network',
    null,
    `THE BET (3 min)
The rules needed pictures, too: their limits come from the 60 pictures of one shift, and a person had looked at many biscuits before inventing the rule with the rubber band.
A program that calls everything good would make 180 mistakes, because 180 of the 600 pictures show bad biscuits. Write this number on the board. It is the number that everybody must beat.
Here one place on the belt is one decision, so a pair counts once: 600 pictures = 380 single good ones + 40 pairs + 180 bad ones.
Let every student write down one number for B.`,
  );
  D.txt(s, ['Test: 600 new pictures, 180 of them show a bad biscuit. **Our five rules make 2 mistakes.**', 'A small network learns from pictures with the right answer. How many does it need to be as good?'], { x: 0.6, y: 1.35, w: 12.13, h: 1.25, fontSize: 21, valign: 'middle' });
  choices(s, ['30: half a shift', '300: five shifts', '1,800: thirty shifts', 'More than 1,800'], 2.8);
  src(s, 'Whoever calls everything good makes 180 mistakes.', 0.6, 6.55);

  s = D.slide(
    'Text left',
    'The network needs many examples',
    [
      `With 30 examples it makes about ${m0('30', 'morning')} mistakes, with 600 about ${m0('600', 'morning')}, with 1,800 still ${m0('1800', 'morning')}. The rules make 2.`,
      'It must find out by itself what we put into the rules: that crumbs do not matter, that the place does not matter, that a bite does.',
      'If the rules first **cut out the biscuit** for it, it needs far fewer examples.',
      'With 1,800 examples it then makes 0 to 2 mistakes, like the rules.',
    ],
    `RESULT (4 min)
Each small dot is one training. Same recipe, but each training starts with other random numbers and shows the pictures in another random order. With fewer than 1,800 examples it also draws other pictures from our 1,800; with 1,800 all trainings have the same ones. So one network is not enough to judge a method.
Wrong of 600, five networks. 30 examples: 95 to 159. 600: 33 to 55. 1,800: 26 to 55. Behind the rules: 58 to 71, 3 to 7, 0 to 2.
Is 26 against 2 chance? Both saw the same pictures. At least 24 pictures were right for the rules and wrong for the network, at most 2 the other way round. With two equal methods this would happen less than once in 100,000 times (the test of D2.G23).
0 to 2 against 2 is no difference that we can claim. This does not prove that both are equally good: a small difference would not show in 600 pictures.
WHAT THIS DOES NOT PROVE. The network is small and starts from nothing. Networks that start with the numbers from another training often do better on new pictures (Yosinski and others, 2014). And our world is made for rules: one kind of biscuit, one belt.`,
  );
  await H.fig(s, P('topic6_examples'), 'Wrong decisions of 600 against the number of training pictures: the network falls from 121 to 40, the network behind the rules from 66 to nearly 0, the five rules make 2', {
    key: 'What you know, you can write down. **Then nobody has to learn it.**',
    src: 'Own training, programs in source/C0.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'In the sun both have a problem',
    [
      'All were made in the morning. Now they get 600 pictures from the **afternoon**.',
      `The network alone gets much worse: about ${m0('1800', 'sun')} mistakes. Always saying “good” would make 180.`,
      'The rules make 33, nearly all with burnt biscuits in the sun.',
      `If the network has seen **both kinds of light**, it makes about ${m0('1800', 'two_lights_sun')}.`,
      'More pictures from the morning did not help here.',
    ],
    `THE SUN (3 min)
Wrong of 600 in the sun with 1,800 morning pictures: 158 to 410. Two networks with nearly the same result in the morning can differ by hundreds in the afternoon, and nobody sees it before.
From 30 to 1,800 morning pictures the means are 168, 289, 203, 290, 245 and 232: up and down, no trend.
The yellow line: the same number of pictures, but half of them from the afternoon. Three networks each. Result 47 to 57.
This is the main lesson of D0.6 again: examples must come from the days on which the machine will work.
The rules are not immune either: 31 burnt ones and 2 bites passed. A person knows why (burnt in the sun is as bright as good in the shade), and can repair it: hood, or a comparison with the belt beside the biscuit. With a network one collects more pictures.
With the hood the light is as in the morning again. This helps both.`,
  );
  await H.fig(s, P('topic6_sun'), 'The same chart in the afternoon sun: the network alone stays between 170 and 290, trained in both lights it falls to 53, the network behind the rules is at about 60, the five rules make 33', {
    key: 'A rule breaks where you can see it. **A network breaks where nobody looked.**',
    src: 'Own training, programs in source/C0.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'A new wish: only smiling biscuits',
    [
      'Some biscuits look sad now. They must go. The boss has decided it.',
      'The five rules see **no difference**: same size, same light, same rubber band. All 300 sad ones pass.',
      'A person needs a new idea: find eyes and mouth, compare their places. We wrote 25 lines.',
      'The network needs **no new idea**, only new examples. The training program stays the same.',
    ],
    `THE WISH (4 min)
A new training with 30, 60, 120, 300, 600 and 1,800 examples, three networks each. Mean of wrong decisions of 600: 285, 285, 264, 34, 0, 0.3. (Guessing: 300.)
So with 600 examples it is perfect in this test, and nobody had to think about mouths.
Our rule: inside the biscuit find the dark things. The longest one is the mouth, the two largest others are the eyes. If the ends of the mouth lie nearer to the eyes than its middle, it smiles. It was right in all 2,400 pictures.
This is the real difference between the two ways: rules cost thinking, networks cost examples. Imagine the next wish: "It should look friendly." It is hard to find a rule for that.`,
  );
  await H.fig(s, P('topic6_wish'), 'Three smiling and three sad biscuits in different directions, and a table of wrong decisions of 600: five rules 300, new rule for the mouth 0, network with 30 examples 285, with 1,800 examples 0.3', {
    key: 'Rules cost **ideas**. Networks cost **examples**.',
    src: 'Own training, programs in source/C0.',
  });

  s = D.slide(
    'Text left',
    'Something that nobody thought of',
    [
      'A steel nut lies on the belt. It must not get into the tray: somebody could break a tooth.',
      'Our five rules throw all 60 nuts away: there must be **one thing with the right size**.',
      'The colour rule of the exercise lets **11 of 60** pass. Grey has no red minus blue, and the few dots that are left count as crumbs. So the place looks empty.',
      'A network with 30 examples let 9 of 60 pass in the worst case.',
    ],
    `THE NUT (2 min)
The program that lets 11 pass is the "colour rule" of the exercise: red minus blue above 0, crumbs below 100 mm² do not count, and an empty place passes. It needs both changes: with only the colour, a few dots are found, and small things get the glove. With only the limit for the crumbs, the brightness still sees the nut. In both cases no nut passes. The delivered program (brightness) sees all 60 nuts and throws them away, because they have less than 2,000 mm².
Rules and networks got the same 60 pictures with the same noise.
"I found nothing" and "there is nothing" are two different sentences. The five rules ask for exactly one thing, so an empty place gets the glove, too.
First refuse everything, then allow what is known: a good habit for every program that decides. It is no guarantee. Our third rule (at least 4,249 mm² is a pair) has a hole: it has no upper limit. A piece of orange cloth over the whole picture has 27,648 mm² and would pass as a pair. Let the class find this hole, and add a largest area.
The networks with 60 or more examples called no nut good here. This is one kind of thing in 60 pictures. It proves nothing about a screw, a wasp or a glove.
A nut BESIDE a good biscuit we have not tested. Ask the class what would happen: the few reddish pixels of the nut could count as crumbs. Real food factories have a metal detector in addition.
Another way: show the machine only good things and let it report everything that looks different. For this, there is a public collection: MVTec AD, 15 kinds of things and surfaces, training pictures without defects.`,
  );
  await H.fig(s, P('topic6_nut'), 'A steel nut and two crumbs on the belt; called a good biscuit in 60 pictures: five rules 0, colour rule 11, network with 30 examples 3.4 on average and 9 at most, with 1,800 examples 0', {
    key: '“I found nothing” does not mean **“there is nothing”.**',
    src: `Learning from good things only: ${D.cite('bergmann2019')}`,
  });

  s = D.slide(
    'Text left',
    'Often the best team: rules and a network',
    [
      'The rules do what they are good at: they **find** the thing and cut it out.',
      'The network does what is hard to write down: it **judges**.',
      `With 120 examples the mistakes fall from ${m0('120', 'morning')} to ${m0('120', 'both_morning')} of 600.`,
      'The other order works, too: a network finds the cup in a full room (C3.5), and then rules measure its middle and direction.',
    ],
    `BOTH TOGETHER (2 min)
In our test the rules cut out a square of the picture around the biscuit and make everything black that does not belong to it. No crumbs, no belt, always in the middle. They do not turn it.
Two more things are different then: the cut-out has 60 x 60 pixels, so its network has 52,385 numbers instead of 58,529, and the ends of a pair (80 pixels long) are cut off.
120 examples, five networks: 89 to 104 alone, 27 to 44 behind the rules. No overlap between the two groups.
In the sun the team is not better than the rules alone.
Do it with the class for their own idea: which part of the job can you describe in one sentence? That part is for rules. What is left is for examples.`,
  );
  await H.fig(s, P('topic6_both'), 'Camera picture, then the cut out biscuit with a black ground, then a network, then the boxing glove; bars: network alone 96 wrong, rules first and then the network 37 wrong', {
    key: 'Rules find the thing, **the network judges it.**',
    src: 'Own training, programs in source/C0.',
  });

  s = D.slide(
    'Title only',
    'Which way for which job?',
    null,
    `CHOOSING (3 min)
Read the jobs first and let the class vote with hands: rules, network, both.
Gauge: rules, if the camera stands still in front of it. If a robot walks past a hundred different gauges, a network finds them and rules read them.
Bin with a hundred kinds of parcels: network.
Ask for reasons, not for the right word. There are jobs where both ways work and the cheaper one wins.
Whoever chooses a network still needs C0.1: light and exposure are as important for it. And whoever chooses rules still needs a test with many new pictures.`,
  );
  D.table(
    s,
    [
      ['Question', 'Rules', 'Network'],
      ['Can you say in one sentence what makes a thing good?', 'yes: size, colour, shape', 'no: “it looks friendly”'],
      ['Do you control light, camera and ground?', 'yes, like at a belt', 'no, like in a kitchen or a street'],
      ['How many examples with answers do you have?', 'a few dozen', 'hundreds or many more'],
      ['Must somebody explain each decision?', 'easy: a number and a limit', 'hard'],
      ['Do you need millimetres?', 'yes, that is their strength', 'only with a step for measuring'],
      ['What happens when the wish changes?', 'a person thinks again', 'new examples, new training'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.2, 3.4, 3.53], fs: 18, rowH: 0.63 },
  );
  key(s, 'Try rules first if you control the light. **They also tell you what a network would have to learn.**', 5.95, 0.72, 20);

  s = D.slide(
    'Title only',
    'A hand is not a biscuit',
    null,
    `SAFETY (2 min)
Say this in every lesson with a moving machine.
Our program knows one question: good biscuit or not. We have not tested what it does with a hand, and nobody should try. Even a program that has learned to see hands does not protect them: it can be wrong, slow, dirty or switched off, and it does not notice this itself.
Protection comes from parts that are made and tested for this: fences, covers, light curtains, safety scanners (E3).
Emergency stop: it stops the machine now. It does not disconnect the power reliably, and somebody can reset it while you have your hand in the belt.
The middle card is the idea, not a complete procedure. Each machine has a written procedure of its own, and only trained and authorised people carry it out. A student never does.
Lock: a machine often has more than one source of energy. The main switch cuts the electricity, but not the compressed air: that has a valve of its own. EVERY source is switched off or closed, and each person who works there puts an own lock on it and keeps the key.
Stored energy: air left in a cylinder, a tight spring, a raised load, a charged capacitor. All of this must be let out or held back.
Test: "nothing moves" proves nothing. The machine can be under full power and only wait for a signal. So after locking they measure, or try to start it. Nothing may happen, and then the switch goes back to off.
In the USA the rule is OSHA 1910.147. Other countries have rules of their own; ask the person who is responsible for safety.`,
  );
  cards(
    s,
    [
      ['What this camera does', ['It finds biscuits.', 'It does not know what a hand is, and it does not notice when it is wrong.', '**It protects nobody.**'], X.S],
      ['Before anybody touches it', ['Trained, authorised people follow its written procedure: **disconnect and lock every energy** (electricity, air), let out or hold what is stored, **then test that it is really off.**', 'An emergency stop is not enough.'], X.A],
      ['What protects people', ['Fences, covers, light curtains: devices that are made and tested for this job.', 'They are separate from the program that sorts (lecture E3).'], X.OK],
    ],
    1.35,
    3.75,
    { f1: 21, f2: 19, line: 1 },
  );
  key(s, 'Nobody reaches into a running belt, **also not for the last biscuit.**', 5.35, 0.85, 22);
  src(s, `This is the idea, not a complete procedure. Rules in the USA: ${D.cite('osha1910_147')}`, 0.6, 6.4);

  // ═════════════════════════════ EXERCISE
  D.section('Exercise', '');
  s = D.slide(
    'Text left',
    'Your turn: only good biscuits',
    [
      '**Guess first,** because the first run starts by itself. The program is simple: brighter than 100 is white. More than one thing on a place, or a thing below 2,000 mm²: glove. There are crumbs.',
      '**1.** How many of the 46 good biscuits will it throw away?',
      '**2.** How many of the 6 burnt ones will end in the tray?',
      'Write both numbers down. **Then** open worlds/good_biscuits.wbt in Webots.',
    ],
    `START (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. So collect the guesses first and do not tell the result. The class has seen all the parts of the answer in C0.1 and C0.3.
Folder: webots_exercises/C0_good_biscuits. Webots R2027a and Python 3.8 or newer, no other package, no internet.
One shift takes about 40 seconds, in the fast mode a few seconds.
A red plate under a biscuit marks a mistake. Only the simulator knows the truth.
If the panel does not open in the browser: copy the address behind "Control panel:" from the console.`,
  );
  await H.fig(s, P('exercise_world'), 'The world of the exercise: belt with biscuits, camera with lamps, a red boxing glove, a tray and a bin', {
    key: 'Two guesses on paper, then open the world.',
    src: 'World made for this course, Webots R2027a.',
  });

  s = D.slide(
    'Title only',
    'You see the picture after every step',
    null,
    `THE FOUR PICTURES (2 min)
This board stands at the top of the Webots window during the whole run. It is made of the numbers with which the program really works.
In the picture: a run with own values (shift 7, threshold 90, cleaning 1 pixel, crumbs below 50 mm² do not count, smallest area 2,300 mm²).
Colours in picture 4: things that count. Grey: things that do not count. The orange cross and lines appear in the panel, not here.
Good habit for the exercise: if a decision is wrong, look for the first of the four pictures in which it already looks wrong. That is the step to repair.`,
  );
  await D.fit(s, P('exercise_board'), 0.6, 1.4, 12.13, 2.8, 'Four pictures side by side: the camera picture of a biscuit with a bite, its brightness, white and black above 90, and the found things in colour');
  H.rows(
    s,
    [
      ['1  picture', 'What the camera sends. Here you set the light and the exposure', X.S],
      ['2  number', 'Brightness, or red minus blue', X.S],
      ['3  white', 'Above the threshold. Not cleaned yet', X.T],
      ['4  things', 'After cleaning. Colour: counts. Grey: too small, does not count', X.A],
    ],
    0.6,
    4.35,
    12.13,
    0.44,
    0.06,
    2.4,
    { f1: 17, f2: 17 },
  );
  D.txt(s, 'If a decision is wrong, find the **first** picture that looks wrong.', { x: 0.6, y: 6.35, w: 12.13, h: 0.4, fontSize: 18 });

  s = D.slide(
    'Text left',
    'The control panel asks before it runs',
    [
      'It opens in your browser. Each experiment has a question. Choose an answer **before** you press Run.',
      'Below it you can move all nine values yourself.',
      'Two diagrams run along: the numbers of the last picture with your threshold, and a map with one dot for each place.',
      'Every run becomes a line in a table. **Fast** saves time.',
    ],
    `THE PANEL (1 min)
The same design as in all exercises of the course.
The values in the panel replace the nine values at the top of the program only until Webots is closed. The file never changes by itself.
In the map a dot stands for the largest thing of a place (a pair is one dot). An orange ring marks a mistake, and orange lines are the limits. A place where nothing was found is drawn in the lower left corner, and areas above 6,200 mm² at the right edge.
In the picture: experiment 2, before the run.`,
  );
  await D.fit(s, P('exercise_panel_predict'), 5.7, 1.35, 7.03, 5.4, 'Part of the control panel: experiment 2, Crumbs are not biscuits, with a question, three answers and buttons for the runs');

  s = D.slide(
    'Text left',
    'You write the rule',
    [
      'The program calls the function **decide** for each picture. It gets a **list of things**. True means tray, False means glove.',
      'Each thing has the numbers of C0.4: area, light, length, width, angle, holes, full.',
      '**Start** with experiment 5, button **2,500**. Then change decide.',
      'If nothing was found, the place passes. **When is that a mistake?**',
    ],
    `YOUR RULE (2 min)
This is experiment 10. File: controllers/inspector/inspector.py. Start with the button 2,500 of experiment 5: morning, 4 ms, red minus blue above 0, crumbs below 100 mm², no cleaning, brightness at least 100. Otherwise even a good rule fails: with the delivered values our five rules throw 38 good biscuits away. Keep these settings when you test the other shifts. Save, then reload the world or press Run.
The first two lines are the reason for many strange results in the experiments: whatever the program does not see passes. If the class finds this alone, the exercise has done its work.
The solution is in the notes of the slide "A better number beats a better limit". Do not show it.
Hint for those who are stuck: after each run the program prints its first ten mistakes with area, light and full. Print these numbers for all things and compare: which number parts good and bad?
All steps are in vision.py, in plain Python without a library, about 170 lines.`,
  );
  D.code(
    s,
    `def decide(things):
    """True: tray.  False: glove."""

    if not things:
        return True      # nothing found
    if len(things) > 1:
        return False     # crumbs, pieces?
    thing = things[0]
    return (thing.area >= SMALLEST
            and thing.light >= DARKEST)`,
    5.7,
    1.35,
    7.03,
    3.5,
    18,
  );
  D.card(s, 5.7, 5.05, 7.03, 1.5);
  D.txt(s, ['**Can you get below three mistakes in a shift?**', 'Then test the same rule in shifts 2 to 5.'], { x: 5.95, y: 5.1, w: 6.55, h: 1.4, fontSize: 20, paraSpaceAfter: 8, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Ten experiments: predict first, then run',
    null,
    `EXPERIMENTS (1 min)
Experiments 1 to 9 need no programming. In class 2, 4 and 5 are enough for one lesson. At home all ten take about an hour.
"Colour rule" on the next slides and in the README: red minus blue above 0, crumbs below 100 mm², brightness at least 100, area at least 2,500.
The lecture has already shown some results: cleaning (experiment 2), the area limit and the ten shifts (5 and 9), the rubber band (10). If the class shall find them alone, do the exercise before C0.5, or skip slides 57 to 60 until then.
The results come on the next slides. If the class does the exercise at home, stop here.
The competition: the lowest cost for shifts 1 to 5 together, with one rule for all, in the afternoon with the hood.`,
  );
  D.table(
    s,
    [
      ['No.', 'What you change', 'Question'],
      ['1, 2', 'nothing; then crumbs and cleaning', 'What happens to the two kinds of mistakes?'],
      ['3, 4', 'the threshold; then red minus blue', 'Which number can part the belt from the burnt ones?'],
      ['5, 9', 'the smallest area, in one shift and in others', 'Which of the four limits is cheapest? Also tomorrow?'],
      ['6, 7', 'the afternoon sun, and the hood', 'What helps against the sun, and against what?'],
      ['8', 'the exposure', 'Do the same limits work with other light?'],
      ['10', 'your own rule', 'Can you get below three mistakes in a shift?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.9, 5.3, 5.93], fs: 18, rowH: 0.62 },
  );
  key(s, 'Write your prediction down before you press Run. **A wrong prediction teaches the most.**', 5.95, 0.72, 20);

  s = D.slide(
    'Text left',
    'What came out: the first run',
    [
      '**28 of 46** good biscuits were thrown away: they had crumbs beside them, and crumbs were things.',
      '**4 of 6** burnt ones ended in the tray. They are as dark as the belt, so the place looked empty.',
      'The two other burnt ones got the glove **because of their crumbs**.',
      'So this program was often right for the wrong reason.',
    ],
    `FIRST RUN (2 min)
Compare with the guesses on paper. For the next lesson, after the class has run it.
The film shows places 18 to 23 of this run: a broken biscuit gets the glove, then a good one with a crumb, one with a bite, and another good one. The burnt one travels on to the tray.
28 thrown away and 5 passed (4 burnt, 1 bite): cost 28 + 50 = 78.
Ten shifts: 287 of 460 and 39 of 180.
Discuss "right for the wrong reason": how would you notice it? Only with a picture after each step, or with a biscuit without crumbs.`,
  );
  await H.fig(s, M('exercise_film'), 'Film of the first run: the boxing glove pushes good biscuits with crumbs off the belt, and a burnt biscuit travels on', {
    key: 'A right decision is not a proof of a **right reason**.',
    src: 'The program as delivered, shift 1, in the simulator.',
  });

  s = D.slide(
    'Title only',
    'What came out: crumbs, threshold, colour',
    null,
    `RESULTS, FIRST PART (3 min)
Shift 1. In brackets the sums of ten shifts (of 460 and of 180). For these many runs we stored the pictures and used the same program without the simulator; for shift 1 both ways give the same numbers.
Line by line:
Crumbs away: no good one is lost any more, but now 12 bad ones pass, all burnt ones among them.
Cleaning with 6 pixels: whole biscuits vanish, and an empty belt passes.
Threshold 60: the belt becomes one huge thing with the biscuit in it, and one huge thing passes. In shift 1 this happens on 57 of 60 places. On the three others, all with burnt biscuits, small white islands larger than a crumb are left beside it: more than one thing, so the glove. That is why 15 bad ones pass and not 18.
Threshold 140: biscuits fall into pieces.
Red minus blue finds the burnt ones, and then they pass because they are large enough! Finding is not judging.
With "at least brightness 100" they are gone. One broken one and six bites are left.`,
  );
  D.table(
    s,
    [
      ['What we changed', 'Good ones thrown away, of 46', 'Bad ones let through, of 18'],
      ['1  As delivered', '28 (287)', '5 (39)'],
      ['2  Below 100 mm² is a crumb', '**0** (0)', '12 (125)'],
      ['2  Clean with 2 pixels; with 6 pixels', '0 (0); 14 (157)', '13 (131); 15 (154)'],
      ['3  Threshold 60; 140; automatic', '0 (0); 41 (403); 0 (0)', '15 (170); 7 (79); 12 (105)'],
      ['4  Red minus blue', '0 (0)', '13 (136)'],
      ['4  The same, and at least brightness 100', '**0** (0)', '**7** (76)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.13, 3.5, 3.5], fs: 18, rowH: 0.6 },
  );
  key(s, 'Red minus blue **finds** the burnt ones. Only the second rule **throws them away**.', 5.75, 0.72, 20);
  src(s, 'A selection; all runs are in the README. Shift 1 in the simulator. In brackets: ten shifts, of 460 good and 180 bad ones.');

  s = D.slide(
    'Title only',
    'What came out: limits, sun, exposure',
    null,
    `RESULTS, SECOND PART (3 min)
Cost = thrown away + 10 x let through.
Limit: of the four buttons, 2,700 is cheapest in shift 1, and 2,800 in ten shifts. In steps of 10 mm² it is 2,790 in ten shifts (C0.5).
Sun: the colour rule saves all good ones, but in shift 3 four burnt ones lie in the sunny patch and pass. The hood brings back the numbers of the morning.
Exposure 2 ms: every biscuit is darker than 100, so all get the glove. The cost of 46 is lower than for some better-looking programs. Ask why this is no good news: the bakery sells nothing. The price is wrong then.
16 ms: two reasons for the 18 mistakes. On biscuits that are not burnt, red and blue are 255 nearly everywhere, and their difference is 0. Only the darkest spots still have some red minus blue, and these remains are small: the largest had 92 mm² (540 places). They count as crumbs, so the place looks empty. The burnt ones are still found, but with four times the light they are bright enough to pass.
1 ms with adapted limits works as well as 4 ms: brightness limit 25, cleaning 1 pixel against the dots of the noise.`,
  );
  D.table(
    s,
    [
      ['What we changed (all with the colour rule)', 'Good ones thrown away, of 46', 'Bad ones let through, of 18', 'Cost'],
      ['5  Smallest area 2,500', '0', '6', '60'],
      ['5  Smallest area 2,700; 2,800', '5; 17', '1; 0', '**15**; 17'],
      ['7  Shift 3: sun; sun with hood', '0; 0', '10; 6', '100; 60'],
      ['8  Exposure 2 ms; 16 ms', '**46**; 0', '0; **18**', '46; 180'],
      ['8  1 ms, limits adapted', '0', '6', '60'],
      ['10  Our own rule, five comparisons', '0', '0', '**0**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.13, 2.8, 2.8, 1.4], fs: 18, rowH: 0.6 },
  );
  key(s, 'The limits belong to the light. **Half the light, and every biscuit is “burnt”.**', 5.75, 0.72, 20);
  src(s, 'A selection; all runs are in the README. Shift 1 (line 7: shift 3) in the simulator. Our rule let 2 bites pass in ten shifts.');

  s = D.slide(
    'Title only',
    'What our little world leaves out',
    null,
    `LEFT OUT (1 min)
Ask first: "What would be different in a real bakery?"
Our noise is equally strong everywhere, a real camera has more of it in bright places. Our camera has no lens errors. The glove, the crumbs and the biscuits are moved by the program; no physics of falling biscuits.
The red plate under a mistake: only the simulator knows the truth. In a factory a person must check many biscuits to find out how often the machine is wrong.
The results with the network belong to this world, too.`,
  );
  H.rows(
    s,
    [
      ['The belt stops', 'A real belt often runs on: short exposure and a strong flash', X.S],
      ['Everything lies flat', 'In a real box things lie on top of each other and hide each other', X.S],
      ['One kind of biscuit', 'Real things of one kind differ more, and new kinds come', X.OK],
      ['No dust, no flour', 'A dirty lens changes every number, a little more each day', AMB],
      ['The truth is known', 'In a factory a person has to look at many biscuits to count the mistakes', X.T],
    ],
    0.6,
    1.35,
    12.13,
    0.84,
    0.1,
    3.5,
    { f1: 19, f2: 18 },
  );
  key(s, 'The numbers belong to this world. **The order of the steps is the same everywhere.**', 6.12, 0.58, 19);

  // ═════════════════════════════ WRAP-UP
  D.section('Wrap-up', '');
  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `TAKE HOME (2 min)
Cover the right side and let the class say one sentence for each topic. Then compare.`,
  );
  H.takeaway(
    s,
    [
      ['C0.1', 'A picture is a table of numbers. **Half of the program is the light.**', X.S],
      ['C0.2', 'A threshold is one comparison. If none works, **look for a better number**, not for a better threshold.', X.S],
      ['C0.3', 'Shrink and grow remove dots, grow and shrink fill gaps. **Every cleaning takes something away.**', X.OK],
      ['C0.4', 'A few numbers describe a thing. Choose those that stay the same **when it is turned**.', X.T],
      ['C0.5', 'Every limit makes two kinds of mistakes. **Count both on many examples**, and ask what they cost.', AMB],
      ['C0.6', 'Rules cost ideas, networks cost examples. **Often they work together.**', X.A],
    ],
    0.8,
    0.9,
  );

  H.quiz(
    [
      {
        name: 'calculate',
        ask: [
          'Nine neighbours have the numbers 70, 68, 71, 255, 69, 70, 72, 66 and 69. What are the mean and the median?',
          'One pixel shows 0.5 mm × 0.5 mm. A coin has 1,520 white pixels. What is its area?',
          'A pixel at an edge has 90. The ground has 50, the thing 130. Which part of the pixel belongs to the thing?',
          'A limit throws away 30 good parts and lets 4 bad ones pass. Another one: 10 and 7. A bad one costs 5, a good one 1. Which limit is cheaper?',
        ],
        notes: 'CHECK YOURSELF (3 min)\nAlone, with pencil and paper, then compare with your neighbour. The way to the answers is in the notes of the slide with the answers.',
      },
      {
        name: 'explain',
        ask: [
          'A program finds black screws on a white table. In the evening it finds one huge screw. What has happened, and what do you change first?',
          'You shrink and then grow a picture of a comb. What is left of it?',
          'Why does the automatic threshold give a useless picture of an empty belt?',
          'A friend wants to sort old photos into “funny” and “not funny”. Rules or a network? Why?',
        ],
        notes: 'CHECK YOURSELF (2 min)\nThese questions have more than one good answer. Ask for the reason.',
      },
    ],
    [
      'Mean 810 / 9 = 90. In order 66 68 69 69 **70** 70 71 72 255: median 70.',
      '1,520 × 0.25 mm² = 380 mm². The factor is 0.5 × 0.5.',
      '(90 − 50) / (130 − 50) = 0.5: half of it.',
      '30 + 4 × 5 = 50 against 10 + 7 × 5 = 45: the second one.',
      'Less light: the table is below the threshold now, too. **Change the light first**: a fixed lamp. Or an automatic threshold.',
      'The back of the comb. The teeth are thinner than the window and do not come back.',
      'It always parts the pixels into two groups. With one hill it cuts through the noise.',
      'A network, with many examples. Nobody can say in numbers what is funny, and people do not agree either.',
    ],
    `ANSWERS (2 min)
1: 70 + 68 + 71 + 255 + 69 + 70 + 72 + 66 + 69 = 810.
2: a coin of 22 mm has 380 mm². Common mistake: 1,520 x 0.5 = 760.
4: with a price of 1 for both: 34 against 17, the second one, too. With a price of 10: 70 against 80, then the first one.
5: "Black" was "below the threshold". In the evening everything is below it. Also right: check whether the area is possible for a screw.
6: exactly true only if the window is wider than the teeth and thinner than the back.
7: ask whether the two means are far apart.`,
  );

  D.terms(
    [
      ['Pixel, brightness', 'One small square of a picture; how bright it is, here from 0 to 255.', 'C0.1'],
      ['Histogram', 'A chart that shows how many pixels have which number.', 'C0.1'],
      ['Exposure', 'The time in which the camera collects light for one picture.', 'C0.1'],
      ['Threshold', 'A number that parts the pixels: above it white, below it black.', 'C0.2'],
      ['Mask, binary image', 'A picture with only two values: belongs to the thing or not.', 'C0.2'],
      ['Hue, saturation, value', 'Which colour, how strong, how bright.', 'C0.2'],
      ['Noise', 'Small random changes of the numbers from picture to picture.', 'C0.3'],
      ['Filter', 'A calculation that gives each pixel a new number from its neighbours.', 'C0.3'],
      ['Median', 'The number in the middle, after all are put in order.', 'C0.3'],
      ['Erosion, dilation', 'Shrink and grow: take away or add one layer of pixels at the rim.', 'C0.3'],
      ['Opening, closing', 'Shrink then grow removes dots. Grow then shrink fills gaps.', 'C0.3'],
      ['Connected component', 'White pixels that hang together: one thing.', 'C0.3'],
      ['Feature', 'A number that describes a thing, for example its area.', 'C0.4'],
      ['Centroid', 'The middle of a thing: the mean of the places of all its pixels.', 'C0.4'],
      ['Convex hull', 'The rubber band around a thing.', 'C0.4'],
      ['Edge', 'A place where the brightness jumps from one pixel to the next.', 'C0.4'],
      ['Hough transform', 'Points vote for all lines or circles on which they could lie.', 'C0.4'],
      ['Calibration (scale)', 'Measuring how many millimetres one pixel shows at a given height.', 'C0.5'],
    ],
    `WORDS
For reading at home, no time in the lesson.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['szeliski2022', 'Book on computer vision, free to read'], ['steger2018', 'Book on inspection: light, lenses, programs'], ['opencv_imgproc', 'Tutorials with programs']] },
      { head: 'White or black, colour', ids: ['otsu1979', 'bradley2007', 'smith1978'] },
      { head: 'Cleaning and things', ids: ['huang1979', 'haralick1987', 'rosenfeld1966', 'suzuki1985', 'vincent1991', 'hipr2'] },
      { head: 'Shape, edges, votes', ids: ['hu1962', 'andrew1979', 'canny1986', 'hough1962', 'duda1972', 'kimme1975', 'hart2009', 'lewis1995'] },
      { head: 'Measuring and lines', ids: ['tabatabai1984', 'steger1998', 'jcgm106-2012', 'jcgm100-2008', 'emva1288'] },
      { head: 'Factories, networks, safety', ids: ['holland1980', 'baumann1982', 'bergmann2019', 'yosinski2014', 'pytorch_adamw', 'osha1910_147'] },
      { head: 'Pictures, numbers and tools', lines: ['Made for this course: source/C0 and webots_exercises/C0_good_biscuits. The biscuits are invented. The numbers describe no product.'] },
    ],
    `SOURCES
Opened and read in the parts that we use: Bradley and Roth, Duda and Hart, Haralick and others, the patent of Hough, JCGM 106, the OpenCV tutorials, the PyTorch page, HIPR2.
Only the abstract or the page of the publisher: Holland and others, Baumann and Wilmshurst, Yosinski and others, Canny, Huang and others, Kimme and others, Steger (1998), the book by Steger and others, EMVA 1288, the page of MVTec AD.
Only the record of the paper (title, authors, journal, pages): Otsu, Hu, Rosenfeld, Suzuki, Smith, Hart, Andrew, Vincent, Tabatabai, Bergmann. Their methods are described here after the OpenCV documentation and the books named above.
In the pictures: edges, votes and thresholds are calculated by our own programs.`,
  );

  // ═════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['C0.G1', 'Filters as small tables', 'Weighted sums, noise, and why one can split them'],
      ['C0.G2', 'The automatic threshold', 'Between and within: the derivation, and where it fails'],
      ['C0.G3', 'Thin edges after Canny', 'Smooth, measure, thin, two limits'],
      ['C0.G4', 'Shrink and grow as sets', 'Definitions, distances, and cutting pairs apart'],
      ['C0.G5', 'Middle, spread, direction', 'Moments and the ellipse with the same spread'],
      ['C0.G6', 'Votes for lines and circles', 'The table of votes, and how to save votes'],
      ['C0.G7', 'Comparing with a template', 'Normalised correlation, and what turning does to it'],
      ['C0.G8', 'The colour formulas', 'From RGB to hue, and when hue is only noise'],
      ['C0.G9', 'Light, lens and time', 'Focal length, moving belts, flash'],
      ['C0.G10', 'Uncertainty and margin', 'How good is a measurement, and where to put the limit'],
      ['C0.G11', 'Thin lines and scratches', 'Closing minus picture'],
    ],
    `GO DEEPER
For self-study, or for a course with more time. Each item starts with a sentence that says what you get. Needed: sums, variance, sine and cosine, matrices for G1 and G5.`,
  );

  // ───────────── G1
  s = D.deep(
    'C0.G1',
    'Text left',
    'One recipe, three different filters',
    [
      '//Here you see that blurring and finding edges are the same calculation with other weights.//',
      'Lay a small table w over the neighbours, multiply number by number, and add.',
      '**All weights 1/9:** the mean of nine.',
      '**More weight in the middle:** a softer blur with fewer artefacts.',
      '**Minus on the left, plus on the right:** the answer is 0 where nothing changes. This is a filter for edges.',
    ],
    `LINEAR FILTERS
f is the picture, g the result, w the weights. Strictly, this sum is called correlation. Convolution turns the table by 180 degrees first. For symmetric tables there is no difference, and the convolutional networks of D0 calculate a correlation, too.
Check one number: the upper left answer of the mean is (8 x 69 + 100) / 9 = 72.4.
Third table (Sobel): the sum of its weights is 0, so a constant picture gives 0. The division by 8 gives the change per pixel.
In a convolutional network the weights are not chosen by a person but learned (D0.5).
The median is no such filter: nobody can write it as a weighted sum with fixed weights.
At the border of the picture neighbours are missing. Programs copy the border, mirror it, or leave it out. This is a frequent reason for strange numbers at the edge of a picture.`,
  );
  await H.fig(s, P('G1_weights'), 'A small picture of numbers with one wrong value, three tables of weights, and their answers: mean, weighted mean and change', {});
  H.formula(s, 'C0_eq_g1_sum', null, 5.7, 5.55, 7.03, 0.95, { fs: 20 });
  src(s, `More: ${D.cite('szeliski2022')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C0.G1',
    'Title only',
    'Split the table, and count the work and the noise',
    null,
    `SEPARABLE FILTERS AND NOISE
Splitting: (column) x (row) gives the table. So first filter all rows with 1 2 1, then all columns. This is possible if the matrix of the weights has rank 1.
Noise: if the noise of the pixels is independent with standard deviation sigma, the variances add with the squares of the weights. For the mean of n numbers this gives sigma / sqrt(n) (A0.5).
1 2 1: the sum of the squares is (1 + 4 + 1)² / 256 = 36 / 256, its root 0.375. 3.5 x 0.375 = 1.31.
Measured with made noise of 3.50: 1.16, 1.31, 0.70. In the pictures of our exercise the mean of nine gave 1.13: its noise is rounded and each colour is noisy by itself.
For a mean of any size there is an even faster way: a table of sums (Bradley and Roth use it): four look-ups for each pixel.`,
  );
  H.formula(s, 'C0_eq_g1_split', 'Two passes with three weights give the same result as one pass with nine.', 0.6, 1.35, 12.13, 1.35, { fs: 21, split: 7.6, size: 18 });
  H.formula(s, 'C0_eq_g1_noise', 'σ: noise before the filter. The squares of the weights decide how much is left.', 0.6, 2.85, 12.13, 0.95, { fs: 22, split: 5.2, size: 18 });
  D.table(
    s,
    [
      ['Filter', 'Multiplications for each pixel', 'The same, split', 'Noise 3.5 becomes (formula)', 'Measured'],
      ['mean 3 × 3', '9', '6', '1.17', '1.16'],
      ['1 2 1 in both directions', '9', '6', '1.31', '1.31'],
      ['mean 5 × 5', '25', '10', '0.70', '0.70'],
      ['any table 15 × 15 that can be split', '225', '30', '', ''],
    ],
    { x: 0.6, y: 4.0, w: 12.13, colW: [3.9, 2.4, 1.83, 2.4, 1.6], fs: 16, rowH: 0.46 },
  );
  src(s, 'Own calculation with 12,288 random numbers.');

  // ───────────── G2
  s = D.deep(
    'C0.G2',
    'Text left',
    'Two groups as different as possible',
    [
      '//Here you get the formula behind the automatic threshold, and the reason why it is so short.//',
      'A threshold T parts the pixels into two groups with the shares w₀, w₁ and the means μ₀, μ₁.',
      'The spread of all pixels has two parts: **within** the groups and **between** them.',
      'Their sum does not depend on T. So the T with the smallest spread within is the T with the largest spread between.',
      'The second one needs only shares and means.',
    ],
    `OTSU
Variance split: sigma² = sum over the groups of w_k (sigma_k² + (mu_k - mu)²). With mu = w0 mu0 + w1 mu1 the second part becomes w0 w1 (mu1 - mu0)².
Check with the numbers of the picture: 0.905 x 0.095 x (131.6 - 68.7)² = 0.0860 x 3,956 = 340. Within: 21. Together 362 (rounding).
The method: go through T = 0 ... 254 and keep two running sums (number of pixels, sum of their values). So 255 steps, however large the picture is.
Otsu's original paper (1979) also uses the ratio between / total as a measure of how good the parting is: here 340 / 362 = 0.94. For the burnt biscuit it is much smaller. This ratio is the missing "I do not know".
If all pixels have the same number, there are no two groups and no formula. A program needs an answer for this case, too: ours returns this number, and nothing is white.
Otsu's threshold is the best one in this sense only. If the two hills have very different widths or shares, the valley lies elsewhere.`,
  );
  await H.fig(s, P('G2_variance'), 'Belt share 0.905 and mean 68.7, biscuit share 0.095 and mean 131.6; the variance 362 consists of 340 between the groups and 21 within', {});
  H.formula(s, 'C0_eq_g2_parts', null, 5.7, 4.65, 7.03, 1.05, { fs: 19 });
  H.formula(s, 'C0_eq_g2_best', null, 5.7, 5.8, 7.03, 0.7, { fs: 18 });
  src(s, `${D.cite('otsu1979')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C0.G2',
    'Text left',
    'How small may the thing be?',
    [
      'If the thing covers only a tiny share p of the picture, the right threshold gives a small w₁, and the part “between” is small, too.',
      'We made pictures with two clean hills at 69 and 142 and made the thing smaller and smaller.',
      'Down to 0.2% of the picture the threshold stays near 83. At 0.1% it falls into the hill of the ground.',
      'With more noise this happens earlier. **Remedy:** look only at the region in which the thing can be.',
    ],
    `SMALL THINGS
Two normal distributions, with standard deviation 3.5 for the ground and 8 for the thing, twenty made pictures for each share. The line shows lowest and highest answer.
Why does the threshold lie at 83 and not in the middle at 105? Between the hills there is nothing, so all thresholds there are equally good. Our program takes the first best one. OpenCV may give another number of the same empty valley.
With 0.1% it is better for the criterion to cut the large hill into two halves: between = 0.25 x (difference of the halves)². For a normal distribution the halves are 1.6 sigma apart: 0.25 x (1.6 x 3.5)² = 7.8. The small thing gives 0.001 x 73² = 5.3. So the cut through the ground wins. With 0.2% it is 10.6, and the thing wins. The calculation compares only two thresholds and is no exact border, but it fits the experiment.`,
  );
  await H.fig(s, P('G2_share'), 'The chosen threshold for shares from 0.1% to 20%: near 83 everywhere, only at 0.1% it falls to 69', {
    key: 'It fails when p · 73² is smaller than 0.25 · (1.6 σ)², here below about 0.15%.',
    src: 'Own calculation, twenty made pictures for each share.',
    fs: 16,
  });

  // ───────────── G3
  s = D.deep(
    'C0.G3',
    'Title only',
    'Four steps to thin lines',
    null,
    `CANNY
First sentence for the reader: four simple steps turn the thick, uncertain edges into lines that are one pixel wide.
Numbers of this picture (blur with sigma 0.8, limits 5 and 10 steps per pixel): 796 pixels lie above 5 before thinning. After thinning 236 lie above 5, and 230 of them above 10. In this easy picture all 230 strong ones are the result: the 6 weak ones touch no strong one.
1. Smooth, because differences make noise larger. 2. Direction: the gradient points across the edge, towards the brighter side.
3. Thinning: compare each pixel with its two neighbours along the gradient, keep it only if it is the largest.
4. Two limits: above the high one it is an edge. Between the two only if it is connected with an edge. This is called hysteresis. With one limit, a line of changing strength falls into dashes.
Details for those who want to repeat it: the two g come from the third filter of G1 (divided by 8) and the same filter turned by 90 degrees, m is the root of the sum of squares, a pixel stays if it is at least as large as both neighbours, and "connected" means one of 8 neighbours, also over a chain of weak pixels.
In OpenCV the function has the two limits minVal and maxVal. Its gradient is not divided by 8, and the size is |gx| + |gy| if you do not ask for the root. So limits cannot be copied from here to there.
Canny derived the shape of the best filter for a step in noise (1986). We cite the paper by its record; the four stages are described here after the OpenCV tutorial.`,
  );
  D.txt(s, '//Here you see how thick, uncertain edges become lines that are one pixel wide.//', { x: 0.6, y: 1.25, w: 12.13, h: 0.45, fontSize: 17 });
  await D.fit(s, P('G3_stages'), 0.6, 1.75, 12.13, 3.4, 'Four pictures of the biscuit: size of the jump, after thinning, with two limits, and the final thin lines');
  H.formula(s, 'C0_eq_g3_size', 'The two g: change to the right and downwards (third filter of G1). m: size of the jump. α: its direction.', 0.6, 5.3, 12.13, 1.0, { fs: 21, split: 6.6, size: 17 });
  src(s, `${H.cites('canny1986', 'opencv_imgproc')}. Gradients and corners: C3.G2.`, 0.6, 6.45);

  // ───────────── G4
  s = D.deep(
    'C0.G4',
    'Title only',
    'Shrink and grow, written with sets',
    null,
    `MORPHOLOGY AS SETS
First sentence for the reader: with sets the properties of opening and closing follow in a few lines.
A: the set of white pixels. B: the window, a set of offsets that contains (0, 0) and is symmetric here. B_z: the window moved to z.
Erosion: all places where the whole window fits into A. Dilation: all places where the window touches A.
For a window that is not symmetric, the dilation needs the reflected window, otherwise opening and closing would shift the picture. Books use different signs here, so read their definition first.
Opening is the union of all windows that fit into A: A o B = union of B_z with B_z in A. From this follows at once: it is contained in A, and doing it twice changes nothing: every window that fits into A also fits into A o B.
Closing is the opening of the background: (A closed)^c = A^c o B.
We checked the second property with all 600 pictures of the ten shifts: 600 of 600 the same.
Haralick and others (1987) prove these properties also for grey pictures; there erosion is the minimum and dilation the maximum of the window.`,
  );
  D.txt(s, '//Here you see why opening twice is the same as opening once, and what this is good for.//', { x: 0.6, y: 1.25, w: 12.13, h: 0.45, fontSize: 17 });
  H.formula(s, 'C0_eq_g4_sets', '**Shrink:** the window fits into the thing.\n**Grow:** the window touches the thing.', 0.6, 1.8, 12.13, 1.1, { fs: 21, split: 7.9, size: 17 });
  H.formula(s, 'C0_eq_g4_open', '**Opening** only takes away, **closing** only adds.', 0.6, 3.05, 12.13, 1.1, { fs: 21, split: 7.9, size: 17 });
  H.formula(s, 'C0_eq_g4_same', '**Doing it twice changes nothing.** Checked with 600 pictures: 600 times the same.', 0.6, 4.3, 12.13, 0.95, { fs: 22, split: 5.6, size: 17 });
  key(s, 'An opening is the union of all windows that fit into the thing. So choose the window like a **sieve**: what is smaller falls through.', 5.45, 0.9, 18);
  src(s, `${D.cite('haralick1987')}`, 0.6, 6.5);

  s = D.deep(
    'C0.G4',
    'Title only',
    'Cutting two biscuits apart with distances and water',
    null,
    `DISTANCE AND WATERSHED
1. For each white pixel: how far is the next black one? This is the distance picture. Its peaks are the middles of round things.
2. All pixels above 0.7 times the highest distance: two islands for a pair, one for a single biscuit.
3. Turn the landscape upside down: the peaks become valleys. Let water rise from the two valleys. Where the two lakes meet, there is the cut. The method is called watershed. (Books build a wall of one pixel there. Our program gives each pixel to the lake that reaches it first.)
Our results: 40 of 40 pairs were cut into two, all 560 single biscuits stayed one piece. Middle of the parts: 0.30 ± 0.25 mm away from the truth, 1.0 mm in the worst case.
Before step 1 we grow and shrink once, because each small black hole makes the distances around it small and can make extra peaks.
A trap we fell into: the function watershed of OpenCV works with the differences between the colours of neighbours, not with the heights of a landscape. With the distance picture as input the middles of the parts were wrong by 11.5 mm on average (27 mm at worst). So we wrote the flooding ourselves (15 lines, a queue ordered by height).
Vincent and Soille (1991) gave a fast algorithm for the flooding.
Factor 0.7: with a too low value a pair keeps one island, with a too high one a single biscuit with an uneven rim can get two.`,
  );
  await D.fit(s, P('G4_distance'), 0.6, 1.35, 12.13, 3.2, 'Four pictures: a pair of biscuits, the distance to the belt as brightness, two peaks, and the two parts in different colours');
  H.rows(
    s,
    [
      ['1  Distance', 'How far is each white pixel from the next black one? The middles become peaks', X.S],
      ['2  Peaks', 'Everything above 0.7 times the highest distance: two islands, two biscuits', X.T],
      ['3  Flood', 'Water rises from both islands, now valleys. Where the two lakes meet, we cut', X.A],
    ],
    0.6,
    4.7,
    12.13,
    0.46,
    0.07,
    2.2,
    { f1: 16, f2: 16 },
  );
  src(s, `40 of 40 pairs parted, 560 of 560 single ones left whole. Method: ${D.cite('vincent1991')}`, 0.6, 6.45);

  // ───────────── G5
  s = D.deep(
    'C0.G5',
    'Text left',
    'Direction from three numbers',
    [
      '//Here you see how three sums over the pixels give the direction, the length and the width.//',
      'xx: spread to the right, yy: spread downwards, xy: do both grow together?',
      'Turn the axes until xy is 0. This angle is the direction.',
      'The two spreads along the new axes are λ₁ and λ₂. For a filled ellipse the full axis is **4 √λ**.',
      'A round thing has xx = yy and xy = 0: no direction is better than another.',
    ],
    `SECOND MOMENTS
The three numbers form the matrix [[xx, xy], [xy, yy]], the covariance matrix of the places. Its eigenvectors are the axes, its eigenvalues the spreads.
Check: 2 x 59 / (469 - 106) = 0.325, arctan 18.0 degrees, half of it 9.0. Rows count downwards, so this angle turns clockwise, as in the picture. The exercise counts the other way (counter-clockwise): there the same pair has -9.0 degrees. In a program use 0.5 x atan2(2 xy, xx - yy), with a minus before 2 xy for counter-clockwise angles: it finds the right quarter, the plain arctan does not.
A pixel is a small square and not a point. This adds 1/12 to xx and to yy; the exercise does it, and for things with many pixels it hardly matters.
4 times the root: for a filled circle with radius r the variance in one direction is r²/4, so r = 2 sqrt(lambda), and the diameter is 4 sqrt(lambda).
The pair: lambda1 = 478, 4 x sqrt(478) x 1.5 mm = 131 mm. The real length is 120 mm. Two circles are not an ellipse.
Sums of this kind are older than computers. Hu (1962) built seven combinations of higher moments that stay the same when the shape is moved, turned or scaled.
All sums can be kept while the picture is read once, row by row.`,
  );
  await H.fig(s, P('G5_moments'), 'A pair of biscuits with the ellipse of the same spread; xx 469, yy 106, xy 59, angle 9.0 degrees clockwise, length 131 mm, width 59 mm', {});
  H.formula(s, 'C0_eq_g5_angle', null, 0.6, 5.1, 4.85, 1.4, { fs: 21 });
  H.formula(s, 'C0_eq_g5_length', null, 5.7, 5.1, 7.03, 1.4, { fs: 18 });
  src(s, `${D.cite('hu1962')}`, 5.7, 6.55, 7.03);

  // ───────────── G6
  s = D.deep(
    'C0.G6',
    'Text left',
    'Each point becomes a curve',
    [
      '//Here you see the table in which the votes are counted.//',
      'A line is described by its distance d from the middle and the direction θ of its normal.',
      'One point lies on many lines: for each θ there is one d. In the table this is a **curve**.',
      'Points on one line give curves that meet in **one cell**. The cell with most votes is the line.',
      'Why not y = ax + b? A vertical line would need a = ∞.',
    ],
    `HOUGH FOR LINES
Our table: 360 directions (every half degree), distances from the middle of the picture in steps of one pixel. 116 points x 360 directions = 41,760 votes.
The best cell has 47 votes at 36.5 degrees. We take a weighted mean of 13 neighbouring directions, 33.5 to 39.5 degrees: 37.06 degrees, or 6.37 bar. The weight is not the number of votes, but only what is above 60% of the best cell (votes minus 28.2, never below 0). With the votes themselves as weights it would be 36.69 degrees, because weak neighbours pull too much.
Which end is the tip? Each dark point has a distance from the middle along the line, plus on one side and minus on the other. We add them all. The sign of the sum shows the longer side of the needle.
Hough's patent (1962) used slope and intercept. Duda and Hart (1972) introduced angle and radius, so the table is bounded.
Cell size is a trade: too fine, and the points of one line fall into neighbouring cells; too coarse, and two lines become one. Another way to a finer answer: after the voting, fit the line again to the points that voted for it (least squares).
Weak side: long lines win against short ones because they have more points. Regular patterns vote for lines that nobody drew.
RANSAC is a relative: it draws a few points by chance, proposes a line and counts who agrees (D1).
Hart (2009) tells how the method was invented.`,
  );
  await H.fig(s, P('G6_votes'), 'Left a gauge with 116 dark points of the needle; right the table of votes: many curves that meet in one point with 47 votes', {});
  H.formula(s, 'C0_eq_g6_line', null, 5.7, 5.4, 7.03, 0.95, { fs: 22 });
  src(s, `${H.cites('hough1962', 'duda1972', 'hart2009')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C0.G6',
    'Title only',
    'Circles: a hint saves 89 of 90 votes',
    null,
    `HOUGH FOR CIRCLES
With a known radius r each rim point votes for all middles at distance r: a circle in the table. The gradient at the rim points towards the biscuit, because the biscuit is brighter. (We use the white picture, made a little smoother.) So one vote at (x, y) + r times the unit gradient is enough.
286 x 90 = 25,740 votes without the hint, 286 with it. The peaks are clearer, too.
In practice one votes for a small region instead of one cell, because the direction of the gradient has an error: we blur the table before we look for peaks.
Unknown radius: a third dimension, or vote along the whole ray of the gradient and find the radius in a second step. The method "gradient" of OpenCV does this.
Results for all 600 places: second peak divided by first: pairs 0.67 to 1, broken ones at most 0.27, others at most 0.07. (For the second peak everything within 14 pixels of the first one is wiped out.)
Kimme, Ballard and Sklansky published an early method for circles in 1975. Duda and Hart had sketched the idea in 1972.`,
  );
  await D.fit(s, P('G6_circles'), 0.6, 1.35, 12.13, 3.2, 'Four pictures: rim points of a pair, votes on whole circles, votes with the help of the edge direction, and the result with two middles');
  H.formula(s, 'C0_eq_g6_circle', '(a, b): the middle that gets the vote. The two g: direction in which the picture becomes brighter. r: the known radius.', 0.6, 4.75, 12.13, 1.2, { fs: 21, split: 6.2, size: 17 });
  src(s, `Votes for circles: ${D.cite('duda1972')}; ${D.cite('kimme1975')}. Pictures: own calculation.`, 0.6, 6.15);

  // ───────────── G7
  s = D.deep(
    'C0.G7',
    'Text left',
    'A score that ignores the light, but not the angle',
    [
      '//Here you see how a stored piece is compared with a picture, and when this fails.//',
      'Subtract the mean of both pieces, multiply pixel by pixel, add, and divide by the two spreads. The score is 1 for “the same”.',
      'More light multiplies all numbers, or adds to them. **The score does not change.**',
      'Turning is different: 10° cost little, 30° cost nearly half of the score.',
      'So one stores many turned pieces, or turns the picture first (G5).',
    ],
    `TEMPLATE MATCHING
The name: normalised cross-correlation. It is the correlation coefficient of statistics.
Invariance: f -> a f + b with a > 0 leaves the score unchanged. Full pixels (255) break this. A piece without any pattern has a spread of 0, and there the score is not defined.
Our numbers with a piece from the middle of a face, searched in a second picture that is turned: 0.93 for the second picture of the same biscuit (new noise), 0.86 at 10 degrees, 0.51 at 30, 0.41 at 40, 0.59 at 180. Between 60 and 120 degrees it rises again: the mouth then lies over other dark places. High scores are no proof.
Cost: size of the picture x size of the piece. Programs make a small picture first, search there, and refine only near the best places (image pyramid). Lewis (1995) shows how to calculate the sums below the root quickly; the link leads to a longer version of the paper by the author.
In the OpenCV function matchTemplate this is the method TM_CCOEFF_NORMED.`,
  );
  await H.fig(s, P('G7_template'), 'A stored piece of a face, the same face turned by 10 and 40 degrees, and the score over the angle: from 0.93 down to 0.41 at 40 degrees, up to 0.72 at 90 degrees', {});
  H.formula(s, 'C0_eq_g7_score', null, 5.7, 5.35, 7.03, 1.1, { fs: 18 });
  src(s, `${D.cite('lewis1995')}. Numbers: own calculation.`, 5.7, 6.55, 7.03);

  // ───────────── G8
  s = D.deep(
    'C0.G8',
    'Text left',
    'Hue: an angle that can be pure chance',
    [
      '//Here you calculate a hue by hand and see when you must not trust it.//',
      'Good biscuit: 183, 150, 92. Largest 183, smallest 92, difference 91. So S = 91 / 183 = 0.50, and H = 60° × (150 − 92) / 91 = 38°.',
      'For a **dark** or a **grey** thing the difference is small. Then noise of a few steps turns the angle.',
      'A nearly grey thing (150, 152, 155) has a hue of 216° ± 82°. That is chance. So ask for S and V before you use H.',
    ],
    `HSV
If green is the largest: H = 120 + 60 x (B - R)/(max - min). If blue is: 240 + 60 x (R - G)/(max - min). Negative angles get +360.
Value: V = max = 183, as a part of the full scale 183 / 255 = 0.72.
Two special cases: for black (max = 0) one sets S = 0. For grey (max = min) there is no hue at all; programs write 0.
The noise is the same in all lines of the picture: 6 steps for each colour. The spread of the hue is roughly 60 degrees x 6 x sqrt(1.5) / (max - min), as long as it is small: for the good biscuit 60 x 7.3 / 91 = 4.8 degrees, measured 5.0.
Angles need care: the mean of 350 and 10 is 0, not 180. We used the circular mean.
An alternative without angles: red minus blue, or the colours divided by their sum. These numbers stay well-behaved near grey.
In OpenCV with 8 bits: H from 0 to 179.`,
  );
  await H.fig(s, P('G8_hue'), 'Spread of the hue with the same noise: good biscuit 38 plus or minus 5 degrees, belt 222 plus or minus 8, burnt 29 plus or minus 14, burnt with a quarter of the light 31 plus or minus 61, steel nut 216 plus or minus 82', {});
  H.formula(s, 'C0_eq_g8_hsv', null, 5.7, 5.0, 7.03, 1.2, { fs: 13.5 });
  src(s, `${D.cite('smith1978')}`, 5.7, 6.55, 7.03);

  // ───────────── G9
  s = D.deep(
    'C0.G9',
    'Text left',
    'Which lens do I have to buy?',
    [
      '//Here you calculate a lens, an exposure and a flash for our belt.//',
      'The **field** is what the camera must see: 192 mm. The sensor is 5 mm wide, the camera hangs 400 mm above the biscuits.',
      'Equal triangles on both sides of the lens give the **focal length** f: about 10 mm.',
      'A shorter f sees more and bends lines more. A longer f needs more distance, and heights disturb less.',
    ],
    `LENS
Derivation: image distance b, object distance g = 400 mm. Size ratio: sensor / field = b / g. Lens equation 1/f = 1/g + 1/b. Together f = g x sensor / (field + sensor) = 400 x 5 / 197 = 10.2 mm.
Then take the next lens that exists in the catalogue (often 8, 12 or 16 mm) and change the distance.
How many pixels? Rule of thumb: the smallest thing that you want to see should cover several pixels, for example 3 to 5. Our smallest thing is the bite, about 15 mm wide: 10 pixels. Fine for area, poor for tiny cracks.
Depth of field: a smaller opening makes a larger range sharp, and needs more light.
Telecentric lenses show a thing in the same size within a certain range of heights. They are at least as wide as the field, so they are large and expensive.
Steger and others explain all this in their first chapters.`,
  );
  await H.fig(s, P('G9_lens'), 'Drawing of a sensor of 5 mm, a lens and a field of 192 mm at a distance of 400 mm; rays cross in the lens', {});
  H.formula(s, 'C0_eq_g9_lens', null, 5.7, 5.15, 7.03, 1.2, { fs: 17 });
  src(s, `More: ${D.cite('steger2018')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C0.G9',
    'Title only',
    'A moving belt, and a flash that beats the sun',
    null,
    `SMEAR AND FLASH
The pictures: one good biscuit, moved by a program during the exposure.
Rule: the smear should stay below about half a pixel, better a fifth. A fifth of a pixel here: 0.3 mm. At 0.4 m/s this needs 0.3 / 400 = 0.75 ms.
Then more than five times as much light is needed as with 4 ms (4 / 0.75 = 5.3). This is why inspection lamps are so strong, and why they flash.
Flash against the sun: the camera adds the light of the lamp and the light of the sun. At 4 ms the sun adds 216 - 142 = 74 steps to a good biscuit. A flash that gives the light of 4 ms in 0.1 ms is 40 times as strong and leaves the biscuit at 142. The camera must be open for these 0.1 ms only, at the same moment. Then the sun has 0.1 ms, too: 74 / 40 = 1.9 steps, less than the noise. If the camera stays open for 4 ms, the flash does not help: the sun adds its 74 steps as before.
This is a calculation, not a test. In the sun red is nearly full (254), so the real share of the sun is a little larger than 74.
The trigger: a light barrier or the counter of the belt tells camera and flash when the biscuit is there.
Rolling shutter: many cheap cameras expose one row after the other. Then a moving thing is bent. For belts one buys a global shutter.
SAFETY: strong flashes can disturb people and can trigger seizures in some of them. Put a cover around them.`,
  );
  await D.fit(s, P('G9_smear'), 0.6, 1.3, 12.13, 3.2, 'The same biscuit with 0.5, 4, 8 and 40 milliseconds of exposure while the belt moves at 0.4 metres per second: sharp, slightly soft, soft, unreadable');
  H.formula(s, 'C0_eq_g9_smear', 'v: speed of the belt. t: exposure', 0.6, 4.6, 12.13, 0.8, { fs: 20, split: 7.6, size: 16 });
  D.table(
    s,
    [
      ['Good biscuit', 'Lamp', 'Sun adds', 'Together'],
      ['4 ms, lamp always on', '142', '74', '216'],
      ['0.1 ms (camera and flash), same amount of light', '142', '**2**', '**144**'],
    ],
    { x: 0.6, y: 5.5, w: 12.13, colW: [6.13, 2, 2, 2], fs: 16, rowH: 0.36 },
  );
  src(s, 'Own calculation with the measured brightness of a good biscuit in the shade and in the sun.', 0.6, 6.72);

  // ───────────── G10
  s = D.deep(
    'C0.G10',
    'Text left',
    'A safety margin at the limit',
    [
      '//Here you see how the error of the measurement and the limit belong together.//',
      'Each measurement has a **standard uncertainty** u. For our area it is about 6.8 mm².',
      'A biscuit of 2,695 mm² can be measured as 2,702. Then a too small one passes.',
      'So one moves the limit by a **guard band** w, for example 2 u.',
      'Fewer bad ones pass, more good ones are thrown away: C0.5 again.',
    ],
    `GUARD BAND
Here "too small" means: the TRUE area is below 2,700 mm². Model: true areas are normal with 2,800 ± 100, the measurement adds a normal error with u = 6.8.
Without a guard band: 0.63% of all biscuits are too small and pass, 0.68% are large enough and get thrown away. With 2 u = 13.6 mm²: 0.014% and 3.6%. The error is assumed to be independent of the true area.
With a worse measurement (u = 30): 2.4% and 3.4% without, 0.055% and 19.3% with a band of 2 u. These 19.3% are good biscuits that are thrown away. Together with the ones that are too small, 35.1% of all biscuits get the glove. So with the worse measurement a band of 2 u throws five times as many good ones away and still lets four times as many bad ones pass.
The words of the international guide JCGM 106: tolerance limit (for the true value), acceptance limit (for the measured value), guard band, consumer's risk (a bad one is accepted), producer's risk (a good one is rejected). It also says that lowering one risk raises the other.
u = 6.8 is the standard deviation of the difference to the true area over 380 biscuits. In reality the truth is not known. Then one measures a certified piece, or many times, and adds all known sources (JCGM 100).`,
  );
  await H.fig(s, P('G10_guard'), 'Two curves over the guard band from 0 to 3 u: too small ones let through fall from 0.63% to nearly 0, good ones thrown away rise from 0.68% to 5.5%', {});
  H.formula(s, 'C0_eq_g10_guard', null, 5.7, 5.4, 7.03, 1.0, { fs: 14 });
  src(s, `Words after ${D.cite('jcgm106-2012')}. Own calculation.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C0.G10',
    'Title only',
    'Where does the uncertainty come from?',
    null,
    `BUDGET
The first two lines were measured in our world. The others are examples, calculated from the geometry.
Repeat: 30 pictures, nothing moved: standard deviation 3.3 mm² with brightness above 100, and 0 with red minus blue. So the repeat test alone says little.
Place: 380 different biscuits at different places, difference to the truth: 6.8 mm² (red minus blue). This contains the raster of the pixels.
Mask: brightness above 100 makes the area of this biscuit 156 mm² too small, and 114 biscuits of three shifts by 151 on average (116 to 220). This is a systematic error. It can be corrected if it is stable; with other light it changes.
Height: area ~ 1/distance². 1 mm of 400 mm is 0.25%, twice that is 0.5% = 14 mm².
Scale: if the ruler was read wrong by 0.5 mm of 192, that is 0.26%, for an area 0.52% = 15 mm².
Independent standard uncertainties are added as squares: sqrt(6.8² + 14² + 15²) = 21.6 mm². We take 1 mm and 0.5 mm as standard uncertainties. If they are the largest possible errors instead, divide them by the root of 3 first (JCGM 100, rectangular distribution). Then the sum is about 14 mm². The height and the ruler rule, not the camera.
So the next step is a better support and a better ruler. A camera with more pixels would change little.`,
  );
  D.table(
    s,
    [
      ['Source', 'How we know it', 'Effect on 2,800 mm²'],
      ['Noise: the same picture again', 'thirty pictures, nothing moved', '0 to 3 mm²'],
      ['Place and shape: other pixels at the rim', '380 biscuits against the truth', '6.8 mm²'],
      ['Height wrong by 1 mm of 400 mm', 'geometry: 2 × 0.25%', '14 mm²'],
      ['Ruler read wrong by 0.5 mm of 192 mm', 'geometry: 2 × 0.26%', '15 mm²'],
      ['Wrong mask (brightness above 100)', 'thirty pictures against the truth', '−156 mm², always to the same side'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.9, 3.73, 3.5], fs: 17, rowH: 0.6 },
  );
  key(s, 'Independent errors add as squares: √(6.8² + 14² + 15²) = 22 mm². **Height and ruler count most, the camera counts little.** A systematic error must be corrected first.', 5.2, 1.1, 18);
  src(s, `How to add uncertainties: ${D.cite('jcgm100-2008')}`, 0.6, 6.5);

  // ───────────── G11
  s = D.deep(
    'C0.G11',
    'Title only',
    'A scratch on a plate with uneven light',
    null,
    `SCRATCH
First sentence for the reader: one subtraction finds thin dark lines although the light is uneven.
Closing with a window that is wider than the scratch fills it: the closed picture shows the plate as it would look without a scratch. The slow change of the light stays in both pictures and disappears in the difference.
Names: black hat, bottom hat. For bright lines: picture minus opening, called top hat or white hat.
Our test: the scratch has 26 steps less than the plate, the noise has 4. First the picture is made a little smoother (Gaussian filter, a weighted mean of the neighbours, sigma 0.9 pixels). The window B is a round disc in a square of 9 x 9 pixels. White pixels that touch, also at a corner, are one group, and a group counts if it is at least 18 pixels wide or high.
How large must the difference h be? With a limit of 9 steps the program found 183 of 200 scratches; the others had fallen into short pieces. With 8 it found 194, with 7 all 200, without a false alarm on 200 clean plates. So we took 7 and tested it with new plates: 400 of 400 scratches found, 0 false alarms on 400 clean ones.
The smoothing belongs to the result. Without it, the same limit gives a false alarm on all 400 clean plates, and only a limit of 12 is quiet again. Our plates are friendly: the rule for the length keeps the noise out even with a limit of 4. Real metal has grain, oil and fingerprints, and there a low limit gives false alarms.
0 of 400 does not mean never: up to 0.75% would still be possible (rule of three).
For the exact middle and width of a line there is a method by Steger (1998). It is more exact than one pixel and corrects the shift that appears when the two sides of the line are unequally bright.`,
  );
  D.txt(s, '//Here you see how one subtraction finds thin dark lines although the light is uneven.//', { x: 0.6, y: 1.25, w: 12.13, h: 0.45, fontSize: 17 });
  await D.fit(s, P('G11_scratch'), 0.6, 1.75, 12.13, 3.6, 'A metal plate that is darker on the right with a thin scratch; one threshold finds only the dark side; closing minus picture shows the scratch; only long groups are left');
  H.formula(s, 'C0_eq_g11_hat', 'f: the picture, first made a little **smoother**. Closing with a window B that is wider than the scratch fills it. The slow change of the light disappears.', 0.6, 5.5, 12.13, 0.9, { fs: 23, split: 3.6, size: 17 });
  src(s, `New test, 400 made plates with a scratch: all found. 400 without: no false alarm. More exact lines: ${D.cite('steger1998')}`, 0.6, 6.55);

  await D.save(path.join(__dirname, '../decks/C0_Can_You_See_It_Without_a_Network.pptx'));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
