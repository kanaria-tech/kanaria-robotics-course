// Lecture D3, part 1: From words to actions
// Main part for newcomers, "Go deeper" (D3.G1 to D3.G10) at the end.
// Calculated numbers: D3/D3_part1_numbers.py. Toy robots: D3/D3_part1_toy_vla_seeds.py. Exercise: D3/D3_part1_webots_measurements.py.
const fs = require('fs'),
  path = require('path');
const NAME = 'From words to actions';
const H = require('../lib/head.js')('D3', NAME, 1, 'D3_part1_title_picture.jpg');
const { D, pres, X, A, G, S, src, cap, opener, big, box, rows, roadmap, takeaway, fig, formula, cites, HX } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const T = rd('D3_part1_toy_vla_seeds.json'), // toy robots, 12 runs per bar
  N = rd('D3_part1_calculations.json'),
  W = rd('D3_part1_webots_measurements.json'); // [candles, seconds, thinking, dips, looks, tokens] for each random seed
const r0 = Math.round;
const toy = (k) => r0(T[k].mean),
  toyR = (k) => `${r0(T[k].lo)} to ${r0(T[k].hi)}%`;
const ex = (k) => W[k]['3'], // the exercise as it is unpacked uses seed 3
  exT = (k) => (ex(k)[0] === 12 ? `${ex(k)[1].toFixed(1)} s` : `${ex(k)[0]} of 12`);

const bar = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(
    pres.charts.BAR,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x,
      y,
      w,
      h,
      barDir: o.dir || 'col',
      chartColors: o.cols || series.map((q) => HX[q[2]]),
      barGapWidthPct: o.gap ?? 45,
      ...D.chartFonts,
      catAxisLabelFontSize: o.cf || 14,
      catAxisLabelColor: X.INK,
      catAxisOrientation: o.dir === 'bar' ? 'maxMin' : 'minMax',
      valAxisHidden: true,
      valGridLine: { style: 'none' },
      valAxisMinVal: o.lo ?? 0,
      valAxisMaxVal: o.hi,
      ...(o.log ? { valAxisLogScaleBase: 10 } : {}),
      showValue: true,
      dataLabelPosition: 'outEnd',
      dataLabelFormatCode: o.f || '0',
      dataLabelFontSize: o.df || 15,
      dataLabelFontBold: true,
      dataLabelColor: X.INK,
      showLegend: o.leg ?? series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showCatAxisTitle: !!o.xt,
      catAxisTitle: o.xt,
      catAxisTitleFontSize: 14,
      catAxisTitleColor: X.G,
      showTitle: !!o.title,
      title: o.title,
      titleFontSize: 15,
      titleColor: X.INK,
      altText: o.alt,
      objectName: o.title || o.alt,
    },
  );
const DEEPIDS = ['sennrich2016', 'ahmed1974', 'liu2023flow', 'frans2025', 'chi2023', 'chi2024', 'zhou2019', 'driess2025', 'wang2024hpt', 'ye2025lapa', 'cohen2016', 'wang2025eqdp', 'radford2021', 'zhai2023siglip', 'he2022', 'oquab2024', 'nair2023', 'majumdar2023', 'sermanet2018', 'assran2025', 'kirkpatrick2017'];
const keyCard = (s, t, x, y, w, h, fs = 18) => {
  D.card(s, x, y, w, h);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: fs, valign: 'middle' });
};
(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    [
      'Introduction to Robotics, lecture D3, part 1',
      'How a program that was trained on text and pictures can move an arm',
      'Adana Alparslan Türkeş Science and Technology University',
    ],
    `WELCOME (2 min)
The picture shows the idea of this lecture. On top: a sentence in seven words. In the middle: a small robot arm (SO-101, an open design that anybody can build) that carries out the sentence. At the bottom: seven numbers. They are the answer of the network, and they are what the robot receives.

Ask: "Which of the seven numbers says: hold the lemon?" The last one, 89: how far the gripper is open, between 0 and 255. In half an hour the students can read all the others.

WHERE WE ARE IN THE COURSE
D0: how a machine learns from examples. D1: the robot recognises things. D2: it learns by trying and by copying. D3: one large network that was trained with text and pictures is trained further to move a robot. This family is called VLA, vision-language-action model.

HOW D3 IS DIVIDED
Part 1, this deck: how a VLA is built (D3.1), how it writes movements (D3.2), where the examples come from (D3.3), and how one compares two models (D3.4).
Part 2: what makes such robots fail, how to fine-tune one, fast and slow parts, world models, and fair tests.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (D3.G1 to D3.G10) are for readers who want formulas, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

THIS FIELD CHANGES EVERY MONTH. Names, sizes and licences were checked on 26 December 2026. They stand on two slides at the end of D3.4 with the date in the title. Everything else is meant to stay true for years.`,
  );

  s = D.slide(
    'Title only',
    'Four questions for part 1',
    null,
    `ROADMAP (2 min)
Total: about 220 minutes. The four topics need 51 + 54 + 37 + 38 = 180 minutes, the first six slides 13, the exercise, the sentences to take home, the quiz and the words 27. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, D3.1 and D3.2 (about 118 minutes); the exercise can start after it. Then D3.3, D3.4, the results of the exercise and the quiz (about 102 minutes).

SHORT VERSION (about 90 minutes): from D3.1 the tokens, the picture as a sentence, the step to a robot, the seven numbers and the loop; from D3.2 the bins, the vase, the flow and the chunks; from D3.3 the three stages and the toy experiment; from D3.4 the six questions.

THE RUNNING EXAMPLE: "Put the lemon into the blue bowl." One sentence, one small arm, one kitchen table. The movement on the slides was calculated for the real geometry of the SO-101 arm. It is a planned path, and we use it to show what a network has to write.

WHAT THEY NEED: percentages, multiplying, a rough idea of a neural network (D0 or D2). Five words are explained on the sixth slide.`,
  );
  roadmap(s, [
    ['D3.1', 'How can a chatbot move an arm?', 'Tokens, pictures as tokens, vision-language-action models', '51 min', X.T],
    ['D3.2', 'How do you write down a movement?', 'Bins, waves, flow matching, chunks', '54 min', X.A],
    ['D3.3', 'Where do the examples come from?', 'The web, films of people, other robots, your own robot', '37 min', X.S],
    ['D3.4', 'How do you compare two robot models?', 'Six questions that work for every model', '38 min', X.INK],
  ]);
  D.txt(s, '**This week in simulation:** a robot lights the candles of a birthday cake. You decide how its network writes numbers.', {
    x: 0.6,
    y: 5.8,
    w: 12.1,
    h: 0.5,
    fontSize: 17,
  });

  D.courseMap(
    'D3',
    `WHERE WE ARE (1 min)
Before this lecture: D0 explains how a machine learns from examples, D2 how a robot learns by trying and by copying. A2.3 (from a place to joint angles) and C6 (who decides what) help, and each of them is repeated here in one sentence.

After it: D3 part 2 tests such robots, D5 asks how a robot goes on learning at work, D4 on which computer the network runs.`,
  );

  // ━━━━━━━━━━ Three ways
  s = D.slide(
    'Text top',
    'Three ways to tell a robot what to do',
    ['The task: **put the lemon into the blue bowl.** What changes is who does the thinking, and when.'],
    `THREE WAYS (3 min)
WAY 1, PROGRAM: a person writes every position. It works as long as the lemon lies where the programmer thought. Most factory arms work like this. It is exact, fast and easy to test. The four lines on the slide are shortened: a real program first goes to a place above the lemon, then down, and lifts it before it goes to the bowl.

WAY 2, SKILLS: a person writes or trains a few skills (find, grasp, place). A planner or a language model puts them in order (C6). New tasks are possible as long as the skills exist.

WAY 3, ONE NETWORK: pictures and the sentence go in, movements come out. There is no skill called "grasp a lemon" in it. The network was trained with recordings of similar movements and with text and pictures in which lemons appear.

Ask: "Which way for a bottling plant? Which way for a kitchen in a home for elderly people?" The plant: way 1. The kitchen: today mostly way 2; several companies work on way 3.

SAFETY: none of the three ways protects people. In a home the arm needs measures that do not depend on the program or the network (E3.1).

Ask the opposite question, too: "In which way can you say why the robot did something wrong?" Way 1: easy, there is a line of code. Way 3: there is no such line. Part 2 deals with that.`,
  );
  [
    ['Program', 'A person writes every step', X.G, 'move(0.215, 0.085, 0.02)\nclose_gripper()\nmove(0.235, -0.115, 0.12)\nopen_gripper()', 'The lemon must lie exactly there.'],
    ['Skills', 'A planner chooses from a list', X.S, 'find("lemon")\ngrasp("lemon")\nplace_in("blue bowl")', 'New order: yes. New skill: no.'],
    ['One network', 'It turns a sentence into movement', X.A, '"Put the lemon into\n the blue bowl."', 'Flexible, and hard to check.'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.13;
    box(s, r[0], r[1], x, 2.2, 3.87, 0.95, r[2], { fs: 20, fs2: 14.5 });
    D.code(s, r[3], x, 3.3, 3.87, 1.45, 14);
    D.txt(s, '**' + r[4] + '**', { x, y: 4.92, w: 3.87, h: 0.4, fontSize: 17, align: 'center' });
  });
  keyCard(s, 'This lecture is about the third way. The first **vision-language-action model** is from July 2023.', 0.6, 5.65, 12.13, 0.8, 18);
  src(s, cites('zitkovich2023'));

  // ━━━━━━━━━━ Seven numbers
  //   animation D3_part1_slide04_opening_say.gif made by D3/D3_part1_title_picture_and_animations_3d.py, part "say"
  s = D.slide(
    'Text left',
    'Seven numbers move the arm',
    [
      'The arm puts a lemon into a bowl. Next to it you see the answers that its network has to give: seven numbers, about four times per second.',
      '[[s|Teal]] (Δx, Δy, Δz): how far the hand moves. [[t|Violet]]: how it turns. [[a|Orange]]: how far the gripper is open.',
      'Each number lies between 0 and 255. **For the hand 128 means: stay.**',
      'We planned this movement for the lecture. No network was at work. It shows what a network must write.',
    ],
    `THE BIG PICTURE (3 min)
Let the animation run twice. In the first round look at the robot, in the second only at the numbers.

Ask: "When does the orange number change?" When the gripper opens (above 200) and when it closes around the lemon (89).
Ask: "What do the numbers look like while the arm waits?" 127 and 128 everywhere.

WHERE THE MOVEMENT COMES FROM: it was planned with inverse kinematics (A2.3) for the SO-101 arm. The numbers were calculated from it in the way of RT-2 and OpenVLA: 256 values for each number. "Turn x, y, z" is one turn, written as a rotation vector about the axes of the base. The limits here are 50 mm and 20 degrees per answer. A real network would have to guess these numbers from the picture.

COUNT: 33 answers with 7 numbers each are 231 numbers for one lemon. The way back is included: after the last answer the gripper is back at its first place (within 1 mm), only the hand is tilted in another way.

THE QUESTION OF THE LECTURE: a chatbot writes "the cat sat". How can the same kind of program write "128 127 128"?`,
  );
  await D.fit(s, G + 'D3_part1_slide04_opening_say.gif', 5.7, 1.35, 7.03, 3.52, 'Animation: a small arm puts a lemon into a blue bowl, next to it seven whole numbers change with every movement');
  big(s, 5.7, 5.15, 2.25, '7', 'numbers per answer', X.A, 1.4);
  big(s, 8.09, 5.15, 2.25, '256', 'values for each number', X.T, 1.4);
  big(s, 10.48, 5.15, 2.25, '231', 'numbers, with the way back', X.S, 1.4);

  // ━━━━━━━━━━ Five words
  s = D.slide(
    'Title only',
    'Five words that we need',
    null,
    `FIVE WORDS (2 min)
Lecture D0 explains them slowly. Here one line each is enough. Leave the slide on for a minute and let the students ask.

NEURAL NETWORK: think of a very long formula with adjustable numbers. The numbers are called parameters. "A model with 7 billion parameters" means: 7 billion adjustable numbers.

TRAINING: show an example, compare the answer with the right one, change every parameter a tiny bit so that the answer gets better, repeat millions of times.

FINE-TUNING: the network is already trained. It continues with a few examples of one task.

WORDS TO AVOID in class: "the network understands", "it wants". It calculates an answer. Whether one calls this understanding is a question for philosophers; for a robot we measure how often the answer is right.`,
  );
  D.table(
    s,
    [
      ['Word', 'What it means', 'Example'],
      ['**Token**', 'One piece of what a model reads or writes, for example a word. It has a number', '“lemon” has number 417 in our small list'],
      ['**Neural network**', 'A long formula with adjustable numbers, the **parameters**', 'Robot models of 2023 to 2026: 0.03 to 55 billion parameters'],
      ['**Training**', 'Changing the parameters until the answers fit the examples', 'Weeks on many graphics cards'],
      ['**Language model**', 'A network that guesses the next token of a text', 'The core of every chatbot'],
      ['**Fine-tuning**', 'Training a finished network further, for a task of your own', 'About 50 recorded examples (**demonstrations**), some hours'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.3, 5.6, 4.23], fs: 17, rowH: [0.5, 0.82, 0.82, 0.82, 0.82, 0.82] },
  );
  src(s, `Sizes and times: ${cites('zitkovich2023', 'kim2025openvla', 'shukor2025')}`);

  // ════════════════ D3.1
  D.section('D3.1 From chatbot to robot', 'D3.1');

  //   animation D3_part1_slide05_topic1_opener.gif made by D3/D3_shared_opener_animations.py, part "o1"
  s = opener(
    'D3.1',
    'How can a chatbot move an arm?',
    ['A language model writes text. A vision-language model also reads pictures. What is missing until a hand moves?'],
    'About 51 minutes',
    `TRANSITION (1 min)
Violet: the words of a sentence. Teal: small pieces of a camera picture. Both run into the same network. Orange: movements come out.

The three letters of VLA are the three colours: vision, language, action. In this course teal always means sensing, violet thinking and orange acting.

Ask: "What do words and pieces of a picture have in common?" For the network both are rows of numbers. The next slides show how.`,
  );
  await D.fit(s, G + 'D3_part1_slide05_topic1_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: words and pieces of a picture flow into a network, orange points come out');

  //   animation D3_part1_slide06_topic1_next.gif made by D3/D3_part1_animations_2d.py, part "next"
  s = D.slide(
    'Text left',
    'A language model guesses the next token',
    [
      'You start a sentence. For every token that it knows, the model says how likely it is to come next. One is chosen, and the next guess begins.',
      'Our tiny model has read 2,000 kitchen sentences and **counts**: what came after “put the”?',
      'In 31% of the cases it was “lemon”, in 22% it was “cup”.',
    ],
    `NEXT TOKEN (4 min)
The animation is a real, very small language model: it counts which word follows two given words. The 2,000 sentences were made up by a program for this slide. "put the" appears 1,239 times in them, 385 times before "lemon" and 269 times before "cup".

DEMONSTRATION without equipment: say "Good ..." and let everybody write down the next word. Count the hands: morning, evening, luck. The class is a language model. Then say "Good evening, ladies and ...". Now all agree. More context makes the guess sharper.

"WORD" OR "TOKEN"? Here every token is a whole word. Large models cut rare words into parts: "lemonade" could be "lemon" and "ade". Turkish words with many endings are cut into more parts than English ones.

HOW IS ONE CHOSEN? Either always the most likely one, or by throwing a loaded dice with these percentages. A robot usually takes the most likely one.`,
  );
  await fig(s, G + 'D3_part1_slide06_topic1_next.gif', 'Animation: bars show how likely the next word is while a sentence grows word by word', {
    key: '**Guess, write, guess again.** In this way a chatbot makes a whole answer, one token at a time.',
  });
  D.deeper(s, 'D3.G1', 'Formulas and an example');

  s = D.slide(
    'Text left',
    'A large model does the same with a network',
    [
      'Our tiny model only counts. After “a purple” it has no idea.',
      'A large model is a network with billions of **parameters**. It computes the percentages, also for sentences that were never written before.',
      'To do this well, it must use regularities of the texts: lemons are put into bowls, doors are opened. **A robot can use them, too.**',
    ],
    `FROM COUNTING TO A NETWORK (3 min)
WHY NOT COUNT MORE? A table for all groups of ten words would need more entries than there are atoms in the class room. Most entries would be empty, because most groups of ten words were never written. The network fills the holes: similar texts get similar numbers.

THE NUMBERS: Meta gives about 15 trillion tokens for the training of Llama 3 (2024), and that model reads up to 128,000 tokens before it answers.

DOES THE MODEL KNOW WHAT A LEMON IS? Describe what it does: it gives good continuations for sentences about lemons. Whether this deserves the word "know" is an open debate. For us one thing matters: the regularities can be used by a robot, and one can measure how much they help. The measurement comes at the end of this topic.

Ask: "Which regularity about a glass would help a robot?" It breaks, one drinks from it, it stands with the opening on top.`,
  );
  D.table(
    s,
    [
      ['', 'Our tiny model', 'A large model'],
      ['**Has read**', '2,000 sentences', 'trillions of tokens'],
      ['**Looks back**', '2 words', 'thousands of tokens'],
      ['**Inside**', 'a table of counts', 'a neural network'],
      ['**Two new words**', 'no answer', 'a guess, often a good one'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [1.75, 2.24, 3.04], fs: 17, rowH: [0.5, 0.75, 0.75, 0.85, 0.75] },
  );
  keyCard(s, 'The task is the same: guess the next token.', 5.7, 5.4, 7.03, 0.8, 18);
  src(s, `Example of a large model: Llama 3, ${cites('grattafiori2024')}`, 5.7, 6.55, 7.03);

  //   picture D3_part1_topic1_tokens.png made by D3/D3_part1_figures_2d.py, part "tokens"
  s = D.slide(
    'Text left',
    'A token is a number in a list',
    [
      'Inside the computer there are no words. Every token has a number: its place in a long list.',
      'The list can hold anything. Some models that read pictures have 1,024 entries that stand for **places in a picture**.',
      'In our example 256 entries stand for **movements**.',
      'A model that guesses the next token can then guess a movement, too. It only needs examples from which it can learn this.',
    ],
    `THE LIST (3 min)
This is the slide that answers half of the question of the lecture. Take time for it.

OUR LIST IS INVENTED: 1,000 pieces of words and 256 movements. Real lists have between 32,000 (Llama 2) and more than 250,000 entries (Gemma).

PLACES IN A PICTURE: the vision-language model PaliGemma writes a place as a token, with 1,024 steps from one edge to the other. It was built for finding things in pictures, long before anybody attached a robot to it.

WHERE DO THE MOVEMENTS STAND IN REAL MODELS? In RT-2 one version uses the tokens for whole numbers that exist anyway, the other one overwrites the 256 entries that are used least. OpenVLA overwrites the last 256 entries of the list. The name of an entry does not matter: the network sees only the number.

Ask: "What would the model say about entry 1,178 before any robot training?" Something meaningless. The entry gets its meaning from the examples, like every word.`,
  );
  await fig(s, A + 'D3_part1_topic1_tokens.png', 'A sentence cut into seven tokens with their numbers, and a list whose first entries are words and whose last 256 entries are movements', {
    cap: 'Invented list with 1,256 entries. Real lists have tens or hundreds of thousands.',
    src: `Places as tokens: ${cites('beyer2024')}. Movements as tokens: ${cites('zitkovich2023', 'kim2025openvla')}`,
  });

  //   animation D3_part1_slide07_topic1_patch.gif made by D3/D3_part1_animations_2d.py, part "patch"
  s = D.slide(
    'Text left',
    'A picture can be read like a sentence',
    [
      'The picture is cut into small squares, and the squares are put in a row.',
      'A first network, the **image encoder**, turns each square into a list of numbers. This list is as long as the one that stands for a word.',
      'From here on the model treats words and squares in the same way: **one row of tokens**.',
    ],
    `PICTURE TOKENS (3 min)
Look at the lemon in the animation. It is cut into several squares, and no single square contains a lemon. The network has to put the parts together. That is the job of attention, two slides later.

EVERY TOKEN BECOMES A LIST OF NUMBERS: a word is looked up in a table, a square goes through the image encoder. Both lists have the same length, for example 2,048 numbers. That is why they fit into the same row.

THE IDEA is from 2020: "An image is worth 16 x 16 words" (Vision Transformer).

The real models use 256 squares or more, the animation 64, so that one can see something.`,
  );
  await fig(s, G + 'D3_part1_slide07_topic1_patch.gif', 'Animation: a kitchen picture is cut into 64 squares that fly into a row', {
    key: 'No single square shows the whole lemon. The network has to put the pieces together again.',
    src: cites('dosovitskiy2021'),
  });
  D.deeper(s, 'D3.G8', 'Training the image encoder');

  s = D.slide(
    'Text left',
    'The sentence is the smallest part of the input',
    [
      'A usual small picture has 224 × 224 pixels, a square has 14 × 14. That makes 16 × 16 = **256 tokens**.',
      'A robot with three cameras reads 768 tokens from pictures and about 10 from your sentence.',
      'Every token costs computing time. Therefore many robots work with small pictures, in which a screw is a few pixels wide.',
    ],
    `COUNTING TOKENS (3 min)
Calculate with the class: 224 / 14 = 16, and 16 x 16 = 256. A sharper picture with 448 x 448 pixels has 1,024 squares, four times as many.

As a rule of thumb one token is about 0.75 English words. So one small picture costs as much as a text of about 190 words.

A CONSEQUENCE FOR PART 2: the sentence is about one percent of the input. In part 2 we shall see robots that carry out the same movement whatever you say.

HOW SMALL IS A SCREW? A camera that sees 60 cm of a table with 224 pixels has 2.7 mm per pixel. A screw M4 is 4 mm wide: one or two pixels. Extra cameras at the wrist help, and they cost 256 tokens each.

SmolVLA presses each picture into only 64 tokens to save time.`,
  );
  bar(s, ['Three cameras', 'One camera', 'Your sentence'], [['Tokens', [768, 256, 10], 's']], 5.7, 1.4, 7.03, 3.6, {
    dir: 'bar',
    cols: ['0B8A8F'],
    hi: 900,
    cf: 17,
    df: 19,
    gap: 40,
    title: 'Tokens that the network reads before it answers',
    alt: 'Bar chart: three cameras give 768 tokens, one camera 256, the sentence about 10',
  });
  keyCard(s, '224 / 14 = 16 squares in each direction, 16 × 16 = 256 squares.', 5.7, 5.25, 7.03, 0.85, 18);

  //   animation D3_part1_slide08_topic1_attn.gif made by D3/D3_part1_animations_2d.py, part "attn"
  s = D.slide(
    'Text left',
    'Each word looks for its part of the picture',
    [
      'How does the word “lemon” find the lemon? With **attention**: every token compares itself with all others and takes information mostly from those that fit.',
      'Here “lemon” looks for yellow. One yellow piece gets 49%, its neighbour 31%. “Put” has no favourite: all pieces get 0.4%.',
      'We chose the colours by hand. In a real model the training finds what each token looks for.',
    ],
    `ATTENTION (4 min)
This is a small calculation that you can repeat. The picture has 16 x 16 = 256 pieces. The label of a piece says how yellow, blue, green, red and white it is. The question of "lemon" is: yellow. The question of "blue": blue. In a real model nobody writes these lists. They come out of the training, have hundreds of entries, and it is often hard to say what they mean.

DEMONSTRATION: say "Please raise your hand if you wear something blue." You asked a question, the clothes are the labels, and your eyes now go to a few people instead of all. That is attention.

WHY DOES "BOWL" ALSO LIGHT UP THE BLUE BOWL? In our list "bowl" means blue and a little white. That is a shortcut, and it is instructive: a model can learn the same shortcut if all bowls in the examples are blue. Then it misses the first green bowl. Shortcuts are a main subject of part 2.

THE NAME: a network that is built mainly from attention is called a transformer. All models in this lecture contain one.`,
  );
  await fig(s, G + 'D3_part1_slide08_topic1_attn.gif', 'Animation: for each word of the sentence the matching pieces of the kitchen picture light up', {
    key: 'A network built mainly from attention is called a **transformer**. All large models in this lecture are transformers.',
    src: `${cites('vaswani2017')}. The example is calculated with lists made by hand`,
  });
  D.deeper(s, 'D3.G1', 'Calculate one by hand');

  //   picture D3_part1_slide09_topic1_kitchen.png made by D3/D3_part1_title_picture_and_animations_3d.py, part "kitchen"
  s = D.slide(
    'Text right',
    'Then you can ask questions about a picture',
    [
      'A **vision-language model** (VLM) was trained with pictures and texts. You show it a picture and ask.',
      'It gives **names** (“green cup”), **places** (a pixel) and **uses** (“to drink from”).',
      'These answers are real. Try it with your own assistant.',
    ],
    `VISION-LANGUAGE MODEL (3 min)
The answers on the left are real. They come from Claude Opus 5.6, a vision-language model, on 25 December 2026, for exactly this picture. (The same program helped to make these slides.) Try it with the assistant that you use: show the slide on your phone and ask.

Read the four questions aloud and let the class answer first.

- "Sour" is not visible. The model connects the yellow thing with texts about lemons.
- "Point at the lemon" gives a pixel. The next slide checks it.
- "Drink from": the use of a thing.
- "How hard may I press the tomato?" Here it gets vague. Gently is a word, a motor needs newtons.

The picture is a computer model, no photograph. So we know exactly where everything is.`,
  );
  D.img(s, A + 'D3_part1_slide09_topic1_kitchen.png', 0.6, 1.35, 3.5, 3.5, 'The kitchen table as the robot sees it: bowl, lemon, tomato, cup, plate and gripper');
  [
    ['Which of these things is sour?', 'The lemon, in the middle.'],
    ['Point at the lemon.', 'Pixel (516, 466).'],
    ['What could I drink from?', 'The green cup on the right.'],
    ['How hard may I press the tomato?', 'Gently. I cannot give you a number.'],
  ].forEach((r, i) => {
    const y = 1.35 + i * 0.9;
    [[r[0], 4.25, X.T, X.W, 0], [r[1], 4.45, X.LT, X.INK, 0.41]].forEach(([t, x, f, c, d]) =>
      s.addText(t, { shape: S.roundRect, rectRadius: 0.08, x, y: y + d, w: 3.25, h: 0.38, fill: { color: f }, color: c, fontSize: 14, margin: [7, 7, 0, 0], valign: 'middle', objectName: 'Dialogue' }),
    );
  });
  keyCard(s, 'The last answer shows the limit: a motor needs a number.', 0.6, 5.2, 7.1, 0.85, 18);
  D.txt(s, 'Answers of a VLM (Claude Opus 5.6), 25 December 2026. Picture: own computer model', { x: 0.6, y: 6.55, w: 7.1, h: 0.25, fontSize: 10.5, color: X.G });

  //   picture D3_part1_topic1_point.png made by D3/D3_part1_figures_2d.py, part "point"
  s = D.slide(
    'Text left',
    'It points well, but it cannot feel',
    [
      'The kitchen is a computer model, so we know the true places. The answer for the lemon is one pixel beside the centre, the one for the bowl 14 pixels.',
      'For a robot this is not enough:',
      '- **distance:** a pixel gives a direction, no metres (A3)',
      '- **force:** it has no sense of touch',
      '- **its body:** where is the hand, how long is the arm?',
      '- **speed:** an answer takes a second or more',
    ],
    `HOW GOOD IS THE POINTING? (3 min)
The picture has 896 x 896 pixels. Lemon: true centre (516, 467), answer (516, 466). Bowl: true centre (169, 482), answer (162, 470): 7 pixels to the left, 12 up, together 14. This is one trial with two things, no statistics.

Ask: "Is a pixel enough for the arm?" No. With one camera you know the direction, not the distance (A3). You also need a second camera, a depth camera, or something you know about the scene: the lemon lies on the table.

WHAT IS MISSING: metres, newtons, its own body, and time. A falling glass does not wait a second.

The next three slides add these things: first the way of writing, then the chain from a number to a motor.`,
  );
  await fig(s, A + 'D3_part1_topic1_point.png', 'Kitchen picture with two enlarged parts: the answer for the lemon is one pixel beside the true centre, the answer for the bowl 14 pixels', {
    cap: 'Two answers of one model, one trial each. The picture has 896 × 896 pixels.',
  });

  // ━━━━━━━━━━ the step
  s = D.slide(
    'Text left',
    'The step to a robot: the answer is a movement',
    [
      'RT-2 (Google DeepMind, 2023) took a finished VLM and trained it further with robot demonstrations. They were written like questions with answers.',
      '**Question:** a camera picture and “What should the robot do to put the lemon into the blue bowl?”',
      '**Answer:** “118 178 124 128 131 139 198”.',
      'Such a network is called a **vision-language-action model** (VLA).',
    ],
    `VLA (4 min)
The seven numbers are one answer from our animation, when the hand moves to the side and the gripper is open. RT-2 itself writes eight numbers: the extra one says whether the task is finished.

WHAT CHANGES IN THE NETWORK? Its structure stays the same. The examples are new. It still guesses the next token, and now some of the tokens stand for movements.

TRAINED TOGETHER: web questions and robot demonstrations were mixed during the training. Otherwise the network loses what it had learned from the web. D3.3 shows this with a small experiment.

WHILE THE ROBOT MOVES, only entries that are valid movements may be chosen. So the arm never receives the word "banana".

DEMONSTRATION: one student closes the eyes and is the arm. A second one looks and may only say numbers: "left 3, forward 5, close". The class sees at once that single numbers are slow. That is the bridge to D3.2.`,
  );
  {
    const Y = 1.4;
    box(s, 'Camera picture', '256 tokens', 5.7, Y, 2.3, 0.95, X.S, { fs: 17, fs2: 14 });
    box(s, '“Put the lemon into the blue bowl”', 'about 10 tokens', 8.15, Y, 4.58, 0.95, X.T, { fs: 17, fs2: 14 });
    D.line(s, 6.85, Y + 1.0, 8.4, Y + 1.5, { arrow: true, w: 2.5, color: X.INK });
    D.line(s, 10.4, Y + 1.0, 9.8, Y + 1.5, { arrow: true, w: 2.5, color: X.INK });
    box(s, 'One large network', 'a finished VLM, trained further', 6.6, Y + 1.55, 5.2, 1.0, X.DK, { fs: 20, fs2: 15 });
    D.line(s, 9.2, Y + 2.6, 9.2, Y + 3.1, { arrow: true, w: 2.5, color: X.INK });
    ['118', '178', '124', '128', '131', '139', '198'].forEach((t, i) => box(s, t, '', 5.7 + i * 1.012, Y + 3.15, 0.95, 0.66, i < 3 ? X.S : i < 6 ? X.T : X.A, { fs: 19 }));
    D.txt(s, 'the hand moves', { x: 5.7, y: Y + 3.87, w: 2.97, h: 0.3, fontSize: 14.5, align: 'center', color: X.G });
    D.txt(s, 'the hand turns', { x: 8.74, y: Y + 3.87, w: 2.97, h: 0.3, fontSize: 14.5, align: 'center', color: X.G });
    D.txt(s, 'gripper', { x: 11.77, y: Y + 3.87, w: 0.95, h: 0.3, fontSize: 14.5, align: 'center', color: X.G });
  }
  keyCard(s, 'The network still guesses the next token. New is that some tokens stand for movements.', 5.7, 5.75, 7.03, 0.75, 17);
  src(s, cites('zitkovich2023'), 5.7, 6.6, 7.03);

  // ━━━━━━━━━━ read an answer
  s = D.slide(
    'Text left',
    'Now you can read the answer yourself',
    [
      '128 is the middle: stay. 0 and 255 are the largest steps, in our example about 50 mm and 20° in one answer.',
      'The second number is 178. That is 50 steps above the middle, 50 of 128. The hand goes about **20 mm to the left**.',
      '**Your turn:** what does 64 mean at this place?',
      'The people who build the robot choose these limits. The same number means something else on another robot.',
    ],
    `READ ONE ANSWER (4 min)
Do the first line together, then let the students do the others.
118: (118 - 128) / 128 x 50 = -3.9 mm, so 4 mm back.
178: +19.5 mm to the left (seen from the robot).
124: -1.6 mm, so 2 mm down.
128, 131, 139: 0, 0.5 and 1.7 degrees.
198: the gripper is different, 0 is closed and 255 is open: 198 / 255 = 78% open.

ANSWER TO "64": (64 - 128) / 128 x 50 = -25 mm, so 25 mm to the right.

WHY 128 AND NOT 0 FOR "STAY"? Because the list has no negative numbers. The exact middle of 0 to 255 is 127.5, there is no number for it. In this example we reserve 128 for exactly zero. In D3.2 a number stands for a small piece of the range, a bin, and is read back at the middle of the bin. Then zero can be missing. This small detail comes back in the exercise.

THE THREE TURNS are one turn, written with three numbers: a rotation vector (A2.G2). Its direction is the axis of the turn, its length is the angle. Here it is (0, 0.5, 1.7) degrees about the x, y and z axes of the base, together 1.8 degrees. The robot software makes one turn out of the three numbers and adds it to the present direction of the hand: new direction = turn times old direction, in the frame of the base.
NOT ROLL, PITCH AND YAW: these are three turns one after the other, and their order counts. If a program reads a rotation vector as roll, pitch and yaw, (-2.2, -7.8, 6.4) degrees come out half a degree wrong, and larger turns much more. So the description of the data has to say what the three numbers are (D3.G2).`,
  );
  D.table(
    s,
    [
      ['Number', 'Is about', 'Means'],
      ['**118**', 'forward or back', '4 mm back'],
      ['**178**', 'left or right', '**20 mm to the left**'],
      ['**124**', 'up or down', '2 mm down'],
      ['**128, 131, 139**', 'turning', 'less than 2°'],
      ['**198**', 'gripper, 255 = open', '78% open'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.1, 2.5, 2.43], fs: 17, rowH: [0.48, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  formula(s, 'D3_part1_eq_read', ['The second number,', 'calculated'], 5.7, 5.15, 7.03, 1.25, { fs: 22, split: 4.6, size: 16 });

  //   animation D3_part1_topic1_loop.gif made by D3/D3_part1_figures_2d.py, part "loop"
  s = D.slide(
    'Text left',
    'From seven numbers to turning motors',
    [
      'The network says where the hand should be next. It does this about four times per second.',
      'The rest is ordinary robot software. **Inverse kinematics** (A2.3) turns the place of the hand into joint angles. A controller in each joint turns the motor to its angle.',
      'Then the camera looks again, and the next answer begins.',
    ],
    `THE WHOLE CHAIN (3 min)
This slide answers the question of the lecture. Go round once with a finger on the screen.

1 The camera picture and the sentence go in. 2 The network calculates. 3 Seven numbers come out. 4 They are added to the present place of the hand; the seventh number goes to the gripper. 5 Inverse kinematics calculates the joint angles, five for this small arm. With five joints it cannot reach every direction of the hand, so the program takes the closest one. 6 The controllers move the motors, many times per second (A2.5, A4.2).

NOT ALL ROBOTS WORK LIKE THIS: some networks write joint angles directly. Then step 5 is missing. D3.2 compares both.

SAFETY, two different things.
1. Limits in boxes 4 to 6: the robot software refuses places outside the allowed space and limits speed and force. A network can always answer something strange, so these limits are never in the network. They protect the lemon, the table and the arm. They are a program of our own, and such a program protects nobody.
2. People are protected by other means: distance or a fence, or functions of the maker that were built and tested for this, after a risk assessment (E3.1). The emergency stop works without our program and without the network. It is an additional measure and replaces no other protection.
IF THE POWER GOES OFF, a small arm without brakes falls down, with everything that it holds. Before anybody touches an arm: arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).

Ask: "Which box would you test first, if the arm moves to the wrong place?" Start with 4: units, direction of the axes, limits.`,
  );
  await fig(s, G + 'D3_part1_topic1_loop.gif', 'Animation: six boxes in a circle, from the camera picture to the network, seven numbers, a new place for the hand, joint angles, motors, and back to the camera', {
    key: 'The network can give any answer. So limits for speed, force and space belong into boxes 4 to 6. **People need a protection of their own** (E3.1).',
  });

  // ━━━━━━━━━━ two kinds
  s = D.slide(
    'Title only',
    'Two kinds of robot models',
    null,
    `TWO KINDS (3 min)
Many texts say: "A VLA is a language model whose next words are movements." This is true for the left kind only.

LEFT: RT-2 (2023) and OpenVLA (2024). The language model itself writes the movement, token after token. Nothing has to be added, but every token costs a run of the whole network.

RIGHT: π0 (2024, say "pi zero"), SmolVLA (2025), GR00T N1 (2025, say "groot"). The language model reads the pictures and the sentence. Its inner numbers go to a second, smaller network, often called action expert, and this one makes the movement. It does not write tokens. One answer contains 50 movements in π0 and 16 in GR00T N1. How it works is the subject of the second half of D3.2.

Both kinds are called VLA. The word says what goes in and what comes out, not how it is done inside.

Ask: "Which kind can still answer a question about the picture?" The left one with the same output. In the right kind the language model can, too, if it was trained for it.`,
  );
  [
    ['The language model writes the movement', X.T, 'its next tokens', '118  178  124  128  131  139  198', 'one number after the other', 'RT-2, OpenVLA', 0.6],
    ['A second network makes the movement', X.A, 'its inner numbers', 'action expert', 'many movements at the same time', 'π0, SmolVLA, GR00T N1', 6.78],
  ].forEach(([t, c, l, b, u, e, x]) => {
    D.txt(s, '**' + t + '**', { x, y: 1.3, w: 5.95, h: 0.4, fontSize: 19, align: 'center' });
    box(s, 'Pictures and sentence', '', x + 0.9, 1.85, 4.15, 0.6, X.S, { fs: 17 });
    D.line(s, x + 2.97, 2.5, x + 2.97, 2.85, { arrow: true, w: 2.5, color: X.INK });
    box(s, 'Large network', 'a finished VLM', x + 0.9, 2.9, 4.15, 0.85, X.DK, { fs: 18, fs2: 14 });
    D.line(s, x + 2.97, 3.8, x + 2.97, 4.25, { arrow: true, w: 2.5, color: X.INK });
    D.txt(s, l, { x: x + 3.15, y: 3.85, w: 2.4, h: 0.32, fontSize: 14.5, color: X.G, valign: 'middle' });
    box(s, b, u, x + 0.4, 4.3, 5.15, 0.95, c, { fs: 18, fs2: 14.5 });
    D.txt(s, 'Examples: ' + e, { x, y: 5.35, w: 5.95, h: 0.32, fontSize: 15, color: X.G, align: 'center' });
  });
  keyCard(s, '“A language model whose next words are movements” describes the **left** kind only. Both kinds are called VLA.', 0.6, 5.85, 12.13, 0.7, 18);
  src(s, cites('zitkovich2023', 'kim2025openvla', 'black2025', 'shukor2025', 'nvidia2025gr00t'));
  D.deeper(s, 'D3.G5', 'Inside the action expert');

  // ━━━━━━━━━━ does the web help
  s = D.slide(
    'Text left',
    'Does the web help the robot?',
    [
      'Google tested two networks on the same robots. RT-1 learned from robot recordings; only its image encoder had seen labelled photos before. RT-2 had been a VLM before.',
      '**Tasks from the training:** 92 and 91 of 100 trials, about the same.',
      '**New things, backgrounds and rooms:** 62 instead of 32 of 100 trials.',
      'The web contains no movements of this arm. But it contains the names and looks of many things that were never in front of it.',
    ],
    `WHAT PRETRAINING IS WORTH (3 min)
The numbers are from the paper on RT-2 (2023, the version with 55 billion parameters): seen tasks 92% (RT-1) and 91% (RT-2); average of unseen objects, backgrounds and environments 32% and 62%. The authors tested their own model. In total they report about 6,000 trials.

Ask: "Is this a fair test of the web alone?" Not quite. The image encoder of RT-1 had been trained with labelled photos (ImageNet), and RT-2 is also much larger than RT-1 (55 billion against 35 million parameters). Another comparison in the same paper helps: a network of the same kind with 5 billion parameters that was trained from zero, without the web, was much worse.

WHAT THE ROBOT DID NOT LEARN FROM THE WEB: new movements. It can use its known movements on new things. The authors say this themselves.`,
  );
  bar(
    s,
    ['Tasks from the training', 'New things, backgrounds, rooms'],
    [
      ['RT-1: robot recordings', [92, 32], 'a'],
      ['RT-2: first the web, then the robot', [91, 62], 't'],
    ],
    5.7,
    1.35,
    7.03,
    4.6,
    { hi: 108, f: '0"%"', cf: 16, df: 18, title: 'Successful trials, in percent', alt: 'Bar chart: with tasks from the training RT-1 reaches 92 and RT-2 91 percent, with new things 32 and 62 percent' },
  );
  src(s, `Measured by the authors: ${cites('zitkovich2023')}`, 5.7, 6.4, 7.03);

  // ━━━━━━━━━━ what comes free
  s = D.slide(
    'Title only',
    'What the web gives, and what it does not give',
    null,
    `TWO HALVES (3 min)
LEFT: a network that was trained with web data connects very many things with names. It needs no demonstration to find a pineapple in a picture.
RIGHT: hardly any web page says how much force a wet glass needs, and none contains the force curves of your gripper. This half has to come from robots, from their simulation, or from measurements of your own arm. Films of people help with the order of the steps (D3.3).

Ask for each line on the right: "Where could we get this from?"
- Force: from robots with force sensors (B2), or from simulation (C2).
- The body: from the file that describes the robot (URDF, A5), or from experience.
- Contact: by practising.
- Repair: only if mistakes and their repair are in the data. Most collections contain mainly successful demonstrations. D2 has shown what follows: one small slip, and the robot is in a situation without an example.

THE TURKISH SENTENCE is the lemon sentence again. Many language models translate it. Whether a certain robot model carries it out has to be tested.

MORAVEC'S PARADOX (1988): what is hard for people (exams, chess) is comparatively easy for computers, and what is easy for people (picking up a coin) is hard for robots.`,
  );
  {
    const L = (x, h, col, l) => {
      box(s, h, '', x, 1.35, 5.95, 0.62, col, { fs: 20 });
      l.forEach((r, i) => {
        const y = 2.12 + i * 0.93;
        D.card(s, x, y, 5.95, 0.81);
        D.txt(s, '**' + r[0] + '**', { x: x + 0.22, y, w: 1.75, h: 0.81, fontSize: 18, valign: 'middle' });
        D.txt(s, r[1], { x: x + 2.0, y, w: 3.8, h: 0.81, fontSize: 16.5, valign: 'middle' });
      });
    };
    L(0.6, 'From text and pictures of the web', X.T, [
      ['Names', 'lemon, drawer, screwdriver'],
      ['Uses', 'you drink from a cup, a knife cuts'],
      ['Relations', 'left of, inside, the smallest one'],
      ['Languages', '“Limonu mavi kaseye koy”'],
    ]);
    L(6.78, 'From robots, or from their simulation', X.A, [
      ['Force', 'how hard you hold a wet glass'],
      ['Its own body', 'how long is the arm, where is the hand?'],
      ['Contact', 'what a plug feels like before it slips in'],
      ['Repair', 'what to do when the lemon rolls away'],
    ]);
  }
  keyCard(s, 'An old observation: what is easy for a child, like picking up a coin, is hard for a robot (**Moravec’s paradox**).', 0.6, 5.92, 12.13, 0.65, 17);
  src(s, cites('moravec1988'));

  // ━━━━━━━━━━ program or VLA
  s = D.slide(
    'Text left',
    'Write a program, or move directly?',
    [
      'A language model can also stay as it is and **write a program** that calls the skills of the robot (C6).',
      '**Water ten plants:** a program can do it.',
      '**Fold a shirt:** there is no skill “fold” to call. This is a case for a VLA.',
      'Many robots use both (D3.7).',
    ],
    `TWO WAYS TO USE A LANGUAGE MODEL (4 min)
COMPARE
- Time per decision: seconds against a fraction of a second.
- New task: a new sentence is enough if the skills exist; a VLA often needs new demonstrations.
- Checking: a program can be read and tested before it runs. C6 used a checker for plans. The seven numbers of a VLA cannot be judged by reading.

STATE OF THE DISCUSSION: in December 2026 developers connected a product of OpenAI that operates computers to robots. In an article in Fortune (16 December 2026) the roboticist Sergey Levine praises such demonstrations and adds that they mostly deal with seeing and with moving objects, and that a plan has to fit the physical world and the abilities of the robot.

Ask for more examples and let the class sort them: set the table, tie a shoe, sort the post, close a zip.`,
  );
  D.table(
    s,
    [
      ['', 'It writes a program', 'It moves directly (VLA)'],
      ['**Its answer**', 'calls of skills', 'movements'],
      ['**It looks**', 'every few seconds', 'several times per second'],
      ['**New task**', 'a new sentence, if the skills exist', 'often new demonstrations'],
      ['**Check before it runs**', 'you can read it', 'you can only test it'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [1.95, 2.54, 2.54], fs: 16.5, rowH: [0.5, 0.7, 0.75, 0.95, 0.85] },
  );
  keyCard(s, 'Ask for every task: is a list of skills enough?', 5.7, 5.6, 7.03, 0.8, 18);

  // ════════════════ D3.2
  D.section('D3.2 Writing movements', 'D3.2');

  //   animation D3_part1_slide13_topic2_opener.gif made by D3/D3_shared_opener_animations.py, part "o2"
  s = opener(
    'D3.2',
    'How do you write down a movement?',
    ['A movement is smooth. Tokens come one after the other. How do they fit together?'],
    'About 54 minutes',
    `TRANSITION (1 min)
Teal: a smooth movement. Orange: the same movement written with 4, 6, 8, 12 and up to 32 steps.

Ask: "How many steps would you give the robot?" Write the answers on the board. In the exercise the students find out themselves, with a cake.

If they know A3.3: this is the same staircase as in an analog-digital converter. There a voltage was cut into steps, here it is a movement.

THE PLAN OF THIS TOPIC: first what the numbers mean, then three ways to write them (bins, compressed tokens, flow), and at the end how many movements the robot gets at once.`,
  );
  await D.fit(s, G + 'D3_part1_slide13_topic2_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a smooth wave and its staircase with 4 to 32 steps');

  // ━━━━━━━━━━ what is an action
  s = D.slide(
    'Text left',
    'What is one movement?',
    [
      'First somebody has to decide what the numbers mean.',
      '**Hand or joints?** “Hand 20 mm to the left” fits many robots. “Joint 3 to 41°” fits only one, but needs no inverse kinematics.',
      '**How often?** For moving cups 5 times per second is enough. For folding cloth 50 is usual.',
    ],
    `WHAT IS AN ACTION? (4 min)
In the literature one movement command is called an ACTION. All rows of the table are in use.

ONE ARM WITH HAND COMMANDS: change of place and direction of the hand, and the gripper. RT-2 and OpenVLA work like this.
ONE ARM WITH JOINT COMMANDS: the small arm SO-101 has six motors, five for the joints and one for the gripper.
TWO ARMS (ALOHA): 14 numbers, 50 times per second: six joint angles and one gripper for each arm. The leader arms deliver exactly these numbers during a demonstration (D2, B2).
A DRIVING ROBOT needs speed and turning rate (B1).

A humanoid with 29 motors often gets goals for hands and body, and a second controller keeps the balance (B1.4, D3.7).

Ask: "How far does the hand move in one command, if it goes 65 mm per second?" With 5 commands per second 13 mm, with 50 commands 1.3 mm.

IF YOU CHANGE THE RATE from 5 to 50, all CHANGES (millimetres and degrees per command) get ten times smaller. A network that learned changes at one rate is wrong at the other. A target ("joint 3 to 41 degrees"), a speed (65 mm/s) and the opening of the gripper keep their numbers. But whoever plays targets faster than they were recorded gets an arm that moves faster (D2.5).`,
  );
  D.table(
    s,
    [
      ['Robot', 'The numbers say', 'How many', 'Per second'],
      ['One arm', 'how the hand moves and turns, gripper', '7', '3 to 15'],
      ['Small arm SO-101', '5 joint angles, gripper', '6', '30'],
      ['Two arms', '6 joint angles and a gripper each', '14', '50'],
      ['Driving robot', 'speed and turning rate', '2', '10'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.1, 2.63, 1.1, 1.2], fs: 16, rowH: [0.5, 0.85, 0.7, 0.62, 0.62] },
  );
  keyCard(s, 'One movement command is called an **action**. The agreement about its numbers, units and limits is the **action space**.', 5.7, 5.2, 7.03, 0.95, 17);
  src(s, `Typical values, among others from ${cites('kim2025openvla', 'zhao2023', 'black2025')}`, 5.7, 6.4, 7.03);
  D.deeper(s, 'D3.G2', 'Frames, rates and scales');

  s = D.slide(
    'Title only',
    'The same number, two meanings',
    null,
    `TWO MEANINGS (2 min)
Every row has already ruined a student project somewhere. The program gives no error message in any of these cases: 1.0 is a valid number in both columns.

THE GRIPPER is the classic: in one collection 1 means open, in another one it means closed. If both are mixed without care, the network learns both, and the hand opens at the wrong moment.

Ask: "How would you notice it before the arm moves?" In this order:
1. Print the smallest and the largest value of every number and compare them with the units and limits of the robot.
2. Draw the recorded way, or let a simulated arm follow it.
3. Only then let the real arm repeat the recording, without things on the table: slowly, with limits for speed, force and space, nobody within reach, and one person who knows the robot at the emergency stop.
NONE OF THESE ALONE IS ENOUGH: a slow arm still goes to the wrong place if metres and millimetres are mixed up, a slow arm can also injure somebody, and every stop takes time. The emergency stop is an additional measure and replaces no other protection (E3.1).
IF THE ARM STANDS IN A WRONG PLACE afterwards, nobody pulls it back while it is switched on. Arm down on a support, power disconnected, checked. An emergency stop is not enough (A5.7).
If all three agree, the numbers very probably mean what you think.

THE AXES: A2.1 has the rule for the right hand. In one robot the x axis points forward, in another one to the side.`,
  );
  D.table(
    s,
    [
      ['The number', 'Robot A', 'Robot B', 'If you mix them up'],
      ['Gripper **1.0**', 'open', 'closed', 'it lets go when it should hold'],
      ['Joint **1.0**', '1 degree', '1 radian = 57°', 'the arm swings far too wide'],
      ['Hand **0.05**', '0.05 m', '0.05 mm', 'no visible movement, or 1,000 times too much'],
      ['Axis **x**', 'forward', 'to the right', 'it goes sideways'],
    ],
    { x: 0.6, y: 1.45, w: 12.13, colW: [2.4, 2.5, 2.8, 4.43], fs: 19, rowH: [0.55, 0.75, 0.75, 0.75, 0.75] },
  );
  keyCard(s, '**A test before you train:** read one recorded demonstration back, without a network. First check units, axes and limits on the screen and in a simulation. Only then let the real robot repeat it: slowly, with limits, **nobody within reach**, and a person at the emergency stop.', 0.6, 5.35, 12.13, 1.15, 18);

  //   picture D3_part1_topic2_drift.png made by D3/D3_part1_figures_2d.py, part "drift"
  s = D.slide(
    'Text left',
    'Write the change, or write the place?',
    [
      '**Change:** “20 mm to the left”. It works at every place of the table. But the errors add up.',
      '**Place:** “go to 215 mm”. An error stays as small as it is. But the number depends on where the robot stands.',
      'Here every command has a random error of about 1 mm. After 50 changes the hand is typically 7 mm wrong, after 50 places still 1 mm.',
      'A camera that looks again corrects both.',
    ],
    `CHANGE OR PLACE (3 min)
The picture is our own calculation: 20 trials along one axis, each command with a random error of about 1 mm (standard deviation). The errors are independent and have the mean zero. The 7 mm come from 4,000 such trials.

WHY 7 AND NOT 50? Some errors go left, some right, and they partly cancel. The typical sum grows with the square root of the number: square root of 50 = 7.1. After 250 commands it is 16 mm. If every command were 1 mm too far to the same side (a wrong calibration), it would be 50 mm after 50 commands.

COMPARE WITH A1 or C4: a robot that counts the turns of its wheels has the same problem. Counting steps drifts, a landmark does not.

IN PRACTICE both are used, and a third one: all places of one second are given relative to the place at the beginning of this second. D3.G2 explains it.

Ask: "Which one would you use if the table is moved by 10 cm?" The change. The places would all be wrong by 10 cm.`,
  );
  await fig(s, A + 'D3_part1_topic2_drift.png', 'Two charts: with changes the errors of 20 trials spread to 15 mm after 100 movements, with places they stay near 1 mm', {
    cap: 'Own calculation: 20 trials, random error of about 1 mm per command',
  });
  D.deeper(s, 'D3.G2', 'A third way between both');

  //   picture D3_part1_topic2_ruler.png made by D3/D3_part1_figures_2d.py, part "ruler"
  s = D.slide(
    'Text left',
    'Way 1: write the number of a bin',
    [
      'A token is a whole number from a list. A movement can be 2.3 mm, or 2.31 mm. So we have to round.',
      'Cut the allowed range into equal **bins** and write the number of the bin. The robot moves to the middle of it.',
      'With 16 bins 2.3 mm becomes bin 10, and the arm moves 2.5 mm: 0.2 mm too far.',
      'Real models such as RT-2 have **256 tokens** for each number.',
    ],
    `BINS (4 min)
Calculate slowly: the range from -8 to +8 is 16 mm wide, 16 bins, so one bin is 1 mm wide. 2.3 lies 10.3 mm above the lower end: bin 10 (they are counted from 0). The middle of bin 10 is at 2.5.

THE LARGEST ERROR is half a bin: 0.5 mm here. With 256 bins: 16 / 256 = 0.06 mm per bin, 0.03 mm at most.

YOUR TURN: which bin gets -5.8 mm? (-5.8 + 8) = 2.2, so bin 2, read back as -5.5 mm.

WHY 256? One practical reason: these entries of the list were easy to get, because the language model hardly used them. And 256 steps are fine enough: the next slide shows it.

TOKENS AND BINS ARE NOT ALWAYS EQUALLY MANY. RT-2 cuts every range into 256 equal bins. The program of OpenVLA also has 256 tokens, but it draws 256 LINES from one end of the range to the other. Between them lie 255 bins, each with its middle, and the last two tokens mean the same bin. This sounds like a detail. After the exercise we come back to it.

A LINK FOR STUDENTS OF ARTIFICIAL INTELLIGENCE: guessing a number (regression) has become choosing one of 256 classes (classification).`,
  );
  await fig(s, A + 'D3_part1_topic2_ruler.png', 'A ruler from minus 8 to plus 8 millimetres with 16 bins: 2.3 mm falls into bin 10 and is read back as 2.5 mm');
  formula(s, 'D3_part1_eq_bin1', ['Which bin?', 'Count from the left end'], 5.7, 5.2, 7.03, 1.25, { fs: 22, split: 4.6, size: 16 });

  //   animation D3_part1_slide15_topic2_bins.gif made by D3/D3_part1_animations_2d.py, part "bins"
  s = D.slide(
    'Text left',
    'Fifty small errors make a large one',
    [
      'The hand moves for one second, from the lemon to the bowl. That takes 50 movements, and each one is rounded to a bin.',
      'With 4 bins the hand ends **24 mm** beside the goal. With 256 bins it is less than **0.1 mm**.',
      'The arm does not see its error until the camera looks again.',
      '**More bins cost nothing extra:** one number is one token, with 16 bins or with 256.',
    ],
    `ERRORS ADD UP (3 min)
All values are calculated for the movement in the animation: 20 cm to the side in one second, 50 commands, range -8 to +8 mm per command. Distance from the goal after one second: 4 bins 24 mm, 8 bins 10 mm, 16 bins 8 mm, 32 bins 3 mm, 64 bins about 1 mm, 256 bins 0.1 mm.

THE WORST CASE with 16 bins: 50 times half a millimetre = 25 mm in each direction, forward and to the side. Both together are the square root of 25² + 25² = 35 mm. The real sums are 7 and -3 mm, together 7.6 mm, because some errors go one way and some the other.

Ask: "So why not a million bins?" The list of tokens would be a million entries longer, and each entry would appear so rarely in the examples that the network could not learn it.

In the exercise bins can fail in another way, too. Do not say more now.`,
  );
  await fig(s, G + 'D3_part1_slide15_topic2_bins.gif', 'Animation: one second of movement written with 4 to 256 bins, the hand ends closer to the goal with more bins', {
    key: 'Left: the movement (teal) and what was written (orange). Right: the way of the hand, seen from above.',
  });

  // ━━━━━━━━━━ range
  s = D.slide(
    'Text left',
    'One strange value can spoil all bins',
    [
      'Bins need a range. The easy choice is: from the smallest to the largest value in the examples.',
      'But examples contain accidents. Somebody bumps into the arm, and one value is 25 times too large. Nearly all normal movements then share **20 of 256 bins**.',
      'Better: leave out the lowest and the highest 1% of the values.',
    ],
    `THE RANGE (3 min)
The numbers are calculated: 20,000 normal values (bell curve, 1.6 mm) and 60 wrong ones around 90 mm. That is 0.3% bad data. The range from the smallest to the largest value is 104 mm, one bin is 0.41 mm wide. 98% of the values lie between -3.7 and +3.9 mm and use only 20 bins (all 20,000 normal values use 31). With the better rule a bin is 0.03 mm wide.

THE NAME: the value below which 1% of the data lie is called the 1st percentile. OpenVLA uses the range from the 1st to the 99th percentile.

ADVICE for every project with learned movements: draw a histogram of each number before you train. It takes five minutes.

A SECOND MISTAKE: somebody fine-tunes a model on a new robot and forgets to use the range of the new data. The arm then moves in the right direction, but by the wrong distance.

LINK TO A3: first choose the measuring range of a converter, then the number of bits.`,
  );
  {
    const mk = (y, t, sub, on, col) => {
      D.card(s, 5.7, y, 7.03, 1.72);
      D.txt(s, t, { x: 5.95, y: y + 0.1, w: 6.5, h: 0.34, fontSize: 17, bold: true });
      for (let i = 0; i < 64; i++)
        s.addShape(S.rect, { x: 5.95 + (i / 64) * 6.53, y: y + 0.55, w: 6.53 / 64 - 0.015, h: 0.55, fill: { color: on(i) ? col : 'D5DCE1' }, line: { type: 'none' }, objectName: 'Bin' });
      D.txt(s, sub, { x: 5.95, y: y + 1.2, w: 6.5, h: 0.4, fontSize: 15, color: X.G });
    };
    mk(1.4, 'Range with the accidents', 'Orange: the bins for the normal movements. Grey: hardly ever used.', (i) => i >= 1 && i < 6, X.A);
    mk(3.3, 'Range without the lowest and the highest 1%', 'All bins work. Values outside are cut off.', () => true, X.S);
  }
  big(s, 5.7, 5.2, 3.4, '0.41 mm', 'one bin, with the accidents', X.A, 1.3);
  big(s, 9.33, 5.2, 3.4, '0.03 mm', 'one bin, without them', X.S, 1.3);
  src(s, `Own calculation: 60 wrong values among 20,060. The rule is used in ${cites('kim2025openvla')}`, 5.7, 6.6, 7.03);

  // ━━━━━━━━━━ slow
  s = D.slide(
    'Text left',
    'One token after the other takes time',
    [
      'For each token the whole network runs once.',
      'Two arms need 14 numbers: six joints and a gripper each. With 50 commands per second this makes 14 × 50 = **700 tokens** for one second.',
      'In our calculation the network then writes for ten seconds, and the arms move for one.',
      'Ways out: write **fewer tokens**, write them **all at once**, or write no tokens at all.',
    ],
    `SPEED (3 min)
The animation runs in real time. Let the class wait for the first bar. Ten seconds are long when everybody is silent.

WHERE THE NUMBERS COME FROM: the paper on the method FAST (January 2025) gives 700 tokens without and 53 tokens with compression for folding a T-shirt with two arms. It says that π0-FAST needs about 750 ms for one second of movement and π0 with flow matching about 100 ms, on one graphics card (RTX 4090). The first bar is OUR calculation from these numbers: 700 / 53 x 0.75 s = 9.9 s, if the time grows with the number of tokens. It is not a measurement.

OpenVLA writes 7 tokens per command and manages about 6 commands per second: 24 ms per token.

Newer graphics cards make all bars shorter. The order stays.

WHY NOT WRITE ALL TOKENS AT THE SAME TIME? Because each token is chosen with the earlier ones in view. Some models do it all the same (parallel decoding). It is quick, and it works if the teachers agree. A study with OpenVLA (OpenVLA-OFT, 2025) measured 4.2 movements per second with one token after the other, and 109 with all tokens of 8 movements at once, both with bins and on the same graphics card.`,
  );
  //   animation D3_part1_slide17_topic2_slow.gif made by D3/D3_part1_animations_2d.py, part "slow"
  await fig(s, G + 'D3_part1_slide17_topic2_slow.gif', 'Animation in real time: three bars show how long a network needs for one second of movement: 9.9 s, 0.75 s and 0.10 s', {
    src: `Lower bars: ${cites('pertsch2025')}, one RTX 4090. Upper bar: calculated from them`,
  });
  keyCard(s, 'Only the two lower ways are fast enough.', 5.7, 4.75, 7.03, 0.85);

  //   animation D3_part1_slide18_topic2_dct.gif made by D3/D3_part1_animations_2d.py, part "dct"
  s = D.slide(
    'Text left',
    'Way 2: compress first, like a photo',
    [
      'One movement is nearly the same as the next. Writing all of them is a waste.',
      'A JPEG photo has the same problem. It is stored as a **sum of waves**, and tiny waves are left out.',
      'The method **FAST** (2025) does this with movements. In the animation 50 commands become 3 numbers that are not zero. The curve built from them is nearly the same.',
    ],
    `COMPRESSION (4 min)
The animation calculates the waves (a cosine transform) of the sideways movement that we had before. Only three of the 50 numbers are not rounded to zero: -28, 18 and 1.

OUR MOVEMENT IS VERY SMOOTH. A real one, recorded by a person, trembles a bit and needs more waves. The next slide has measured numbers.

DEMONSTRATION: ask a student to describe the way from the door to the desk. The answer is not "left foot 40 cm, right foot 40 cm ...", it is "straight on, then left". That is compression.

THE RISK: if one of the few tokens is wrong, the whole second is wrong, not one step.

AFTER THE WAVES FAST joins numbers that often appear together into one token. The word lists of language models are made with the same method.`,
  );
  await fig(s, G + 'D3_part1_slide18_topic2_dct.gif', 'Animation: a movement curve is rebuilt from more and more cosine waves, most of them are zero', {
    key: 'Slow parts of a movement are kept, tiny trembling is left out.',
    src: `Method: ${cites('pertsch2025')}. The example is our own calculation`,
  });
  D.deeper(s, 'D3.G3', 'How rounding makes tokens');

  s = D.slide(
    'Text left',
    'How much does compression save?',
    [
      'The more commands a robot gets per second, the more equal they are, and the more one saves.',
      'A slow arm with 5 commands per second needs a little more than half of the tokens. Two fast arms need 53 instead of 700.',
      'At this speed the first way hardly learns. A network that repeats the last number is already nearly right, so it has little reason to learn more.',
    ],
    `MEASURED NUMBERS (2 min)
The bars are from the paper on FAST (2025), average number of tokens for one second of movement. Factors: 1.75, 5.0 and 13.2.

WHY FAST ROBOTS LEARN BADLY WITH BINS: at 50 commands per second two neighbouring commands differ very little. A network that copies the last token is nearly always nearly right. The training sees a small error and stops improving, although the robot does not do its task. After the compression each token carries something new.

The paper reports up to five times less training time than for a flow model with the same data.

Ask: "Which robot in the table would you compress first?" The one with 50 commands per second.`,
  );
  bar(
    s,
    ['One arm, 5 per second', 'Clearing a table, 20 per second', 'Two arms, 50 per second'],
    [
      ['One token per number', [35, 140, 700], 'a'],
      ['Compressed with FAST', [20, 28, 53], 't'],
    ],
    5.7,
    1.35,
    7.03,
    4.7,
    { hi: 800, f: '#,##0', cf: 15, df: 18, title: 'Tokens for one second of movement', alt: 'Bar chart: 35 and 20 tokens for a slow arm, 140 and 28 for clearing a table, 700 and 53 for two arms' },
  );
  src(s, cites('pertsch2025'), 5.7, 6.4, 7.03);

  //   picture D3_part1_slide19_topic2_mean.png made by D3/D3_part1_animations_2d.py, part "flow"
  s = D.slide(
    'Text left',
    'The average of two good ways can be bad',
    [
      'Why tokens at all? A network could give plain numbers, 2.3 mm directly.',
      'Look at the vase. Half of the teachers passed it on the left, half on the right. Both are right.',
      'A network that learns to keep the squared distance to **all** examples small gives their average. It goes into the vase.',
      'So the output must be able to say “left” or “right”, and leave out the middle.',
    ],
    `SEVERAL RIGHT ANSWERS (3 min)
The picture: 60 made-up demonstrations, 30 on each side. The black line is the calculated average.

ON THE BOARD: left = +60 cm, right = -60 cm. Which single number has the smallest squared distance to both? 0. Which number is always wrong? 0.

DEMONSTRATION: two people meet in a corridor. Each can go left or right. If both do the average, they collide.

THE THEORY was in D2.4 (from noise to movement). Here we need the result only.

WHY "SQUARED"? The distance decides which single number is best. Take three teachers: -60, -60 and +60 cm. The squared distance is smallest at the mean, -20 cm. The plain distance is smallest at the middle value (the median), -60 cm: here this is the way of the majority. With one teacher on each side every number between -60 and +60 is equally good for the plain distance. In all cases the network gives ONE answer and cannot say "left or right".

HOW THE WAYS HANDLE IT: bins give each bin its own percentage, so two far-away bins can both be likely. Flow starts with random noise, and the noise decides on a side (next slide).

DO PLAIN NUMBERS NEVER WORK? They work if all teachers do it in the same way. A study from 2025 (OpenVLA-OFT) reached very good results with them; it used the plain distance, not the squared one. It is a risk, no law.`,
  );
  await fig(s, A + 'D3_part1_slide19_topic2_mean.png', 'Demonstrations pass a vase on the left and on the right, their average goes through the vase', {
    key: 'With **bins** each bin has its own percentage. “Far left” and “far right” can both be likely.',
  });

  //   animation D3_part1_slide20_topic2_flow.gif made by D3/D3_part1_animations_2d.py, part "flow"
  s = D.slide(
    'Text left',
    'Way 3: start with noise and let it flow',
    [
      'This way needs no tokens. It begins with a random scribble. The network gives every point a small arrow: go this way.',
      'After ten small steps the scribble is a smooth movement. The method is called **flow matching**.',
      'Here 18 scribbles become 18 paths, on both sides of the vase. None goes through it.',
      'All points of the path appear at the same time.',
    ],
    `FLOW MATCHING (4 min)
WHAT YOU SEE: every line is a whole path with 24 points. At step 0 all points are random. The colour shows on which side the path will end; the calculation does not use the colour.

WHERE DO THE ARROWS COME FROM? In this picture they are calculated exactly from 160 demonstrations. A network learns to imitate such arrows. The next slide shows how.

DEMONSTRATION: "Go to the nearest door in ten equal steps." After ten steps the class stands at two doors, and the wall between them is empty. (In a big class only imagine it.)

RUN IT TWICE with the same picture: left the first time, right the second. The answer depends on the random start. For tests this means: one trial says very little (part 2).

RELATIVES: diffusion (D2.4) is a close relative. Image generators work in the same way, their "movement" is a picture.

π0, SmolVLA and GR00T N1 write their movements like this.`,
  );
  await fig(s, G + 'D3_part1_slide20_topic2_flow.gif', 'Animation: random scribbles turn into smooth paths around both sides of a vase within ten steps', {
    key: 'The random start decides: left or right. A good flow stays out of the middle, because no example goes there.',
    src: `Method: ${cites('lipman2023', 'black2025')}. Our example with exact arrows`,
  });
  D.deeper(s, 'D3.G4', 'The formulas');

  //   animation D3_part1_topic2_arrow.gif made by D3/D3_part1_figures_2d.py, part "arrow"
  s = D.slide(
    'Text left',
    'How does the network learn the arrows?',
    [
      '1. Take one demonstration (teal) and random noise (grey).',
      '2. Mix them (violet).',
      '3. Show the mixture to the network and ask: which way leads from the noise to the demonstration?',
      '4. The right arrows (orange) are known, because we made the mixture ourselves. Compare, and change the network a little.',
      'Repeat this millions of times, with other demonstrations, other noise and other mixtures.',
    ],
    `HOW THE TRAINING WORKS (4 min)
In the animation the share of the demonstration in the mixture grows. For every mixture the right answer is the same: demonstration minus noise.

Ask: "What does the network see at the very beginning, when the mixture is only noise?" No hint about the demonstration. The best it can say is: go towards the middle of all demonstrations. Later, when the mixture leans to one side, the arrows point to this side. This is why one needs several small steps, see the next slide.

THE PICTURE AND THE SENTENCE are shown to the network as well. Therefore the arrows for "put the lemon into the bowl" lead to another movement than those for "wipe the table".

THIS IS SIMPLER THAN IT SOUNDS: no second network, no reward, only examples and a comparison. For the formulas see D3.G4.`,
  );
  await fig(s, G + 'D3_part1_topic2_arrow.gif', 'Animation: noise and a demonstration are mixed, orange arrows show the direction from the noise to the demonstration', {
    key: 'In use there is no demonstration. The network starts with noise and follows its own arrows.',
  });

  s = D.slide(
    'Text left',
    'How many steps does the flow need?',
    [
      'More steps cost time. What happens with fewer?',
      'With **one** big step every path hits the vase: that is the average again. At the start the network cannot know which side is meant.',
      'With three steps 5 of 100 paths still hit the vase, with ten steps none.',
      'π0 takes ten steps, GR00T N1 takes four.',
    ],
    `HOW MANY STEPS (3 min)
THE CHART is our own calculation for the vase with exact arrows and 4,000 random starts: 100, 20.6, 5.2, 0.2, 0 and 0%. A path counts as a hit if its line touches the circle of the vase. A real hand is wider than a line and would hit more often.

A SMALL NETWORK THAT WE TRAINED on the same demonstrations is a bit worse: with ten steps 2 to 3% of its paths hit the vase (D3.G4).

WHY DOES ONE STEP GIVE THE AVERAGE? In pure noise there is no hint about left or right. The best single arrow points to the middle. The decision is made on the way.

This is why many people work on methods with one or two steps. D3.G4 names one.

Ask: "Would ten steps also be necessary if all teachers had passed on the left?" No. Then the average is a good path, and one step would be enough.`,
  );
  bar(s, ['1', '2', '3', '5', '10', '20'], [['Paths that hit the vase', Object.values(N.vase.hit).map(r0), 'a']], 5.7, 1.35, 7.03, 4.6, {
    hi: 115,
    f: '0"%"',
    df: 18,
    cf: 18,
    xt: 'Number of steps',
    title: 'Paths that hit the vase',
    alt: `Bar chart, paths that hit the vase with 1, 2, 3, 5, 10 and 20 steps: ${Object.values(N.vase.hit).join(', ')} percent`,
  });
  src(s, `Own calculation with 4,000 random starts. Steps of the models: ${cites('black2025', 'nvidia2025gr00t')}`, 5.7, 6.4, 7.03);
  D.deeper(s, 'D3.G4', 'With a trained network');

  // ━━━━━━━━━━ one large look
  s = D.slide(
    'Title only',
    'One large look, ten small steps',
    null,
    `WHY FLOW IS FAST (2 min)
THE LARGE NETWORK runs once per answer. It has to read hundreds of tokens, and this costs most of the energy and memory.
THE SMALL NETWORK, the action expert, runs ten times, but each run is short, and it makes all 50 movements together.

THE TIMES are from the paper on π0 (2024), measured on a graphics card for desktop computers (RTX 4090): 14 ms for turning the pictures into tokens, 32 ms for the large network, 27 ms for the ten steps. Together 73 ms.

COMPARE with "one token per number": there the LARGE network runs once for every number, 700 times.

Ask: "Which part would you make smaller for a robot with a weak computer?" Both. SmolVLA has a smaller language model, smaller pictures and a small expert (D3.4).`,
  );
  [
    ['Pictures to tokens', '14 ms', 'once', X.S, 2.7],
    ['Large network reads all', '32 ms', '3 billion parameters, once', X.T, 4.4],
    ['Action expert', '27 ms', '0.3 billion parameters, ten times', X.A, 3.9],
  ].reduce((x, r) => {
    box(s, r[0], r[2], x, 1.75, r[4], 1.35, r[3], { fs: 19, fs2: 15 });
    D.txt(s, '**' + r[1] + '**', { x, y: 3.2, w: r[4], h: 0.55, fontSize: 28, align: 'center', color: r[3] });
    return x + r[4] + 0.565;
  }, 0.6);
  D.line(s, 3.36, 2.42, 3.82, 2.42, { arrow: true, w: 3, color: X.INK });
  D.line(s, 8.32, 2.42, 8.78, 2.42, { arrow: true, w: 3, color: X.INK });
  big(s, 0.6, 4.2, 3.87, '73 ms', 'for one answer of π0', X.INK, 1.45);
  big(s, 4.73, 4.2, 3.87, '50', 'movements in this answer', X.A, 1.45);
  big(s, 8.86, 4.2, 3.87, '1 s', 'of work for two arms', X.S, 1.45);
  keyCard(s, 'With one token per number the **large** network would have to run 700 times for the same second.', 0.6, 5.85, 12.13, 0.72, 18);
  src(s, `Measured by the authors on one RTX 4090: ${cites('black2025')}`);
  D.deeper(s, 'D3.G5', 'Why the look is reused');

  //   animation D3_part1_slide22_topic2_chunk.gif made by D3/D3_part1_animations_2d.py, part "chunk"
  s = D.slide(
    'Text left',
    'Chunks: think once, move fifty times',
    [
      'A robot that stops to think after every movement is slow. Therefore the network gives many movements at once, often 50. They are called a **chunk**.',
      'The arm carries out the chunk. At the same time the network works on the next one.',
      'In the drawing the arm moves for 3.6 of 5 seconds if it waits, and for 4.7 seconds if the network thinks ahead.',
    ],
    `CHUNKS (3 min)
The animation is a drawing to scale: thinking takes 0.35 s, a chunk is 1 s long. These are example values, slower than π0 on a large graphics card.

STOP AND THINK: 0.35 s thinking, 1 s moving, and so on. In 5 s the arm moves 3.6 s.
THINK WHILE MOVING: only the first answer costs time. In 5 s the arm moves 4.65 s (rounded 4.7).

SMOOTHER, TOO: the 50 movements were planned together. With single movements the arm trembles, because every answer is a bit different.

A NEW PROBLEM: the next chunk was calculated from a picture that is 0.45 s old (0.35 s of thinking and 0.1 s of reserve). Where the old and the new chunk meet, the arm may jerk. The answer to this (real-time chunking) comes in part 2, D3.5.

THE NAME: chunk means a thick piece, for example of bread.`,
  );
  await fig(s, G + 'D3_part1_slide22_topic2_chunk.gif', 'Animation: time lines of a robot that stops to think and of a robot that thinks while it moves', {
    key: 'Without chunks the arm would wait 0.35 s after every single movement.',
    src: `Chunks were made popular by ${cites('zhao2023')}`,
  });

  s = D.slide(
    'Text left',
    'During a chunk the robot does not look',
    [
      'The chunk was made from one picture. If somebody takes the lemon away, the gripper still closes, on nothing.',
      'How far do things move in this time?',
      'Somebody pulls a cup away at 15 cm/s: after half a second it is **7.5 cm** further.',
      'A common compromise: ask for 50 movements, use the first 25, then take the next answer.',
      'The arm does not see a hand, either. **Nobody within reach** while a network moves a real arm.',
    ],
    `HOW BLIND? (3 min)
THE TABLE is a multiplication. 5 cm/s is a slow conveyor belt, 15 cm/s a calm hand, 50 cm/s a quick hand.

HALF A CHUNK: the authors of π0 used 25 of 50 movements for folding: a look every half second.

Ask: "Which length for a robot that catches a ball? Which for one that folds a shirt on a table?" Short for the ball. Long for the shirt, it does not run away.

SAFETY: the arm does not see a hand that comes near, either. For a hand that reaches into a machine the rules for protective devices calculate with 2 m/s: 1 m in half a second (E3). So nobody plays the person with the cup beside a real arm that is moved by a network: nobody within reach while it moves. A camera with a network is no protective device, however often it looks. Working next to a moving arm needs the measures of E3.1.

THE WORDS FROM CONTROL (A2.5): during the chunk the arm is an open loop, looking again closes the loop.

IN THE EXERCISE the cake turns slowly. Your job is to find the best number of movements between two looks.`,
  );
  D.table(
    s,
    [
      ['A look every …', '0.2 s', '0.5 s', '1 s'],
      ['5 cm/s, slow belt', '1 cm', '2.5 cm', '5 cm'],
      ['15 cm/s, calm hand', '3 cm', '**7.5 cm**', '15 cm'],
      ['50 cm/s, quick hand', '10 cm', '25 cm', '50 cm'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.8, 1.41, 1.41, 1.41], fs: 17.5, rowH: [0.55, 0.72, 0.72, 0.72] },
  );
  formula(s, 'D3_part1_eq_blind', ['15 cm/s × 0.5 s', '= 7.5 cm'], 5.7, 4.65, 7.03, 1.2, { fs: 20, split: 4.9, size: 17 });
  src(s, `25 of 50 movements: ${cites('black2025')}`, 5.7, 6.1, 7.03);

  // ━━━━━━━━━━ side by side
  s = D.slide(
    'Title only',
    'Four ways to write a movement',
    null,
    `SUMMARY OF D3.2 (3 min)
Hide the last two columns with a sheet of paper and let the class fill them in.

THERE IS NO WINNER. What the best choice is depends on the robot: how many joints, how fast, how strong is the computer, do the teachers agree?

THE WAYS ARE ALSO MIXED: π0.5 (2025) learns with compressed tokens, because this trains quickly, and it moves with flow, because this is fast.

BINS ARE SLOW only if the tokens are written one after the other. If all are written at once, bins are as fast as plain numbers (OpenVLA-OFT, 2025).

PLAIN NUMBERS are the fourth line. The network gives one answer. If it learned with the squared distance, this is the average of the teachers, with the plain distance the middle value (median). They came back in 2025: with chunks and careful examples they reached very good results in a study with OpenVLA, which used the plain distance.

THE MODELS change every few months. The three questions in the head of the table stay: what does the network give, how fast is it, can it say left OR right?`,
  );
  D.table(
    s,
    [
      ['', 'The network gives', 'How fast?', 'Left or right?'],
      ['**Bins**', 'one token for each number', 'slow, if one token follows the other', 'yes'],
      ['**Compressed tokens**', 'a few tokens for one second', 'medium', 'yes'],
      ['**Flow**', 'all movements together, after 4 to 10 small steps', 'fast', 'yes'],
      ['**Plain numbers**', 'all movements together, in one step', 'fast', 'no, only one answer, often the average'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.7, 4.3, 2.7, 2.43], fs: 18, rowH: [0.55, 0.78, 0.78, 0.78, 0.78] },
  );
  keyCard(s, '**Mixtures are common.** The model π0.5 learns with compressed tokens, because that trains quickly, and moves with flow, because that is fast.', 0.6, 5.35, 12.13, 0.95, 18);
  src(s, `Bins: ${cites('zitkovich2023')}; compressed: ${cites('pertsch2025')}; flow: ${cites('black2025')}; plain, and bins at once: ${cites('kim2025oft')}; mixture: ${cites('black2025pi05')}`);

  // ════════════════ D3.3
  D.section('D3.3 Where the examples come from', 'D3.3');

  //   animation D3_part1_slide24_topic3_opener.gif made by D3/D3_shared_opener_animations.py, part "o3"
  s = opener(
    'D3.3',
    'Where do the examples come from?',
    ['The web is full of text and pictures. It is almost empty of robot movements.'],
    'About 37 minutes',
    `TRANSITION (1 min)
Each layer is smaller than the one above it. All of them flow into the same network at the bottom.

Teal: pictures and text of the web. Violet: videos in which people do something with their hands. Green: simulation. Orange: real robots, the smallest layer.

Ask: "Why is the orange layer so small?" Because one hour of robot data costs one hour of a robot and one hour of a person. Nobody can download it.

The widths in the picture are a sketch. Numbers follow in a moment.`,
  );
  await D.fit(s, G + 'D3_part1_slide24_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: four layers of data, from web pictures to real robots, flow into one point');

  s = D.slide(
    'Text top',
    'Three stages of training',
    ['First the web, then many robots, then **your** robot. Each stage uses fewer examples than the one before and starts from its result.'],
    `THREE STAGES (4 min)
STAGE 1, THE WEB: companies train vision-language models. People in robotics can download some of them: PaliGemma, Qwen, SmolVLM and others.

STAGE 2, MANY ROBOTS: this is called pretraining. OpenVLA used 970,000 demonstrations and trained for 14 days on 64 graphics cards. π0 used about 10,000 hours of robot data.

STAGE 3, YOUR ROBOT: fine-tuning. For a simple task about 50 demonstrations and some hours on one graphics card. A university or a small company can do this. Topic D3.6 shows it step by step.

COMPARE WITH PEOPLE: school, vocational training, the first weeks in a new company.

THE BORDERS MOVE: the company Physical Intelligence says that its newest model π1 (December 2026) had robot movements in the training from the start, together with text, pictures and video.

Ask: "What happens if you leave out stage 2?" We shall try it in a small experiment.`,
  );
  [
    ['1  The web', 'What is a lemon?', 'billions of pictures with texts', 'months, thousands of graphics cards', 'a few large companies', X.T],
    ['2  Many robots', 'How do arms move?', '970,000 demonstrations (OpenVLA)', '14 days, 64 graphics cards', 'companies, large groups', X.S],
    ['3  Your robot', 'How do I do it here?', 'about 50 demonstrations', 'hours, 1 graphics card', 'you', X.A],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.13,
      w = 3.87;
    box(s, r[0], r[1], x, 2.3, w, 1.0, r[5], { fs: 21, fs2: 16 });
    D.card(s, x, 3.42, w, 2.85);
    [['Examples', r[2]], ['Time', r[3]], ['Who does it', r[4]]].forEach((q, j) => {
      D.txt(s, q[0], { x: x + 0.22, y: 3.52 + j * 0.92, w: w - 0.4, h: 0.3, fontSize: 14, color: X.G });
      D.txt(s, '**' + q[1] + '**', { x: x + 0.22, y: 3.82 + j * 0.92, w: w - 0.4, h: 0.5, fontSize: 16 });
    });
    if (i < 2) D.line(s, x + w + 0.02, 2.8, x + 4.11, 2.8, { arrow: true, w: 3, color: X.INK });
  });
  src(s, `Stage 2: ${cites('kim2025openvla')}. Stage 3: ${cites('lerobot_smolvla')}`);

  // ━━━━━━━━━━ the gap
  s = D.slide(
    'Text left',
    'A billion hours of reading, 10,000 hours of moving',
    [
      'A large language model has read about 15 trillion tokens. A person who reads day and night would need more than **100,000 years**.',
      'π0 learned from about 10,000 hours of robot movements. That is **a little more than one year**.',
      'Because of this gap people look for substitutes: films of people, simulation, and recordings that many laboratories share.',
    ],
    `THE GAP (3 min)
CALCULATE IT TOGETHER
- 15 trillion tokens: the number that Meta gave for Llama 3 (2024).
- We assume 4 tokens per second for a person who reads.
- 15,000,000,000,000 / 4 = 3.75 trillion seconds = 1.04 billion hours = 119,000 years.
- 10,000 hours / 8,760 hours per year = 1.14 years.

THE SCALE is logarithmic: the same distance always means the same factor. On a normal scale the first bar would be 2,600 times as long as the second one and 100,000 times as long as the third.

IS THE COMPARISON FAIR? Not quite. One hour of robot data contains many pictures, far more bytes than one hour of reading. But neighbouring pictures are almost equal. Take it as a rough size.

402,730 HOURS OF FILMS: NVIDIA used these for GR00T 2 (November 2026), films from cameras on people's heads. That is 46 years.

Ask: "How long would 50 robots need for 10,000 hours?" 200 hours each, five weeks of work.`,
  );
  bar(s, ['Reading of a language model', 'Films of people (GR00T 2)', 'Robot movements (π0)'], [['Hours', [1040000000, 402730, 10000], 't']], 5.7, 1.35, 7.03, 4.4, {
    dir: 'bar',
    cols: ['5B51B8'],
    log: true,
    lo: 1,
    hi: 300000000000,
    f: '#,##0',
    cf: 16,
    df: 18,
    gap: 40,
    title: 'Hours, on a logarithmic scale',
    alt: 'Bar chart with logarithmic scale: a language model has read for about a billion hours, films of people 402,730 hours, robot movements 10,000 hours',
  });
  cap(s, 'On a normal scale the first bar would be 100,000 times as long as the last one.', 5.7, 5.85, 7.03, 0.3);
  src(s, `${cites('grattafiori2024', 'nvidia2026gr00t2', 'black2025')}. Reading time: own calculation with 4 tokens per second`, 5.7, 6.35, 7.03);

  // ━━━━━━━━━━ five sources
  s = D.slide(
    'Title only',
    'Five kinds of examples',
    null,
    `FIVE KINDS (4 min)
Go through the table line by line. Cover the last column and let the students find the weak point.

FILMS OF PEOPLE: a human hand has five fingers and more than 20 joints, a simple gripper has two fingers and one motor. The next slide shows what can be taken over.

SIMULATION: cheap and safe, and the true positions are known. Cloth, cables, liquids and friction are difficult (C2). NVIDIA used 780,000 simulated recordings for GR00T N1 (2025).

GENERATED FILMS: a video model makes new scenes. Topic D3.8.

STEERED ROBOTS: a person moves the robot from a distance, with a leader arm or with controllers (teleoperation). The leader arm is a second, light arm whose motors are not driven; the arm at work stands so far away that nobody can reach it, also not the person who steers. SAFETY: nobody leads a real arm by hand with a program of their own. If the arm at work itself is to be led by hand, only with the function that the maker has built in for this, with a trained person and after a risk assessment (A2.4, E3.1). A good operator records 30 to 60 short demonstrations per hour, if nothing breaks. (Rule of thumb, please test it in your own group.)

THE ROBOT'S OWN WORK is a sixth kind: robots at work send home the cases in which they failed, and a person corrects them (D2.3, D5).

Ask: "You have 10,000 euros. Which kind would you buy?" A good answer names the task first.`,
  );
  D.table(
    s,
    [
      ['Source', 'How much is there?', 'Movements in it?', 'Weak point'],
      ['**Web pictures and text**', 'billions', 'no', 'force, and the body of the robot'],
      ['**Films of people**', 'over 400,000 hours', 'of hands, not of grippers', 'a hand has more than 20 joints'],
      ['**Simulation**', 'as much as you can compute', 'yes', 'cloth, liquids and friction'],
      ['**Generated films**', 'as much as you can compute', 'guessed afterwards', 'can look right and be wrong'],
      ['**Steered real robots**', 'thousands of hours', 'yes, the real ones', 'one hour costs an hour of a person'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 3.1, 2.6, 3.68], fs: 17, rowH: [0.52, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  keyCard(s, 'The real robot is the smallest source, and the only one that shows **its own** movements.', 0.6, 5.7, 12.13, 0.75, 18);
  src(s, `State: December 2026. Sizes: ${cites('kadam2026', 'nvidia2026gr00t2', 'nvidia2025gr00t', 'black2025')}`);

  //   animation D3_part1_topic3_hand.gif made by D3/D3_part1_figures_2d.py, part "hand"
  s = D.slide(
    'Text left',
    'What can a robot learn from a film of a hand?',
    [
      'A person puts the lemon into the bowl. A camera films it.',
      '**This can be taken over:** what is moved, in which order, the way of the wrist, the moment of closing.',
      '**This cannot:** the angles of five fingers, the force, and what the person felt.',
      'There are many more films of hands than recordings of robots. Newer models use them before the first robot data.',
    ],
    `FILMS OF PEOPLE (3 min)
In the drawing the wrist and the gripper follow the same way. The fingers do something that the gripper cannot do.

HOW DO YOU GET THE WAY OF THE WRIST? A second program finds the hand in every picture, or the person wears a camera on the head and trackers at the wrists.

THE GRIPPER closes when thumb and finger come together. This is a translation made by people.

HOW MUCH IS THERE? NVIDIA reports 20,854 hours for GR00T N1.7 (April 2026) and 402,730 hours for GR00T 2 (November 2026). The company has published 100,000 hours of them.

WHAT DOES IT BRING? A study by NVIDIA (EgoScale, 2026) reports that the average success of a robot hand rose by 54% compared with a training without the films. The authors tested their own method.

PRIVACY: films from a camera on the head show homes and other people. Somebody has to ask them. E3 comes back to this.`,
  );
  await fig(s, G + 'D3_part1_topic3_hand.gif', 'Animation: a hand carries a lemon into a bowl, below it a gripper follows the same way', {
    key: 'The way is the same. The fingers are not.',
    src: `Films in training: ${cites('kareer2025', 'zheng2026egoscale', 'nvidia2026gr00t2')}`,
  });
  D.deeper(s, 'D3.G7', 'From films to movements');

  // ━━━━━━━━━━ many laboratories share
  s = D.slide(
    'Text left',
    'Many laboratories share their recordings',
    [
      'A single laboratory records a few thousand demonstrations. In 2023 a group of 21 institutions put theirs together: **Open X-Embodiment**.',
      'The paper counts more than one million recordings from 22 types of robots. The table of the project lists 2.4 million in December 2026.',
      '**Embodiment** means the body of the robot. The hope: what one body has learned helps another one.',
    ],
    `SHARED DATA (3 min)
TWO NUMBERS THAT ARE OFTEN MIXED UP
- The paper (October 2023): more than 1 million recorded trajectories from 22 robot types, 60 data sets, 34 laboratories, 21 institutions.
- The table that is linked from the project page (read on 26 December 2026): 72 data sets with together 2,419,193 episodes. The 60 data sets of the first version have 1,403,481 episodes in this table, the 12 later ones 1,015,712. Some data sets are simulated. So do not write "2.4 million recordings from 22 robots".

DID IT HELP? The authors trained with the recordings of 9 types of robots, all that the collection had at the time of the experiment. On average over five small data sets this shared network succeeded 50% more often than the method of the laboratory itself. For the large data sets a small network got worse, and only a very large one kept up or gained. Details in D3.G6.

THE LICENCE: the project writes that its material is under CC BY 4.0 and the software under Apache 2.0. The single data sets have their own authors, and one should name them.

Ask: "Which problem do you expect when 34 laboratories put their data together?" Remember the slide "The same number, two meanings".`,
  );
  bar(s, ['First version, 60 data sets', 'December 2026, 72 data sets'], [['Recordings in millions', [1.4, 2.42], 's']], 5.7, 1.35, 7.03, 2.9, {
    dir: 'bar',
    cols: ['0B8A8F'],
    hi: 2.9,
    f: '0.0',
    cf: 16,
    df: 18,
    gap: 45,
    title: 'Recordings in the table of the project, in millions',
    alt: 'Bar chart: 1.4 million recordings in the first version with 60 data sets, 2.4 million in December 2026 with 72 data sets',
  });
  big(s, 5.7, 4.5, 2.25, '34', 'laboratories, 2023', X.T, 1.4);
  big(s, 8.09, 4.5, 2.25, '22', 'types of robots, 2023', X.A, 1.4);
  big(s, 10.48, 4.5, 2.25, '72', 'data sets, 2026', X.S, 1.4);
  src(s, `${cites('openx2024')}; ${cites('oxe_table')}, read on 26 December 2026`, 5.7, 6.2, 7.03);
  D.deeper(s, 'D3.G6', 'When does sharing help?');

  // ━━━━━━━━━━ bodies
  //   pictures D3_part1_slide28_topic3_rb_*.png made by D3/D3_part1_title_picture_and_animations_3d.py, part "robots"
  s = D.slide(
    'Text top',
    'One network, many bodies',
    ['Robots differ in joints and cameras. One solution: the network gets a **form with 32 places**. Each robot fills in what it has, the rest stays zero. A label says which body it is.'],
    `MIXING BODIES (4 min)
The number is the number of motors in the robot model: SO-101 6, Panda 8 (7 joints and the gripper), Stretch 3 10, ALOHA 14, Unitree G1 29 without hands. The open program of π0 uses 32 places. (The paper speaks of 18, enough for the largest robot of the authors.)

THREE THINGS MUST BE MADE EQUAL
1. The length: fill up with zeros.
2. The scale: use the range of each robot, so that all numbers lie between -1 and 1 (the slide about bins).
3. The meaning: the same place should mean the same thing. If place 1 is a shoulder for one robot and a wheel for another, the network has to learn both, and shares less.

A SECOND SOLUTION: one large common network, and for each body its own small input and output. GR00T N1 works like this. The small experiment that comes next has one half of it: the part that sees and reads is common, and each toy robot has an output of its own, but no input of its own. D3.G6 compares the ways.

Ask: "Can the network of a robot dog help an arm?" With recognising things, yes. With moving, hardly.`,
  );
  {
    const R = [
      ['so', 'SO-101', 6],
      ['panda', 'Panda', 8],
      ['stretch', 'Stretch 3', 10],
      ['aloha', 'ALOHA', 14],
      ['g1', 'Unitree G1', 29],
    ];
    for (let i = 0; i < 5; i++) {
      const x = 0.6 + i * 2.46,
        w = 2.29;
      D.card(s, x, 2.55, w, 3.85);
      await D.fit(s, A + `D3_part1_slide28_topic3_rb_${R[i][0]}.png`, x + 0.12, 2.65, w - 0.24, 1.75, `Robot model ${R[i][1]}`);
      D.txt(s, `**${R[i][1]}**`, { x, y: 4.45, w, h: 0.32, fontSize: 17, align: 'center' });
      for (let k = 0; k < 32; k++)
        s.addShape(S.rect, {
          x: x + 0.2 + (k % 8) * 0.238,
          y: 4.87 + Math.floor(k / 8) * 0.238,
          w: 0.2,
          h: 0.2,
          fill: { color: k < R[i][2] ? X.A : 'D5DCE1' },
          line: { type: 'none' },
          objectName: 'Place',
        });
      D.txt(s, `${R[i][2]} of 32 places`, { x, y: 5.92, w, h: 0.32, fontSize: 15, color: X.G, align: 'center' });
    }
  }
  src(s, `Robot models: ${cites('menagerie')}. 32 places: ${cites('openpi')}`);
  D.deeper(s, 'D3.G6', 'Four ways to mix bodies');

  //   picture D3_part1_topic3_six.png made by D3/D3_part1_figures_2d.py, part "six"
  s = D.slide(
    'Text left',
    'An experiment with six toy robots',
    [
      'Does practice with other robots help a new one? We tried it with a **toy**: small computer pictures, a very small network.',
      'A toy robot sees coloured blocks and reads one word, for example “red”. It answers where the hand must go. 3 cm beside the block still counts as a success.',
      'Each robot has another camera, another table and other axes.',
      '**Network A** practised with five robots. **Network B** starts from zero. Both then learn the sixth. Each robot is the new one once.',
    ],
    `THE TOY (3 min)
Everything here is a simulation made for this lecture. There is no real robot, no contact, and the language has six words.

THE PICTURES have 32 x 24 pixels. The circle on the slide shows the block that is meant; the network does not see the circle. A trial counts as a success if the answer is closer than 3 cm to the right block on a table of about 60 x 45 cm.

THE NETWORK has about 13,000 parameters. Network A saw 1,000 examples of each of its five robots.

THE PLAN: each of the six robots is the new one once. For each of them there is one network A and there are two sets of demonstrations. That makes 12 trainings for every bar on the next slide. The 300 test pictures of a robot are the same for all networks.

Ask before you go on: "The new robot gives 50 demonstrations. How many of 100 trials does A solve, how many does B?" Write the guesses on the board.

WHY A TOY? With a real VLA one training costs thousands of euros, and one could not repeat it twelve times.`,
  );
  await fig(s, A + 'D3_part1_topic3_six.png', 'Six small pictures with coloured blocks, one for each toy robot: every robot has another background, another word and another answer', {
    cap: 'Circle: the block that is meant. The network does not see it.',
  });

  s = D.slide(
    'Text left',
    'Practice with other robots helps the new one',
    [
      `With 50 demonstrations A succeeds in **${toy('A_50')}%** of the trials, B in **${toy('B_50')}%**.`,
      `With 200 demonstrations A reaches ${toy('A_200')}%, B only ${toy('B_200')}%.`,
      'Before it saw the new robot, A was as bad as B: its output for this robot was not trained yet. The common part of the network was the help: it had learned to find the block that a word means.',
      'This is a toy. It shows how the effect works. How large it is with real robots must be measured with real robots.',
    ],
    `THE RESULT (4 min)
Each bar is the average of 12 trainings: each of the six robots is the new one once, with two different sets of demonstrations. Every trained network was tested with 300 new pictures of its robot. So the spread contains three things: other robots, other demonstrations, other random starts.

THE SPREAD at 50 demonstrations: A between ${r0(T.A_50.lo)} and ${r0(T.A_50.hi)}%, B between ${r0(T.B_50.lo)} and ${r0(T.B_50.hi)}%. The two never overlap from 25 demonstrations on. One single training could have shown 42 or 72%: this is why one training is not enough for a claim.

DID B GET TOO LITTLE TIME? A and B made 400 small training steps with the new robot. We trained B with 2,600 steps, the number that A had for its practice. With 50 demonstrations it reached ${toy('Blong_50')}%, with 200 ${toy('Blong_200')}%. More time does not replace the practice.

WHAT DID A BRING ALONG? The common part of the network. The next but one slide shows it: if only the output learns, the new robot reaches ${toy('head_new')}%. Which features this part contains we have not tested. In our toy every colour also has its own shape, so it could use both.

THE NAME: using what was learned with one task for another one is called transfer learning.

WITH REAL ROBOTS the papers report effects in the same direction (Open X-Embodiment, OpenVLA), and smaller ones.`,
  );
  {
    const L = [5, 10, 25, 50, 100, 200];
    bar(
      s,
      L.map(String),
      [
        ['A: practised with five other robots', L.map((n) => toy('A_' + n)), 's'],
        ['B: started from zero', L.map((n) => toy('B_' + n)), 'a'],
      ],
      5.7,
      1.35,
      7.03,
      4.7,
      {
        hi: 108,
        f: '0',
        df: 15,
        cf: 16,
        xt: 'Demonstrations with the new robot',
        title: 'Successful trials with the new robot, in percent',
        alt: `Bar chart: with 50 demonstrations network A reaches ${toy('A_50')} percent and network B ${toy('B_50')} percent, with 200 demonstrations ${toy('A_200')} and ${toy('B_200')} percent`,
      },
    );
  }
  src(s, `Own simulation, average of 12 trainings per bar. Spread at 50: A ${toyR('A_50')}, B ${toyR('B_50')}`, 5.7, 6.3, 7.03);

  // ━━━━━━━━━━ which part learns
  s = D.slide(
    'Text left',
    'Which part of the network should learn?',
    [
      'Which parameters may the fine-tuning change?',
      '**All:** everything can adapt. But it needs much memory, and old abilities can get lost.',
      '**Only the output:** quick, and enough if the network already sees what matters.',
      '**A small correction:** the large table of numbers stays, a small one beside it learns. This is called **LoRA**. In OpenVLA it has 1.4% of the parameters.',
    ],
    `WHICH PART? (4 min)
ALL: the authors of OpenVLA needed several large graphics cards for this.
LoRA (2021) comes from language models. The authors of OpenVLA report about the same success as with the training of all parameters, on one graphics card in 10 to 15 hours.

WHY CAN SO FEW NUMBERS BE ENOUGH? The correction for one new task is usually simple. The knowledge about lemons is already there. D3.G9 shows how the small table is built, and what it saves.

Ask: "Your robot gets a new gripper. Which part?" The output, perhaps. "The camera is now at the ceiling?" Then the way of seeing has to change, too, and the output alone is not enough.

MEMORY: training all parameters of a 7-billion model needs roughly 84 GB with the usual method, running it 14 GB (own calculation, D3.G9).`,
  );
  {
    box(s, 'finished network', 'stays as it is', 5.95, 1.55, 3.0, 2.3, X.G, { fs: 20, fs2: 16 });
    D.txt(s, '+', { x: 9.0, y: 2.3, w: 0.6, h: 0.8, fontSize: 40, bold: true, align: 'center', valign: 'middle' });
    box(s, '', '', 9.75, 1.55, 0.4, 2.3, X.T);
    D.txt(s, '×', { x: 10.17, y: 2.3, w: 0.5, h: 0.8, fontSize: 30, bold: true, align: 'center', valign: 'middle' });
    box(s, '', '', 10.7, 2.5, 1.9, 0.4, X.A);
    D.txt(s, 'only the strips learn', { x: 9.6, y: 3.92, w: 3.1, h: 0.35, fontSize: 15, color: X.G, align: 'center' });
  }
  D.table(
    s,
    [
      ['', 'All', 'Output', 'LoRA'],
      ['**Numbers that learn**', '100%', 'few', '1 to 2%'],
      ['**New camera?**', 'yes', 'hardly', 'partly'],
      ['**Memory**', 'most', 'least', 'little'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [2.7, 1.3, 1.5, 1.53], fs: 16.5, rowH: [0.48, 0.5, 0.5, 0.5] },
  );
  src(s, `${cites('hu2022', 'kim2025openvla')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'D3.G9', 'How LoRA works');

  s = D.slide(
    'Text left',
    'New knowledge can erase the old',
    [
      'Network A learned the new robot from 50 demonstrations, in three ways. Then we tested its **old** robots again.',
      `**All parameters learn:** the old robots fall from ${toy('before_old')}% to ${toy('all_old')}%. The network has overwritten what it knew.`,
      '**Only the output:** each toy robot has its own output, so nothing of the old ones is touched.',
      '**Old examples mixed in:** both are good. RT-2, too, kept web questions in its training.',
    ],
    `FORGETTING (4 min)
Average of 12 trainings per bar ("before": 6 networks), toy network, 50 demonstrations, 600 training steps. On the slide before it were 400 steps, therefore 59 there and 60 here.

- Before: new robot ${toy('before_new')}%, old robots ${toy('before_old')}%
- All parameters: new ${toy('all_new')}%, old ${toy('all_old')}% (from ${toyR('all_old')} of the trials)
- Only the output: new ${toy('head_new')}%, old ${toy('head_old')}%
- All, half of the examples from old robots: new ${toy('mixed_new')}%, old ${toy('mixed_old')}%

"ONLY THE OUTPUT" KEEPS THE OLD ROBOTS BY CONSTRUCTION: every robot has its own output layer in this toy, and the common part is frozen. The interesting number is the ${toy('head_new')}% for the new robot. It is so good because the new robot sees the same kind of blocks. With a very different camera it would be worse.

THE NAME is catastrophic forgetting. It was described in 1989, long before large networks.

DOES IT MATTER? If the robot has only one task, old robots do not matter. But the network also loses things that you do need: strange objects, other words, bad light. One notices it late.

COMPARE WITH PEOPLE: somebody who learns Spanish suddenly uses Spanish words in the Italian class. Practising both helps.`,
  );
  bar(
    s,
    ['Before', 'All parameters', 'Only the output', 'All, old examples mixed in'],
    [
      ['New robot', ['before_new', 'all_new', 'head_new', 'mixed_new'].map(toy), 's'],
      ['Old robots', ['before_old', 'all_old', 'head_old', 'mixed_old'].map(toy), 't'],
    ],
    5.7,
    1.35,
    7.03,
    4.75,
    {
      hi: 114,
      f: '0',
      cf: 14.5,
      df: 17,
      title: 'Successful trials after fine-tuning, in percent',
      alt: `Bar chart: when all parameters learn, the old robots fall to ${toy('all_old')} percent; with the output only or with old examples mixed in they stay near 98 percent`,
    },
  );
  src(s, `Own simulation, 12 trainings per bar (“before”: 6). The effect was described by ${cites('mccloskey1989')}`, 5.7, 6.35, 7.03);
  D.deeper(s, 'D3.G9', 'Remedies compared');

  // ════════════════ D3.4
  D.section('D3.4 Comparing models', 'D3.4');

  //   animation D3_part1_topic4_opener.gif made by D3/D3_part1_figures_2d.py, part "opener4"
  s = opener(
    'D3.4',
    'How do you compare two robot models?',
    ['New models appear every month. Six questions work for all of them, also for those that come next year.'],
    'About 38 minutes',
    `TRANSITION (1 min)
Read the six questions aloud. The next slides take them one after the other. Two slides at the end apply them to the models of December 2026.

WHY NOT START WITH THE NAMES? Because the names get old. Some models that were famous two years ago are hardly used today. The questions stay the same.

HOMEWORK IDEA: each group chooses one model that is newer than this lecture and answers the six questions, with a source for every answer.`,
  );
  await D.fit(s, G + 'D3_part1_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: six questions light up one after the other around the words any model');

  s = D.slide(
    'Text left',
    'First: do you need such a model at all?',
    [
      'A robot puts the same bottle into boxes all year. A program or a small network does this better: cheaper, faster, easier to test.',
      'A VLA is worth its effort when much changes: things, words, tasks.',
      'So first write down **what changes**.',
    ],
    `DO YOU NEED IT? (3 min)
Let the class sort some tasks before you show the table: lay a table for guests; pack one kind of chocolate; empty a dishwasher in many homes; tighten one screw at a car door.

THE SMALL NETWORK: one that learns a single task from about 50 demonstrations, without language (D2.4). ACT has about 80 million parameters and runs on a small computer.

WHAT DOES "EASIER TO TEST" MEAN? A program with ten branches can be tested completely. A network that accepts every sentence cannot.

A MIXTURE is often the best: a normal program for the frame (start, stop, limits, counting), a learned network for the one step that no program can do, for example picking a crumpled cloth.`,
  );
  D.table(
    s,
    [
      ['What changes?', 'Try this first'],
      ['nothing', 'a program with fixed positions'],
      ['the place of the thing', 'a camera and a program (A3, D1)'],
      ['the place and the shape, one task', 'a small network, about 50 demonstrations (D2)'],
      ['the order of known steps', 'skills and a planner (C6)'],
      ['things, words and tasks', 'a VLA'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [3.1, 3.93], fs: 17.5, rowH: [0.55, 0.65, 0.72, 0.85, 0.72, 0.65] },
  );
  keyCard(s, 'The smallest solution is also the easiest one to test.', 5.7, 5.8, 7.03, 0.75, 18);

  s = D.slide(
    'Title only',
    'Six questions for every model',
    null,
    `SIX QUESTIONS (2 min)
This is the slide to photograph. The next slides explain the questions 1 to 6 with examples.

Let small groups guess which question people forget most often. In our experience it is number 4 (permission) at the beginning and number 6 (who helps) at the end.

FOR EVERY ANSWER write down the source and the date. A number without a source is worth nothing after half a year.`,
  );
  rows(
    s,
    [
      ['1  Does it fit?', 'Memory to run it and to train it, on the computer that you have', X.S],
      ['2  Does it know my body?', 'One arm, two arms, humanoid: which robots were in the examples?', X.T],
      ['3  Is it fast enough?', 'Looks per second and movements per second, on my computer', X.A],
      ['4  Am I allowed to?', 'Code, weights and examples can have three different licences', X.P],
      ['5  What was tested?', 'Which tasks, how many trials, who counted, who chose the tasks?', X.OK],
      ['6  Who can help me?', 'Examples, documentation, people who answer questions', X.INK],
    ],
    0.6,
    1.4,
    12.13,
    0.74,
    0.12,
    3.6,
    { f1: 20, f2: 18 },
  );

  // ━━━━━━━━━━ 1 fits
  s = D.slide(
    'Text left',
    'Question 1: does it fit?',
    [
      'The parameters must lie in the memory of the graphics card. Usually each one takes 2 bytes.',
      '3 billion parameters need 6 GB, 7 billion need 14 GB. A laptop with 8 GB can hold only the first.',
      'Pictures and intermediate results need more, and training needs several times as much.',
      'One can round the numbers to half a byte. Then 7 billion need 3.5 GB, and the answers get a little worse (D4).',
    ],
    `MEMORY (3 min)
CALCULATE with the class: "0.45 billion parameters?" 0.9 GB. "55 billion?" 110 GB, more than one ordinary graphics card has.

A REAL EXAMPLE (December 2026): the project openpi gives these needs for its models with about 3.3 billion parameters: more than 8 GB for running, more than 22.5 GB for training with LoRA, more than 70 GB for training all parameters.

"B" in the name of a model means billion: 7B is 7 billion parameters.

IS LARGER BETTER? Often, not always. OpenVLA (7 billion) was better in its authors' tests than RT-2-X (55 billion).

IF IT DOES NOT FIT: rent a computer, run the network on a computer in the next room, or take a smaller model. With a computer elsewhere the connection must be fast, and the robot needs a rule of its own for the moment when no answer comes: finish or stop the present chunk and hold the position.`,
  );
  bar(s, ['0.45 billion', '3 billion', '7 billion', '55 billion'], [['GB', [0.9, 6, 14, 110], 't']], 5.7, 1.35, 7.03, 3.5, {
    dir: 'bar',
    cols: ['5B51B8'],
    hi: 132,
    f: '0.#" GB"',
    cf: 17,
    df: 18,
    gap: 40,
    title: 'Memory for the parameters, 2 bytes each',
    alt: 'Bar chart: 0.9 gigabytes for 0.45 billion parameters, 6 for 3 billion, 14 for 7 billion, 110 for 55 billion',
  });
  formula(s, 'D3_part1_eq_mem', ['3 billion × 2 bytes', '= 6 GB'], 5.7, 5.1, 7.03, 1.15, { fs: 20, split: 4.9, size: 17 });
  src(s, 'Own calculation, parameters only', 5.7, 6.45, 7.03);

  // ━━━━━━━━━━ 2 body
  s = D.slide(
    'Text left',
    'Question 2: does it know a body like mine?',
    [
      'A model has seen certain robots, cameras and rooms. The more yours differ, the more demonstrations you need.',
      'Look into the list of the examples. “For all robots” can mean: most recordings show one arm.',
      'With a very different body, only the seeing part helps you.',
    ],
    `THE BODY (2 min)
Go through the table with one example: a model was trained with one-armed robots and a camera at the side. You have an SO-101 with a camera at the wrist.

- Number of arms: same. Good.
- What the numbers say: hand commands against joint angles. This must be translated, or learned again.
- Camera: other place. This costs many demonstrations.
- Rate: 5 against 30 commands per second. If the numbers are changes, their size changes; if they are targets, the speed of the arm changes.

WHERE TO LOOK: on the page of the model (the "model card") and in the table of the training data. If neither says it, ask the authors, or take another model.

UNEVEN COLLECTIONS are normal: a few robot types give most of the recordings.`,
  );
  D.table(
    s,
    [
      ['Compare', 'Why it matters'],
      ['**Arms and joints**', 'one arm, two arms, legs: the numbers mean other things'],
      ['**Hand or gripper**', 'two fingers cannot copy five'],
      ['**Place of the cameras**', 'the same thing looks different from the wrist'],
      ['**Commands per second**', 'other rate, other size of the changes'],
      ['**Rooms and things**', 'kitchen, laboratory, factory'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.75, 4.28], fs: 17.5, rowH: [0.55, 0.85, 0.65, 0.8, 0.7, 0.65] },
  );
  D.deeper(s, 'D3.G6', 'Mixing unequal bodies');

  // ━━━━━━━━━━ 3 fast
  //   picture D3_part1_topic4_rates.png made by D3/D3_part1_figures_2d.py, part "rates"
  s = D.slide(
    'Text left',
    'Question 3: is it fast enough?',
    [
      'Two numbers are often mixed up: how often the network **looks**, and how many **movements** it gives.',
      'OpenVLA looks about 6 times per second and gives one movement each time.',
      'π0 looks twice per second and gives 50 movements in this second. It moves more smoothly, and it notices a change later.',
      'Ask for both numbers, and ask on which computer they were measured.',
    ],
    `LOOKS AND MOVEMENTS (3 min)
FIRST LINE: OpenVLA, 6 answers with one movement each, on an RTX 4090.
SECOND LINE: π0 in the folding tests: 50 movements per second, 25 of the 50 movements of each answer are used, so a new look every half second.
OLDER MODELS were slower: the authors of RT-2 give 1 to 3 answers per second for 55 billion parameters and about 5 for 5 billion.
THIRD LINE: GR00T N1: the part that reads the pictures runs 10 times per second, the movements come 120 times per second.

Ask: "Which one would you take for a moving belt?" The one that looks often. "For folding cloth?" The one that moves smoothly.

HOW FAST MUST IT BE? Go back to the table "During a chunk the robot does not look": speed of the thing times time without a look. If this distance is larger than the error that your gripper tolerates, the model is too slow for the task.

ON YOUR COMPUTER: a small computer on the robot can be ten times slower than the graphics card of the authors. D4 deals with this.`,
  );
  await fig(s, A + 'D3_part1_topic4_rates.png', 'Three time lines of one second: 6 looks with 6 movements, 2 looks with 50 movements, 10 looks with 120 movements', {
    cap: 'From top to bottom: OpenVLA, π0 and GR00T N1, as given by their authors.',
    src: cites('kim2025openvla', 'black2025', 'nvidia2025gr00t'),
  });

  // ━━━━━━━━━━ 4 open
  s = D.slide(
    'Title only',
    'Question 4: what am I allowed to do?',
    null,
    `OPEN IS NOT ONE THING (4 min)
CODE is the program. WEIGHTS are the trained parameters, a large file. EXAMPLES are the recordings. All three have their own licence. A company can publish the code and keep the weights, or publish the weights and be silent about the examples.

THE LANGUAGE MODEL INSIDE brings its own rules. OpenVLA contains Llama 2, and its authors write that their weights are subject to the Llama licence, too. π0 contains Gemma, and the Gemma terms of Google hold for the weights.

APACHE 2.0 and MIT allow nearly everything, also in a product. MIT asks you to keep the licence text and the names. Apache 2.0 also wants you to mark changed files and to pass on a NOTICE file if there is one. CC BY asks for the names, a link to the licence and a remark on changes. "Non-commercial" (NC) looks at the use, not at the user: a university can break it, too.

THREE CASES FOR THE CLASS
1. A thesis at the university. Often possible, but read the four lines all the same.
2. A robot that you sell. Read all four lines.
3. A robot that films homes. A licence does not solve this: privacy law comes on top (E3).

This slide is no legal advice. In a company ask somebody who knows the law.`,
  );
  D.table(
    s,
    [
      ['Look at', 'What it is', 'Ask', 'Example'],
      ['**Code**', 'the program', 'may I change and sell it?', 'MIT, Apache 2.0: yes, under a few conditions'],
      ['**Weights**', 'the trained parameters', 'may I sell a product with them?', 'some licences allow research only'],
      ['**Examples**', 'the recordings for the training', 'can I see them at all?', 'often unpublished'],
      ['**The model inside**', 'the language model in it', 'does its licence hold, too?', 'π0 contains Gemma, OpenVLA Llama 2'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 3.35, 3.1, 3.48], fs: 17, rowH: [0.52, 0.82, 0.82, 0.82, 0.82] },
  );
  keyCard(s, '**“Open” is not one thing.** Write down four answers.', 0.6, 5.5, 12.13, 0.8, 20);
  src(s, `Llama inside: ${cites('openvla_code')}. Gemma inside: ${cites('openpi', 'gemma_terms')}`);
  D.deeper(s, 'D3.G10', 'Licences along the chain');

  // ━━━━━━━━━━ 5 tested
  s = D.slide(
    'Text left',
    'Question 5: what was counted?',
    [
      'NVIDIA writes about its model GR00T 2 (November 2026): it solves **40 of 50** tasks that are new for this robot at least once, without a demonstration.',
      'The same page says: on average **40 of 100 trials** succeed.',
      'Both can be true. “At least once” counts a task as solved if one of several attempts works.',
      'Would you let a robot carry your glasses if it succeeds in 40 of 100 trials?',
    ],
    `WHAT WAS COUNTED? (4 min)
THE NUMBERS are claims of the company. 40 of 50 is 80%. 40% is the average of all trials without a demonstration. With one demonstration per task the company gives 71%, with five 95%.

A SMALL CALCULATION: a task that succeeds in 40% of the trials is solved "at least once" in five attempts with a probability of 1 - 0.6^5 = 92%. The more attempts, the better the first number looks. The second one does not change.

THIS NEEDS TWO ASSUMPTIONS: the attempts do not influence each other, and every task is equally hard. The opposite case: 40% of the tasks always work, the others never. Then five attempts solve 40% of the tasks and not 92%. So ask for the success of every single task, for the number of attempts, and for the uncertainty (D3.9).

"NEW" means here: not trained with this robot. Films of people doing such tasks can have been in the training.

ASK ABOUT EVERY SUCCESS RATE
- How many trials, how many tasks?
- Who chose the tasks: the makers or somebody else?
- Were the things, the room and the light in the training?
- Did a person help or reset the scene?
- What counts as a success?

Part 2 (D3.9) shows how to plan a fair test and how sure one can be after 10, 20 or 100 trials.`,
  );
  bar(s, ['Tasks solved at least once', 'Trials that succeed'], [['Percent', [80, 40], 'a']], 5.7, 1.35, 7.03, 3.3, {
    dir: 'bar',
    hi: 100,
    f: '0"%"',
    cf: 17,
    df: 22,
    gap: 45,
    title: 'The same model, the same tests',
    alt: 'Bar chart: 80 percent of the tasks were solved at least once, 40 percent of the trials succeeded',
  });
  keyCard(s, 'If every attempt works with a chance of 40%, independently of the others, one of five works with a chance of **92%**.', 5.7, 4.95, 7.03, 1.0, 18);
  src(s, `Claims of the company: ${cites('nvidia2026gr00t2')}`, 5.7, 6.25, 7.03);
  D.deeper(s, 'D3.G10', 'Read a claim word by word');

  s = D.slide(
    'Text left',
    'A film of a company is advertising',
    [
      'A robot folds a shirt, and the film has a million views. The film shows that it worked **once**.',
      'It does not show the attempts before, and often it does not say who chose the shirt.',
      'So write “the company shows”, and not “the robot can”.',
      'A film becomes useful when a text beside it answers the questions on the right.',
    ],
    `FILMS (2 min)
Advertising is allowed, and many films are made carefully. The point is what one can conclude from them.

EXERCISE FOR THE CLASS (5 more minutes, if you have them): open a new film of any robot company. Every group takes one of the questions and looks for the answer in the film and in the text below it. Usually two or three stay open.

SPEED: look for a small sign like "4x" in a corner. Watch a falling thing or a person in the background: do they move at a normal speed?

STEERED BY A PERSON: words like "autonomous" and "teleoperated" are a hint. If nothing is said, ask.

GOOD EXAMPLES exist: some companies show long films without a cut, with mistakes in them, and publish the number of trials.`,
  );
  rows(
    s,
    [
      ['How often?', 'one success, or 9 of 10?', X.OK],
      ['How fast?', 'real time, or made faster?', X.A],
      ['Who steers?', 'the network, or a person nearby?', X.T],
      ['Where?', 'the room and things of the training, or new ones?', X.S],
      ['Any cuts?', 'one take, or the best parts?', X.INK],
    ],
    5.7,
    1.45,
    7.03,
    0.82,
    0.14,
    1.9,
    { f1: 18, f2: 17 },
  );

  // ━━━━━━━━━━ 6 help
  s = D.slide(
    'Text left',
    'Question 6: who can help you?',
    [
      'A beginner loses most time with small things: a cable, a wrong unit. A good manual and people who answer are worth a lot.',
      '**Example:** you have a small arm SO-101 and a laptop with 8 GB of graphics memory. Which model do you try first?',
      'Answer the six questions, then look at the right side.',
    ],
    `WHO HELPS, AND A WORKED EXAMPLE (4 min)
LOOK FOR: a manual that works from the first line to the last, answered questions in the forum, somebody who used the same arm, a date of the last change that is not years ago.

THE EXAMPLE on the right is one possible way of thinking in December 2026. SmolVLA was made for small computers, was trained with recordings of the SO-100 (the older brother of the SO-101), and belongs to the library LeRobot, which has a manual for exactly this arm.

SHOW THE OTHER SIDE, TOO: it is a small model. For a task that is new to it, its makers recommend about 50 demonstrations.

ANOTHER ANSWER can be right as well. Important is that the six questions were asked, and that the answers have a source.

BEFORE A LEARNED MODEL MOVES A REAL ARM for the first time: limits for speed, force and space in the robot software, nobody within reach, one person who knows the robot at the emergency stop. None of these alone is enough (E3.1). Also a small arm can hit an eye or trap a finger.

Topic D3.6 in part 2 shows the whole way from the recording to the test.`,
  );
  D.table(
    s,
    [
      ['Question', 'SmolVLA on this arm'],
      ['1  Fits?', '0.45 billion, 0.9 GB: yes'],
      ['2  My body?', 'trained with the SO-100, nearly the same arm'],
      ['3  Fast enough?', '50 movements per answer; time it on the laptop'],
      ['4  Allowed?', 'code and weights Apache 2.0'],
      ['5  Tested?', 'by its makers, 50 demonstrations per real task'],
      ['6  Help?', 'manual and forum of LeRobot'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.1, 4.93], fs: 17, rowH: [0.5, 0.62, 0.62, 0.72, 0.62, 0.72, 0.62] },
  );
  src(s, `State: December 2026. ${cites('shukor2025', 'lerobot_smolvla')}`, 5.7, 6.4, 7.03);

  // ━━━━━━━━━━ ideas
  s = D.slide(
    'Title only',
    'Five ideas in four years',
    null,
    `FIVE IDEAS (3 min)
Names of models get old, ideas stay. Tell it as a story.

1. 2023, KNOWLEDGE FROM THE WEB (RT-2): do not start from zero, start with a finished vision-language model.
2. 2023 and 2024, SHARED DATA AND OPEN MODELS (Open X-Embodiment, Octo, OpenVLA): now small groups can join.
3. 2024, FLOW AND CHUNKS (π0): smooth, fast movements for two arms. Chunks were known since ACT (2023), flow came from picture generators.
4. 2025, TWO SPEEDS (GR00T N1, Helix): a slow part looks and reads, a fast part moves. Topic D3.7.
5. 2026, FILMS OF PEOPLE, AND IMAGINING THE NEXT PICTURE (GR00T N1.7, GR00T 2, π1): topics D3.5 and D3.8.

A survey of November 2026 counts 89 works between December 2022 and October 2026. Many good ones are not mentioned here.

Ask: "Which idea was not new, but came from another field?" All of them, more or less: language models, picture generators, the two systems from psychology.`,
  );
  {
    const I = [
      ['2023', 'Use the web', 'start with a finished vision-language model', X.T],
      ['2023–24', 'Share', 'recordings of many robots, open models', X.S],
      ['2024', 'Flow, chunks', 'smooth movements, fast answers', X.A],
      ['2025', 'Two speeds', 'one part reads slowly, one moves fast', X.INK],
      ['2026', 'Films, futures', 'learn from hands, imagine the next picture', X.OK],
    ];
    D.line(s, 0.9, 2.25, 12.5, 2.25, { w: 4, color: X.DK });
    I.forEach((r, i) => {
      const x = 0.6 + i * 2.46,
        w = 2.29;
      D.dot(s, x + w / 2 - 0.11, 2.14, 0.22, r[3]);
      D.txt(s, '**' + r[0] + '**', { x, y: 1.55, w, h: 0.45, fontSize: 21, align: 'center', color: r[3] });
      box(s, r[1], '', x, 2.75, w, 0.7, r[3], { fs: 18 });
      D.card(s, x, 3.55, w, 1.55);
      D.txt(s, r[2], { x: x + 0.12, y: 3.55, w: w - 0.24, h: 1.55, fontSize: 17, align: 'center', valign: 'middle' });
    });
  }
  keyCard(s, 'All five ideas are explained in D3. The names of the models that use them change much faster.', 0.6, 5.5, 12.13, 0.75, 18);
  src(s, cites('zitkovich2023', 'openx2024', 'black2025', 'nvidia2025gr00t', 'nvidia2026gr00t2', 'kadam2026'));

  // ━━━━━━━━━━ December 2026
  s = D.slide(
    'Title only',
    'December 2026: models that you can download',
    null,
    `STATE OF 26 DECEMBER 2026 (4 min)
This slide gets old. If you teach the lecture later, let the students update it: same columns, new rows.

LICENCES AS WE FOUND THEM ON THE PAGES OF THE PROJECTS
- OpenVLA: code MIT; the page of the project says that the weights are derived from Llama 2 and are subject to the Llama licence; the demonstrations are a mixture from the open collection Open X-Embodiment. RT-2-like, with bins.
- Octo: code and weights MIT, trained with 800,000 recordings of the same collection.
- π0, π0-FAST, π0.5: code Apache 2.0; for the weights the Gemma terms hold, too; most recordings of the company are not published.
- SmolVLA: code and weights Apache 2.0; a part of the 481 data sets is published as a collection (128 sets, Apache 2.0).
- GR00T N1.7: code Apache 2.0, weights under the NVIDIA Open Model License, which allows commercial use; the page names the kinds of examples (13 data sets of people, robots and simulation) without a list.

"HOW IT WRITES" is the subject of D3.2.

SIZES: OpenVLA 7 billion, Octo 27 and 93 million, π0 3.3 billion, SmolVLA 0.45 billion, GR00T N1.7 3 billion.`,
  );
  D.table(
    s,
    [
      ['Model, first version', 'Size, how it writes', 'Code and weights', 'Examples'],
      ['**OpenVLA**, 2024', '7 billion, bins', 'code MIT; Llama 2 licence', 'open collection'],
      ['**Octo**, 2024', '0.09 billion, diffusion', 'both MIT', 'open collection'],
      ['**π0**, 2024; **π0.5**, 2025', '3.3 billion (π0), flow', 'Apache 2.0; Gemma inside', 'mostly unpublished'],
      ['**SmolVLA**, 2025', '0.45 billion, flow', 'both Apache 2.0', 'a part is published'],
      ['**GR00T N1.7**, 2026', '3 billion, flow', 'Apache 2.0; NVIDIA licence', 'kinds named, no list'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 3.1, 3.4, 2.63], fs: 17, rowH: [0.52, 0.74, 0.74, 0.74, 0.74, 0.74] },
  );
  keyCard(s, 'Read on 26 December 2026 on the pages of the projects. **Check again before you use a model.**', 0.6, 5.85, 12.13, 0.65, 18);
  src(s, cites('openvla_code', 'octo2024', 'openpi', 'shukor2025', 'smolvla_data', 'groot_code'));

  s = D.slide(
    'Title only',
    'December 2026: models that you can only read about',
    null,
    `STATE OF 26 DECEMBER 2026 (3 min)
"Only read about" means: no weights can be downloaded. All abilities of these models are claims of their makers until somebody else has tested them.

GEMINI ROBOTICS 2.5 (Google DeepMind, 10 November 2026) followed version 2 of July 2026. Size not stated; access for selected partners in robotics.

GR00T 2 (NVIDIA, 9 November 2026): it predicts the next pictures together with the movement. The company published 100,000 hours of films of people (CC BY 4.0) and announced the code for December. On 26 December we did not find it.

π0.7 (Physical Intelligence, April 2026): a paper, about 5 billion parameters, no weights.

π1 (Physical Intelligence, 16 December 2026): access through an application. The company compares models by the length of a task at which the robot reaches half of the progress; a news page quotes 6 minutes 53 seconds from the technical report, against 39 seconds for π0.7. D3.G10 reads this claim word by word.

RT-2 (2023) was never published, although every later work compares itself with it.

Ask: "Why does a company publish, and why not?" NVIDIA sells the computers on which the models run. Others sell the model or the robot.`,
  );
  D.table(
    s,
    [
      ['Model', 'Who, when', 'What is published'],
      ['**Gemini Robotics 2.5**', 'Google DeepMind, November 2026', 'a report; access for partners'],
      ['**GR00T 2**', 'NVIDIA, November 2026', '100,000 hours of films; code announced'],
      ['**π1**', 'Physical Intelligence, December 2026', 'a report; access on application'],
      ['**π0.7**', 'Physical Intelligence, April 2026', 'a paper, about 5 billion parameters'],
      ['**RT-2**', 'Google DeepMind, July 2023', 'a paper, 5 to 55 billion parameters'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 4.4, 4.53], fs: 18, rowH: [0.52, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  keyCard(s, 'What these models can do is known mainly from their own makers. Tests by others are the subject of D3.9.', 0.6, 5.75, 12.13, 0.75, 18);
  src(s, cites('deepmind2026b', 'nvidia2026gr00t2', 'uniteai2026', 'pi2026pi07', 'zitkovich2023'));

  // ════════════════ exercise and closing
  D.section('Exercise and summary', '');

  //   picture D3_part1_end_cake.jpg made by D3/D3_part1_webots_picture.py
  s = D.slide(
    'Text left',
    'This week in simulation: the birthday cake',
    [
      'A small arm carries a flame and lights twelve candles. The guests wait for 60 seconds.',
      'Its “network” is a program that knows the right movement for a cake that stands still. But it may write it down only with the numbers that **you** allow.',
      'Its camera has an error of about 0.4 mm. All other mistakes come from the way of writing, from waiting, and from moving without a look.',
      'You need Webots, no graphics card and no internet. Nothing is collected, nothing is graded.',
    ],
    `THE EXERCISE (2 min)
Files: D3_1_birthday_cake.zip, world worlds/birthday_cake.wbt, program controllers/candles/candles.py. The settings stand at the top of the program, and the control panel in the browser has the same ones. A seventh, SEED, chooses other random errors of the camera.

WHAT EACH SETTING DOES
- BINS: into how many bins one movement of up to 6 mm in each direction is cut.
- CHUNK: how many movements one answer contains. One movement lasts 20 milliseconds.
- LARGEST: the range of the bins.
- OUTPUT: bins, compressed (waves), or flow.
- SECONDS_PER_TOKEN: how long the network writes. 0.02 is close to OpenVLA. With "flow" and any value above 0 one answer needs the time of π0, 0.073 s. The simulation runs in steps of 20 ms, so the arm waits 0.08 s.
- CAKE_SPEED: the cake turns.

WHEN DOES A CANDLE BURN? The program checks the flame every 0.02 s. The next candle in the row burns when the flame is less than 4 mm beside its wick and less than 3 mm above it at six checks in a row. Checks while the arm waits count, too.

WHAT THE "NETWORK" DOES NOT KNOW: that the cake turns. It plans as if the candles stood still. In experiment 6 a candle moves 9 mm in one second, more than the 4 mm that are allowed, even if every number is written perfectly.

WHAT THE PROGRAM MOVES: only the simulated arm. On a real robot these commands would be positions of the hand, 50 per second.

WHAT IS IMITATED: no network runs in this exercise. "flow" adds a tiny random error to the right movements and waits. "compressed" calculates the waves, rounds their sizes and writes one token for each wave that is not zero: a pair of "how many waves to skip" and "size", and one token "end" for each axis. With the number of movements the arm can calculate its movements back from these tokens. The real method FAST joins groups that often appear together to one token.

WHY NO REAL NETWORK? A real one makes mistakes for many reasons at once. Here one can change one reason at a time.

SAFETY REMARK for the class: nobody repeats this with a real flame, not even with a small arm. A program of our own protects nobody (E3).`,
  );
  await D.fit(s, A + 'D3_part1_end_cake.jpg', 5.7, 1.35, 7.03, 3.05, 'Picture from the simulation: an arm with a small flame above a cake with twelve candles');
  D.code(
    s,
    `BINS = 16                # bins for each number\nCHUNK = 50               # movements per answer\nLARGEST = 6.0            # mm, range of the bins\nOUTPUT = "bins"          # "compressed", "flow"\nSECONDS_PER_TOKEN = 0.0  # 0.02: a large model\nCAKE_SPEED = 0           # degrees per second`,
    5.7,
    4.55,
    7.03,
    2.1,
    14,
  );

  // FIGURE D3_part1_exercise_panel_first.png | D3/D3_shared_panel_pictures.py D3_1
  s = D.slide(
    'Text left',
    'The control panel: guess first, then press Run',
    [
      '**1. Guess first,** because the first run starts by itself. 16 bins, and 50 movements for one look: how many of the twelve candles will burn?',
      '**2.** Open **worlds/birthday_cake.wbt** in Webots. The control panel opens in your browser.',
      '**3.** Open an experiment, choose what you expect, and press **Run**.',
      '**4.** Every run becomes a line of a table. You can lay the curves of old runs behind the new one.',
      'The sliders have the same names as the settings in **candles.py**.',
    ],
    `THE CONTROL PANEL (1 min)
ASK FOR THE GUESS BEFORE THE WORLD IS OPEN: as soon as Webots opens it, the first run begins with the settings as delivered, and its result is the answer to the first question. Everybody writes a number between 0 and 12 on paper.

Then show the panel once live: open experiment 1, choose an answer, press Run.

IF THE PANEL DOES NOT OPEN, copy the address behind "Control panel:" from the Webots console into the browser.

THE MAP shows the cake from above. A small circle around each wick has a radius of 4 mm: the flame has to stay inside, and less than 3 mm above the wick. In experiment 6 the map turns with the cake.

FAST, at the top of the panel, runs the simulation as quickly as the computer can. A run of 60 seconds is then over in a few seconds.

WITHOUT THE PANEL: change the values at the top of candles.py, save the file, reload the world.`,
  );
  await D.fit(s, A + 'D3_part1_exercise_panel_first.png', 5.7, 1.3, 7.03, 5.35, 'Control panel in the browser: experiment 1 asks whether 16 bins can fail, offers three answers and has five Run buttons');

  s = D.slide(
    'Title only',
    'Six experiments: predict first, then run',
    null,
    `PREDICT (3 min)
Let the students write a number for each line before anything runs: how many of the twelve candles burn, and after how many seconds. Collect some guesses for experiment 1 on the board.

DO NOT SHOW THE NEXT SLIDES before the exercise is done. They contain the results.

THE COMPLETE SETTINGS OF EXPERIMENT 6: BINS = 16 (not used), OUTPUT = "flow", SECONDS_PER_TOKEN = 0.02, CAKE_SPEED = 6, and CHUNK as in the table. With SECONDS_PER_TOKEN = 0 the arm never waits, and the answer changes: then a look after every movement is best (6.7 s).

A HINT, if somebody asks why 16 bins should be a problem: one bin is 12 mm / 16 = 0.75 mm wide, and the flame may be 4 mm beside the wick. It looks harmless.

ORDER: 1, 2 and 3 are about fineness, 4 and 5 about time, 6 about both. If there is little time: 1, 2 and 6.

THE NUMBERS are the same in the panel. Number 7 in the panel changes one line of the program: ask for 50 movements, use only the first 10. In candles.py party.execute(chunk, tokens) becomes party.execute(chunk[:10], tokens). Afterwards change the line back.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings', 'Think first'],
      ['**1** Finer bins', 'BINS = 16, then 24, 32, 256, 15', 'One bin is less than 1 mm wide. Can 16 fail?'],
      ['**2** Look more often', 'BINS = 4, CHUNK = 10, then 1', 'Can four bins be enough?'],
      ['**3** A strange example', 'BINS = 256, LARGEST = 60, then 120', 'What if the range is 20 times wider?'],
      ['**4** Slow writing', 'BINS = 256, SECONDS_PER_TOKEN = 0.02, CHUNK = 50, 10, 1', 'How long does the arm stand still?'],
      ['**5** Other ways', 'as 4 with CHUNK = 50, OUTPUT = "compressed", then "flow"', 'Which one is faster, and why?'],
      ['**6** The cake turns', 'as 5 with "flow", CAKE_SPEED = 6, CHUNK = 1, 5, 10, 25, 50', 'Look often, or look rarely?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.5, 5.9, 3.73], fs: 16.5, rowH: [0.48, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  keyCard(s, 'Every line starts from the settings as delivered. First guess: how many candles, how many seconds?', 0.6, 6.15, 12.13, 0.6, 18);

  // ━━━━━━━━━━ results
  //   animation D3_part1_slide40_simulation_cake.gif made by D3/D3_part1_webots_recording_to_gif.py
  s = D.slide(
    'Text left',
    'Sixteen bins against thirty-two',
    [
      'Two recordings of experiment 1. Both arms know the right movement. Both get 50 movements per answer.',
      '**16 bins:** the flame tries the first candle again and again and misses. After 60 seconds no candle burns.',
      '**32 bins:** all twelve burn after 6.9 seconds.',
      'One bin is 0.75 mm wide on the left and 0.375 mm on the right.',
    ],
    `FIRST RESULT (1 min)
Show this and the next slides only after the exercise.

Let the recording run twice. Ask: "Where does the left flame go wrong?" It never stands still above a wick. The reason follows on the slide after the next one.

The time in the corner is the time in the simulation. The recording shows the first 6.7 seconds; the left arm goes on like this until second 60.`,
  );
  await fig(s, G + 'D3_part1_slide40_simulation_cake.gif', 'Two recordings from the simulation: with 16 bins no candle burns, with 32 bins all twelve', {
    src: 'The first 6.7 seconds, recorded in Webots R2027a with the exercise as unpacked',
  });
  keyCard(s, 'The same arm, the same “knowledge”, another way of writing.', 5.7, 4.5, 7.03, 0.85);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
The table: measured in December 2026 in Webots R2027a with the exercise as it is unpacked (SEED = 3). The camera of the arm has a small random error. So we ran the same program 1,000 times with other random errors. "Mostly" means the middle 90% of these runs:

1. 16 bins: all twelve candles in 7% of the runs, not a single one in 53%. 24 bins: all twelve in 99%, mostly after 11 to 36 s. 32 bins: always, 6.9 to 9.2 s. 256 bins: always, 6.5 to 7.6 s.
2. 4 bins with 10 movements per answer: never a candle. With 1 movement: always all twelve, after 7.2 to 7.4 s.
3. LARGEST 60: always, 8 to 13 s. 120: all twelve in 1%, no candle in 70%.
4. 256 bins, 0.02 s per token, 50 movements: 27.6 s, of this 21 s writing. With 1 movement 23 s, with 10 between 26 and 29 s. Every movement costs three tokens, but the arm does not need the same number of movements each time: 868 tokens with 1 movement per answer, 1,110 with 10, 1,050 with 50.
5. Compressed: 18 to 28 s, about 80 tokens for a second of movement instead of 150. Flow, imitated with the time of π0: 7.1 to 8.9 s.
6. See the slide after the next one.

A GOOD QUESTION for the class: "Why did we repeat the runs?" One run is one sample. Part 2 has a whole topic about this.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Setting', 'Candles', 'Time'],
      ['**1** Finer bins', '16 bins → 24 → 32 → 256 → 15', '**0**, then always 12', '60 → 20.9 → 6.9 → 6.6 → 24.0 s'],
      ['**2** Look more often', '4 bins: 10 movements → 1', '0 → **12**', '60 → 7.2 s'],
      ['**3** A strange example', '256 bins, range 60 → 120 mm', '12 → **0**', '10.3 → 60 s'],
      ['**4** Slow writing', '256 bins, 0.02 s per token', '12', '27.6 s, of this 21.0 s writing'],
      ['**5** Other ways', 'compressed → flow, 0.02 s per token', '12 → 12', '22.3 → **7.2 s**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 3.9, 2.4, 3.08], fs: 17, rowH: [0.5, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );
  keyCard(s, 'The arm and the “knowledge” were the same in all runs. The way of writing and the number of looks decided between twelve candles and none.', 0.6, 5.7, 12.13, 0.85, 18);
  src(s, 'Measured in Webots R2027a with the exercise as unpacked. Other random errors of the camera give other times');

  //   picture D3_part1_end_zero.png made by D3/D3_part1_figures_2d.py, part "zero"
  s = D.slide(
    'Text left',
    'Why do 16 bins fail, and 15 do not?',
    [
      'We repeated the run 1,000 times. With 16 bins all twelve candles burned in only 7% of the runs. With 15 bins, which are **coarser**, they burned every time.',
      'The middle of an even number of bins is a border. No bin says “zero”, so the arm can never stand still.',
      'On each axis “zero” becomes 0.375 mm. In one second without a look that can be 19 mm. The flame may be 4 mm beside the wick.',
      '**A robot must be able to say: do nothing.** Our seven numbers kept 128 for it.',
    ],
    `THE MISSING ZERO (3 min)
MEASURED with the program of the exercise, 1,000 runs for each number of bins, each run with other random errors of the camera. 15 bins: all twelve candles in every run, mostly after 9 to 20 s. 16 bins: all twelve in 7%, not a single one in 53%. 17 bins: all twelve in every run, mostly after 7 to 12 s. The students see one run each: with SEED = 2 their 16 bins light all twelve.

CALCULATION: the range is 12 mm, 16 bins, so 0.75 mm per bin. The two bins at zero have their middle at -0.375 and +0.375. 50 movements per second x 0.375 mm = 19 mm per second, along one axis and if all 50 go to the same side.

WHY DO 24 BINS WORK? They have no zero, either. But the smallest step is 0.25 mm: 12.5 mm per second, a smaller error, and now and then the flame stays long enough. With 32 bins it is 9 mm per second.

REAL MODELS: the program of OpenVLA draws 256 lines, so there are 255 bins between them, and the middle one is exactly 0. But this is the zero of the normalised numbers. On the robot it means the middle between the two percentiles, and that is not always "do nothing". A test: send zero movement through the writing and the reading, and look at the result in millimetres.

THE SAME MISTAKE exists with cheap motor drivers and joysticks: a value that should be zero is a little bit beside it, and the robot drifts.`,
  );
  await fig(s, A + 'D3_part1_end_zero.png', 'With 15 bins the middle bin says 0. With 16 bins the values next to zero are minus 0.375 and plus 0.375 mm', {
    cap: 'Bins from −6 to +6 mm. Only the ones near zero are drawn.',
    src: 'Measured with the program of the exercise, 1,000 runs for each number of bins',
  });

  s = D.slide(
    'Text left',
    'Look often enough, but not all the time',
    [
      'Experiment 6: the cake turns, and every answer of the network takes 0.08 s.',
      '**Short answers:** the arm looks after each movement, but stands still most of the time. Only one candle burned.',
      '**Long answers:** the arm moves nearly all the time, but blindly. In one second the candle moves 9 mm further.',
      'The best length lies between. It depends on **how fast the world moves**.',
    ],
    `THE CHART TO REMEMBER (3 min)
Measured with OUTPUT = "flow" and CAKE_SPEED = 6. With 1 movement per answer the twelve candles never all burned within the 60 s; the bar shows the 60 s. In 1,000 runs with other random errors, the middle 90%: 5 movements 12.3 to 12.8 s, 10 movements 9.8 to 11.0 s, 25 movements 10 to 15 s, 50 movements 17 to 60 s, and in 7% of these runs not all candles burned.

CALCULATION: 6 degrees per second at 85 mm from the centre are 8.9 mm per second. The flame may be 4 mm beside the wick. In one second (50 movements) the candle moves 9 mm, in 0.2 s (10 movements) 1.8 mm.
With one movement per answer the arm moves for 20 ms and waits for 80 ms: the 73 ms of π0, rounded up to the steps of the simulation. It uses only 20% of the time. So the flame stays about 3 mm behind its candle, and it goes down only when it is closer than that.

THE SPEED DECIDES: of our five lengths 25 movements were fastest at 3 degrees per second (8 s). At 9 degrees per second 5 and 10 movements both took about 15 s, but 10 had more failed tries (7 instead of 1).

Ask: "Can one have both?" Yes: ask for 50 movements, use only the first 10, look again. This is number 7 in the control panel. In this simulation it gives the same as asking for 10, because an answer takes the same time for every length. Real networks are trained for one fixed length, so real robots do this, and they think while they move (D3.5).`,
  );
  bar(s, ['1', '5', '10', '25', '50'], [['Seconds', ['turn6_chunk1', 'turn6_chunk5', 'turn6_chunk10', 'turn6_chunk25', 'turn6_chunk50'].map((k) => ex(k)[1]), 'a']], 5.7, 1.35, 7.03, 4.3, {
    hi: 70,
    f: '0.0',
    cf: 17,
    df: 18,
    xt: 'Movements per answer',
    title: 'Seconds until all candles burn (limit 60)',
    alt: `Bar chart: ${['1', '5', '10', '25', '50'].map((k) => `${ex('turn6_chunk' + k)[1].toFixed(1)} seconds with ${k}`).join(', ')} movements per answer`,
  });
  keyCard(s, 'The bar of 60 means: not finished. Eleven candles were still dark.', 5.7, 5.8, 7.03, 0.7, 17);

  // ━━━━━━━━━━ take home
  s = D.slide(
    'Title only',
    'Four sentences to take home',
    null,
    `SUMMARY (2 min)
Hide the text and show only the numbers of the topics. Four students complete the sentences.

NEXT, part 2 (D3.5 to D3.9): what these models cannot do yet, how to fine-tune one with your own robot, fast and slow parts, models that imagine the next picture, and how to test a robot fairly.`,
  );
  takeaway(
    s,
    [
      ['D3.1', 'A model of language and pictures can be trained further to give movements: as tokens, or through a second network. Names come from the web, force does not.', X.T],
      ['D3.2', 'Ask of every way of writing: how fine, how fast, can it say “left or right”? Long answers hide a slow network and make the robot blind.', X.A],
      ['D3.3', 'Practise with many robots first, then with yours. Mix in old examples, or the network forgets them.', X.S],
      ['D3.4', 'Names change every month, six questions stay: does it fit, my body, fast enough, allowed, tested how, who helps?', X.INK],
    ],
    1.12,
    1.25,
  );

  // ━━━━━━━━━━ quiz
  H.quiz(
    [
      {
        name: 'tokens and movements',
        ask: [
          'A picture has 336 × 336 pixels, the squares have 14 × 14. How many tokens do two cameras give?',
          'A number covers −10 to +10 mm with 256 bins. How wide is one bin, and how large is the largest error?',
          'A small arm has 6 numbers per movement and 30 movements per second. One token takes 0.02 s. How long does one second of movement take to write?',
          'Half of the teachers pass a vase on the left, half on the right. What does a network answer that gives the average? Name a way that avoids this.',
        ],
        notes: `CHECK YOURSELF (3 min)
Two minutes alone with pencil and paper, then compare with your neighbour. The answers are two slides later.`,
      },
      {
        name: 'training and choosing',
        ask: [
          'A robot carries out half a second of movement without looking. Somebody pulls the cup away at 15 cm/s. How far is it at the end?',
          'After fine-tuning the robot moves in the right direction, but ten times too far. What do you check first?',
          'A model has 3 billion parameters. Does it fit into a graphics card with 8 GB?',
          'After fine-tuning with a new robot a model fails with its old ones. Why? What helps?',
        ],
        notes: `CHECK YOURSELF (3 min)
Question 6 has more than one good answer. Question 7: calculate the memory for the parameters, then ask what else needs memory.`,
      },
    ],
    [
      '336 / 14 = 24, and 24 × 24 = 576 tokens per picture. Two cameras: 1,152.',
      '20 mm / 256 = 0.078 mm wide. The largest error is half of it, 0.039 mm.',
      '6 × 30 = 180 tokens, 180 × 0.02 s = 3.6 s. Too slow without another way of writing.',
      'It drives into the vase. Bins or flow can keep both ways.',
      '15 cm/s × 0.5 s = 7.5 cm.',
      'Stop the arm and look at the numbers. Was the range of the new data used? Then the units (degrees or radians, m or mm).',
      'The parameters need 6 GB. Running it may just work. Training all parameters will not.',
      'The training has overwritten parameters that the old tasks need. Mix in old examples, or train only a small part.',
    ],
    `ANSWERS (2 min)
1 The largest part of what the network reads is picture.
3 The exercise shows the same: writing takes most of the time.
4 Plain numbers work well if all teachers do the same.
6 First of all the arm is stopped, and the search goes on without the real arm: in the numbers, then in a simulation. A common cause: the statistics of the wrong data set are used on the robot.
7 openpi asks for more than 8 GB for running π0 (3.3 billion parameters), and for more than 70 GB for training all of them.
8 In the toy the old robots fell from ${toy('before_old')}% to ${toy('all_old')}%. With old examples in the mixture they stayed at ${toy('mixed_old')}%.`,
  );

  D.terms(
    [
      ['Token', 'A piece of text with a number: a word or a part of a word. Pieces of pictures and movements can be tokens, too.', 'D3.1'],
      ['Language model', 'A network that gives, for a text, how likely each token is to come next.', 'D3.1'],
      ['Parameters', 'The adjustable numbers of a network. Training changes them.', 'D3.1'],
      ['Image encoder', 'The network that turns the squares of a picture into lists of numbers.', 'D3.1'],
      ['Attention', 'Every token compares itself with the others and takes information mostly from those that fit.', 'D3.1'],
      ['Transformer', 'A network that is built mainly from attention.', 'D3.1'],
      ['VLM', 'Vision-language model. It reads pictures and text, and answers with text.', 'D3.1'],
      ['VLA', 'Vision-language-action model. It reads pictures and an instruction, and gives movements.', 'D3.1'],
      ['Action expert', 'A second, smaller network that makes the movements from the inner numbers of the large one.', 'D3.1'],
      ['Action', 'One movement command. What its numbers mean, with units and limits, is called the **action space**.', 'D3.2'],
      ['Bin', 'One of the equal pieces into which a range is cut. Its number can be written as a token.', 'D3.2'],
      ['Percentile', 'The 1st percentile: 1% of the values are smaller. Used to leave out extreme values.', 'D3.2'],
      ['FAST', 'A method that writes movements as waves, rounds them, and needs fewer tokens.', 'D3.2'],
      ['Flow matching', 'A way to make a movement from random noise. A network gives the direction for each small step.', 'D3.2'],
      ['Chunk', 'Several movements in one answer, often 50. While they are carried out, the robot does not use a new look.', 'D3.2'],
      ['Demonstration', 'A recording of a task that was done with the robot, usually steered by a person (teleoperation).', 'D3.3'],
      ['Pretraining', 'The long first training with very many examples of many kinds.', 'D3.3'],
      ['Fine-tuning', 'Training a finished network further, usually with a few examples of your own task.', 'D3.3'],
      ['Embodiment', 'The body of a robot: its arms, joints, hands and cameras.', 'D3.3'],
      ['LoRA', 'Fine-tuning with a small correction beside the large, fixed table of numbers.', 'D3.3'],
      ['Catastrophic forgetting', 'New training overwrites what a network had learned before.', 'D3.3'],
      ['Weights', 'The trained parameters as a file. They can have another licence than the code.', 'D3.4'],
      ['Open model', 'Not one thing. Ask separately for code, weights and examples, and for their licences.', 'D3.4'],
      ['Success rate', 'Successful trials divided by all trials. Always ask what was counted, and how often.', 'D3.4'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      { head: 'How robots with language models work', ids: ['zitkovich2023', 'brohan2023', 'kim2025openvla', 'black2025', 'black2025pi05', 'shukor2025', 'nvidia2025gr00t', 'octo2024', 'kim2025oft', 'kadam2026', 'dosovitskiy2021', 'vaswani2017', 'beyer2024', 'grattafiori2024', 'moravec1988', 'shao2026'] },
      { head: 'How movements are written', ids: ['pertsch2025', 'lipman2023', 'zhao2023'] },
      { head: 'Examples and training', ids: ['openx2024', 'oxe_table', 'nvidia2026n17', 'nvidia2026gr00t2', 'kareer2025', 'zheng2026egoscale', 'hu2022', 'mccloskey1989', 'smolvla_data'] },
      { head: 'Models and licences, December 2026', ids: ['openvla_code', 'openpi', 'gemma_terms', 'groot_code', 'lerobot_smolvla', 'deepmind2026b', 'uniteai2026', 'pi2026pi07'] },
      { head: 'Go deeper', ids: DEEPIDS },
      { head: 'Robot models in the pictures', ids: ['menagerie'], lines: ['SO-101, Panda and Stretch 3: Apache 2.0. ALOHA and Unitree G1: BSD 3-Clause. Rendered with MuJoCo'] },
      { head: 'Made for this course', lines: ['All other pictures, animations and charts: own simulations and calculations. Exercise: Webots R2027a, Cyberbotics', 'Answers of a vision-language model on two slides: Claude Opus 5.6, Anthropic, 25 December 2026'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at arXiv or on the page itself.

Numbers of companies are claims of the companies. The slides say so.

The licences in D3.4 were read on 26 December 2026. They can change. The robot models in the pictures keep the licences of their makers.

The equations are pictures, so that they look the same on every computer. Their LaTeX source is in the alternative text.`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['D3.G1', 'Attention in numbers', 'The formula, one example by hand, and why pictures are kept small'],
      ['D3.G2', 'Choosing what the numbers mean', 'Frames, relative chunks, rotations, rates and scales'],
      ['D3.G3', 'From waves to tokens', 'The cosine transform, rounding, and what trembling costs'],
      ['D3.G4', 'Flow matching, step by step', 'Loss, exact field, steps, a trained network, diffusion'],
      ['D3.G5', 'Inside a model with an action expert', 'Who may look at whom, what is reused, blocked gradients'],
      ['D3.G6', 'One network for unequal bodies', 'Padding, own inputs and outputs, when sharing helps'],
      ['D3.G7', 'Learning from films of people', 'Retargeting, latent actions, what the studies measured'],
      ['D3.G8', 'Symmetry, time, learning without labels', 'Equivariance with an experiment, features for robots'],
      ['D3.G9', 'LoRA, and what fine-tuning erases', 'Rank, memory, remedies against forgetting'],
      ['D3.G10', 'How to read a company’s number', 'Task horizon, and licences along the chain'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need vectors, matrices, derivatives and a little probability (A0, B2).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of D3 continues with D3.G11.`,
  );

  // ──────────────── G1
  s = D.deep(
    'D3.G1',
    'Text left',
    'Attention: a weighted average with learned weights',
    [
      'This item gives the formulas behind the slides about tokens.',
      'A language model gives one probability for each entry of its list, given all tokens so far.',
      'Inside, every token makes three lists of numbers: a **query** //q// (what do I look for?), a **key** //k// (what do I offer?), a **value** //v// (what do I pass on?). Three trained matrices compute them.',
      'The score is the scalar product of query and key. The exponential function and the sum turn the scores into shares that add up to 1.',
    ],
    `FORMULAS
P is the probability of the next token.
s_i is the score of token i, d the length of the lists; dividing by the square root of d keeps the scores in a useful range. w_i is the share (softmax), the result is the weighted average of the values.

IN A REAL MODEL this happens in many layers, each with several "heads" (several sets of q, k, v). A language model may look only at earlier tokens: the shares of later ones are set to zero (causal mask). The position of a token has to be added, because the formula itself does not know the order. For squares of a picture the position has two coordinates.

VISION TRANSFORMER: the same formula without the causal mask, every square may look at every other one.

The next slide computes the example of the main part by hand.`,
  );
  formula(s, 'D3_part1_eq_g1_next', ['Language model:', 'the next token'], 5.7, 1.4, 7.03, 1.2, { fs: 20, split: 4.9, size: 15 });
  formula(s, 'D3_part1_eq_g1_share', ['Scores //s//', 'and shares //w//'], 5.7, 2.8, 7.03, 1.6, { fs: 20, split: 5.3, size: 15 });
  formula(s, 'D3_part1_eq_g1_out', ['The new content', 'of the token'], 5.7, 4.6, 7.03, 1.45, { fs: 22, split: 4.9, size: 15 });
  src(s, cites('vaswani2017', 'dosovitskiy2021'), 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G1',
    'Text left',
    'The lemon, calculated by hand',
    [
      'In the main part “lemon” looked for yellow. Here are the numbers.',
      'The label of each square says how yellow, blue, green, red and white it is. The query of “lemon” is a list with one large entry, at yellow.',
      'Two of the 256 squares are yellow. Their scores are 6.43 and 5.95, all others have 0.',
      'The exponential function makes 620 and 384 out of them. So two squares get 80%, although there are 254 others.',
      'With half of the scores they would get 8% and 7%: sharp attention needs large scores.',
    ],
    `BY HAND
exp(6.43) = 620, exp(5.95) = 384. Sum = 620 + 384 + 254 x 1 = 1,258. Shares 620 / 1,258 = 49.3% and 384 / 1,258 = 30.5%. Share of every other square 1 / 1,258 = 0.08%, all 254 together 20%.

WHY ARE THE TWO SCORES DIFFERENT? The program calculates how yellow a square is. The second square also contains some table.

WITH HALF OF THE SCORES: exp(3.215) = 24.9, exp(2.975) = 19.6; sum = 298.5; shares 8.3% and 6.6%.

"PUT" had the score 0 for all squares: each gets 1/256 = 0.39%. The result is the average of the whole picture.

TEMPERATURE: dividing all scores by a number before the exponential function makes the shares flatter or sharper. The same number is used when a chatbot chooses its next token.

IN THE EXAMPLE the lists were made by hand. In a trained model hardly any entry has a meaning that one can name.`,
  );
  D.table(
    s,
    [
      ['Square', 'Score //s//', 'e to the //s//', 'Share'],
      ['yellow, first', '6.43', '620', '**49.3%**'],
      ['yellow, second', '5.95', '384', '**30.5%**'],
      ['each of the 254 others', '0', '1', '0.08%'],
      ['sum', '', '1,258', '100%'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.9, 1.2, 1.5, 1.43], fs: 17, rowH: [0.52, 0.58, 0.58, 0.58, 0.55] },
  );
  D.card(s, 5.7, 4.6, 7.03, 1.3);
  D.eq(s, 'D3_part1_eq_g1_num', 5.9, 4.6, { fs: 22, w: 6.6, h: 1.3 });

  s = D.deep(
    'D3.G1',
    'Text left',
    'Every token looks at every token',
    [
      'With //n// tokens there are //n//² scores in each layer. Twice as many tokens cost four times as many scores.',
      'One camera and a sentence: 266 tokens. Three cameras: 778 tokens, and **8.6 times** as many scores.',
      'Three ways out are common: small pictures, squares joined to fewer tokens (SmolVLA uses 64 for a picture), and results that are kept for the next tokens (**cache**).',
      'The last one makes writing quick: a new token compares only itself with the old ones.',
    ],
    `COST
266 x 266 = 70,756 and 778 x 778 = 605,284 scores per layer and head; ratio 8.55.

IN PRACTICE the cost of the scores is only a part. The other layers of the network grow with n, not with its square. For the lengths used in robots the time grows somewhere between n and n squared.

CACHE: when a model writes token after token, keys and values of all earlier tokens stay the same. They are stored, so each new token costs n scores instead of n squared. This is why memory grows during a long answer. Item G5 uses the same idea for flow matching.

SHARPER PICTURES: 448 x 448 pixels give 1,024 squares, 16 times as many scores among the squares as 224 x 224. PaliGemma exists with 256, 1,024 and 4,096 tokens for a picture.`,
  );
  bar(s, ['1 camera: 266 tokens', '3 cameras: 778 tokens'], [['Scores per layer', [N.tokens.products_one_picture, N.tokens.products_three], 't']], 5.7, 1.4, 7.03, 3.3, {
    dir: 'bar',
    cols: ['5B51B8'],
    hi: 760000,
    f: '#,##0',
    cf: 16,
    df: 18,
    gap: 45,
    title: 'Scores in one layer, for one set of queries',
    alt: 'Bar chart: 70,756 scores with one camera, 605,284 with three',
  });
  rows(
    s,
    [
      ['Small pictures', '256 squares instead of 1,024', X.S],
      ['Joined squares', '64 tokens for a picture', X.T],
      ['Cache', 'keep keys and values of old tokens', X.A],
    ],
    5.7,
    4.95,
    7.03,
    0.5,
    0.08,
    2.1,
    { f1: 16, f2: 16 },
  );
  src(s, cites('shukor2025', 'beyer2024'), 5.7, 6.75, 7.03);

  // ──────────────── G2
  //   picture D3_part1_G2_frames.png made by D3/D3_part1_figures_2d.py, part "frames"
  s = D.deep(
    'D3.G2',
    'Text left',
    '“Forward” in three frames',
    [
      'This item helps you to choose the numbers for your own data set.',
      'The same command “5 cm forward” means three movements, depending on the frame.',
      '**Robot:** easy to check, but the network must learn where the camera is.',
      '**Hand:** works at every place and direction, good for wrist cameras and for inserting.',
      '**Camera:** what the network sees is what it commands. But a moved camera changes the meaning.',
    ],
    `FRAMES
A frame is a set of axes with a zero point (A2.1).

ROBOT FRAME: common in Open X-Embodiment, but the direction of the axes differs between the data sets. In the pretraining of RT-X the hand commands of all robots were put into the same places of the form without aligning the frames: "forward" is not the same direction for all robots.

HAND FRAME: a command stays right if arm and table are moved together. UMI (hand-held grippers with a camera) uses it, because these recordings have no robot base at all.

CAMERA FRAME: some works predict pixels or movements in the camera frame and turn them into robot commands with the calibration (A3, A2.G3).

ADVICE: write the frame, the units and the sign of the gripper into the description of the data set, and test it by playing back one recording: first with a simulated arm, then with the real one as in D3.2 ("The same number, two meanings"), nobody within reach.`,
  );
  await fig(s, A + 'D3_part1_G2_frames.png', 'Three drawings of the same arm: the arrow for forward points away from the base, along the fingers, or up in the picture', {
    cap: 'The same arm, the same command, three directions.',
    src: `Hand frame: ${cites('chi2024')}. Unaligned frames: ${cites('openx2024')}`,
  });

  s = D.deep(
    'D3.G2',
    'Text left',
    'Relative to the start of the chunk',
    [
      'Changes work everywhere but their errors add up. Places do not drift but depend on the base.',
      'The third way takes both advantages: every pose in a chunk is given relative to the pose of the hand **at the start of this chunk**.',
      'The errors of the single poses do not add up, and the numbers do not depend on where the robot stands.',
    ],
    `RELATIVE POSES
T_now is the measured pose of the hand at the start of the chunk (a 4 x 4 matrix, A2.G3), T_k the planned pose at step k. The network predicts T_k relative to T_now, the robot multiplies back.

EXAMPLE FROM THE MAIN PART: errors of 1 mm per command, 50 commands. Changes: 7.0 mm (calculated with random numbers), rule: square root of 50 times 1 mm = 7.1 mm. Relative to the start: 1 mm, plus the error of the measured start, which is common to all.

UMI calls this "relative trajectory" and found it better than changes and than absolute poses in its own tests. ACT and π0 predict joint angles; π0 uses changes against the state at the start of the chunk for some robots.

FOR JOINT ANGLES the same choice exists: angle, change against the last command, change against the state at the start.`,
  );
  formula(s, 'D3_part1_eq_g2_rel', ['Pose //k// of a chunk,', 'seen from its start'], 5.7, 1.4, 7.03, 1.25, { fs: 23, split: 4.8, size: 16 });
  D.table(
    s,
    [
      ['', 'Drift?', 'Depends on the base?', 'After 50 steps*'],
      ['**Change**', 'yes', 'no', '7 mm'],
      ['**Place**', 'no', 'yes', '1 mm'],
      ['**Relative to the start**', 'no', 'no', '1 mm'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.5, 1.0, 1.8, 1.73], fs: 16.5, rowH: [0.75, 0.62, 0.62, 0.62] },
  );
  cap(s, '* Random error of 1 mm per command, own calculation.', 5.7, 5.75, 7.03, 0.3);
  src(s, cites('chi2024'), 5.7, 6.2, 7.03);

  s = D.deep(
    'D3.G2',
    'Text left',
    'Rotations and grippers as outputs',
    [
      'A network gives smooth outputs. Some ways to write a rotation jump: 179° and −179° are neighbours, their numbers are not.',
      'If the examples lie near a jump, the average of two neighbours points in the opposite direction.',
      'For large rotations take six numbers, the first two columns of the rotation matrix. For small changes three numbers are enough.',
      'The gripper is often 0 or 1. Give it its own output, and do not average it.',
    ],
    `ROTATIONS (compare A2.G8)
Every way with three or four numbers has a jump somewhere if it has to cover all rotations (Zhou et al., 2019). Six numbers (two columns, made orthogonal afterwards) have none.

EXAMPLE: yaw angles +179 and -179 degrees. The average is 0 degrees, the opposite direction.

SMALL CHANGES: within a chunk of one second the hand seldom turns by more than 90 degrees. A rotation vector (three numbers) is far from its jump at 180 degrees and works well.

BINS ALSO HELP: they give a probability for each value, so two neighbours at the ends of the range can both be likely.

GRIPPER: 0.5 means half open, which no teacher ever did. With a squared error the network gives such values shortly before it closes. A threshold, or a classification, repairs this.`,
  );
  D.table(
    s,
    [
      ['Written as', 'Numbers', 'Jumps?', 'Good for'],
      ['Three angles', '3', 'yes', 'reading by people'],
      ['Rotation vector', '3', 'at 180°', 'small changes'],
      ['Quaternion', '4', 'sign', 'storing, turning evenly'],
      ['Two columns', '6', '**no**', 'outputs of networks'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [2.2, 1.15, 1.2, 2.48], fs: 17, rowH: [0.52, 0.65, 0.65, 0.65, 0.65] },
  );
  keyCard(s, 'Average of +179° and −179° = 0°. The robot turns the wrong way round.', 5.7, 4.95, 7.03, 0.9, 18);
  src(s, `${cites('zhou2019')}. Details: A2.G8`, 5.7, 6.2, 7.03);

  s = D.deep(
    'D3.G2',
    'Text left',
    'Rate and scale',
    [
      'Before training every number is brought to the range −1 to 1, with the 1st and the 99th percentile of the data set. Values outside are cut off (clip).',
      'For changes the rate sets the scale: at 5 commands per second a hand with 65 mm/s moves 13 mm per command, at 50 commands 1.3 mm.',
      'So a model, its rate and its statistics belong together. Fine-tuning on another robot needs new statistics, and the same ones on the robot afterwards.',
      'At high rates small changes drown in the noise of the measurement.',
    ],
    `NORMALISATION
a is the original number, q1 and q99 are the percentiles of this axis in the training data. Values outside are cut off here (clip). Some programs leave them outside. In the example with the accidents the largest value would become 25.7.

ONE AXIS THAT NEVER MOVES: q99 - q1 is nearly zero, and the division blows up noise. Set such an axis to zero or give the range a minimum.

MANY ROBOTS: each data set keeps its own statistics. Otherwise the slow robot uses only a small part of the range.

A CHUNK: some programs normalise each step of the chunk separately, because later steps relative to the start are larger.

NOISE: encoders with 0.1 degree and a lever of 40 cm give 0.7 mm. At 50 commands per second a change of 1.3 mm is hardly larger. Targets instead of changes, or a lower rate with interpolation in between, help.`,
  );
  formula(s, 'D3_part1_eq_g2_norm', ['Unit of the robot', 'to −1 … 1'], 5.7, 1.4, 7.03, 1.45, { fs: 23, split: 4.6, size: 16 });
  D.table(
    s,
    [
      ['Commands per second', 'Movement at 65 mm/s', 'Compared with 0.7 mm noise'],
      ['5', '13 mm', '19 times larger'],
      ['15', '4.3 mm', '6 times larger'],
      ['50', '1.3 mm', '2 times larger'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [2.2, 2.4, 2.43], fs: 17, rowH: [0.8, 0.6, 0.6, 0.6] },
  );
  cap(s, 'Noise: 0.1° at a lever of 40 cm. Own calculation.', 5.7, 5.95, 7.03, 0.3);

  // ──────────────── G3
  s = D.deep(
    'D3.G3',
    'Text left',
    'The cosine transform and the rounding',
    [
      'This item shows how 50 movements become a few whole numbers, and what is lost.',
      'The transform writes the movement as a sum of cosine waves. Wave 0 is the constant part, wave 1 is half a period, and so on. Without rounding nothing is lost.',
      'Then every number is multiplied by γ and rounded. Large γ: fine and long. Small γ: coarse and short.',
      'Smooth movements have few large waves. In our example only −28, 18 and 1 are left of 50 numbers.',
    ],
    `FROM WAVES TO TOKENS (FAST)
a_i are the n movements of one axis in a chunk (after normalisation), c_k the coefficients, gamma the scale. The formula holds for k = 1, 2, 3 ...; for the constant part, k = 0, the factor in front is the square root of 1/n, so c_0 is the mean times the square root of n. OUR EXAMPLE is in millimetres, with gamma = 1: the mean is -4 mm, and -4 x 7.07 = -28.

ORDER: for several axes the coefficients are written with the slow waves of all axes first. If the model writes the coarse shape first, a mistake in a late token does less harm.

LAST STEP: byte-pair encoding, the same method that makes the token lists of language models. Pairs of numbers that often stand together become one new token. The long rows of zeros disappear in this way.

THE CHUNK HAS A FIXED LENGTH, but the number of tokens is not fixed. The decoder needs a rule for answers that cannot be turned back into a movement. The published program of FAST then uses zeros for all waves. After the normalisation is undone, zero is the middle of the range and not always "stop". So the program that steers the robot needs a rule of its own, for example: finish the old chunk, then stop and hold the position. "Stop" must not mean "power off": an arm without brakes falls down.

COMPARE: JPEG uses the same transform in two dimensions, with a different step for each wave.`,
  );
  formula(s, 'D3_part1_eq_g3_dct', ['Share of', 'wave //k// ≥ 1'], 5.7, 1.4, 7.03, 1.5, { fs: 19, split: 5.6, size: 15 });
  formula(s, 'D3_part1_eq_g3_round', ['Whole number', 'for the token list'], 5.7, 3.1, 7.03, 1.1, { fs: 23, split: 4.6, size: 16 });
  D.txt(s, '**The first eight numbers of our example**', { x: 5.7, y: 4.45, w: 7.03, h: 0.35, fontSize: 16 });
  N.waves.first.forEach((v, i) => box(s, String(v).replace('-', '−'), '', 5.7 + i * 0.885, 4.9, 0.8, 0.7, v ? X.A : X.G, { fs: 19 }));
  D.txt(s, 'Waves 0, 2 and 4 are left. The other 47 numbers are 0.', { x: 5.7, y: 5.72, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, cites('pertsch2025', 'ahmed1974', 'sennrich2016'), 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G3',
    'Text left',
    'A trembling hand needs more numbers',
    [
      'We rounded the same movement with steps from 0.25 to 4, once smooth and once with a tremble of 0.15 mm in every command.',
      'With fine steps the tremble is written down as well: 58 numbers instead of 15.',
      'With coarse steps both need the same few numbers. The rounding has removed the tremble.',
      'The largest error during the second grows from about 1 mm to nearly 9 mm. The right step depends on the error that the gripper tolerates.',
    ],
    `OUR SWEEP (own calculation, all three axes together, 50 commands)
Step 0.25: smooth 15 numbers, error 0.6 mm; shaky 58 numbers, 1.2 mm.
Step 0.5: 13 numbers, 2.0 mm; 21 numbers, 2.3 mm.
Step 1: 12 numbers, 3.2 mm; 12 numbers, 4.1 mm.
Step 2: 12 numbers, 6.2 mm; 12 numbers, 6.3 mm.
Step 4: 8 numbers, 8.5 mm; 8 numbers, 8.9 mm.
The step is 1 divided by gamma. The error is the largest distance from the planned way of the hand during the second. At the end of the second it is a little smaller, for example 2.3 instead of 3.2 mm (step 1, smooth).

WHY SO LARGE? The movements are changes, and an error in a slow wave moves the whole second to one side. Relative poses (G2) behave better.

THE PAPER uses joint angles or hand poses, normalises them first, takes one gamma for all data sets, and reports a small loss.`,
  );
  {
    const st = ['0.25', '0.5', '1', '2', '4'],
      two = (k) => [
        ['smooth', st.map((x) => N.waves['smooth_' + x][k]), 's'],
        ['with a tremble', st.map((x) => N.waves['shaky_' + x][k]), 'a'],
      ];
    bar(s, st, two(0), 5.7, 1.3, 7.03, 2.45, {
      hi: 72,
      cf: 14.5,
      df: 14.5,
      leg: false,
      title: 'Numbers that are not zero',
      alt: 'Bar chart: with the finest step 15 numbers for the smooth and 58 for the trembling movement, with the coarsest step 8 for both',
    });
    bar(s, st, two(1), 5.7, 3.8, 7.03, 2.55, {
      hi: 11,
      f: '0.0',
      cf: 14.5,
      df: 14.5,
      xt: 'Rounding step (mm)',
      title: 'Largest error in mm',
      alt: 'Bar chart: the error grows from 0.6 to 8.5 mm for the smooth movement and from 1.2 to 8.9 mm for the trembling one',
    });
  }
  src(s, 'Own calculation: 50 commands, three axes', 5.7, 6.4, 7.03);

  // ──────────────── G4
  s = D.deep(
    'D3.G4',
    'Text left',
    'The loss of flow matching',
    [
      'This item derives the method, tests it with a small network and compares it with diffusion.',
      'Take a demonstration //a//, noise ε from a normal distribution, and a time //t// between 0 and 1. The mixture //x// moves on a straight line from the noise to the demonstration.',
      'The speed on this line is //a// − ε. The network //v// sees the mixture, the time and the observation //o// (picture, sentence, state). It learns to give this speed.',
    ],
    `THE METHOD
a is a whole chunk, for example 50 x 14 numbers. epsilon has the same size. t is drawn anew for every example.

TWO CONVENTIONS exist: here noise is at t = 0 and data at t = 1. Papers on diffusion count the other way round. Check this before you copy a formula or a program.

WHICH TIMES? A uniform t is the simplest choice. π0 draws t from a beta distribution that prefers early, noisy times. The reason given: a picture and a sentence determine the movement quite well, so the difficult part is at the noisy end.

LOSS PER STEP AND AXIS: the squared error is averaged over all numbers of the chunk. The empty places of the form (G6) can be left out of this mean with a mask. This is a choice: the open program of π0 counts them, too.

NAMES: "flow matching" (Lipman et al.) and "rectified flow" (Liu et al.) were published at the same time and share this straight line.`,
  );
  formula(s, 'D3_part1_eq_g4_mix', ['The mixture', 'at time //t//'], 5.7, 1.4, 7.03, 1.25, { fs: 24, split: 5.0, size: 16 });
  D.card(s, 5.7, 2.9, 7.03, 1.35);
  D.eq(s, 'D3_part1_eq_g4_loss', 5.85, 2.9, { fs: 23, w: 6.7, h: 1.35 });
  D.table(
    s,
    [
      ['Symbol', 'Meaning'],
      ['//a//', 'demonstration, a whole chunk'],
      ['ε', 'noise, as large as the chunk'],
      ['//t//', '0 = noise, 1 = demonstration'],
      ['//o//', 'picture, sentence, joint angles'],
    ],
    { x: 5.7, y: 4.45, w: 7.03, colW: [1.5, 5.53], fs: 15, rowH: [0.38, 0.38, 0.38, 0.38, 0.38] },
  );
  src(s, cites('lipman2023', 'liu2023flow', 'black2025'), 5.7, 6.55, 7.03);

  //   picture D3_part1_G4_field.png made by D3/D3_part1_figures_2d.py, part "field"
  s = D.deep(
    'D3.G4',
    'Text left',
    'What the best network would answer',
    [
      'Many pairs of noise and demonstration lead through the same point //x//. The best answer to a squared error is the **mean** of their speeds.',
      'For a finite set of demonstrations it can be written down: a weighted mean of all demonstrations, minus //x//. The weights say which ones fit the mixture.',
      'At //t// = 0 all weights are equal: the first arrow points to the average of all. Later arrows point to a **weighted** average, and one side wins, unless //x// lies exactly in the middle.',
      'With few steps a path can still end between the examples.',
    ],
    `THE EXACT FIELD
The conditional density of x given a_i is a normal distribution with mean t a_i and standard deviation (1 - t). Bayes' rule gives the weights w_i (they add up to 1). Insert epsilon = (x - t a)/(1 - t) into a - epsilon and take the mean: (sum of w_i a_i - x)/(1 - t).

ASSUMPTIONS: independent noise from a standard normal distribution, one fixed observation, every demonstration equally likely, t < 1.

THE PICTURE: one number with two good answers, +0.62 and -0.62. Teal starts end above, orange ones below. Close to the middle the decision comes late.

A PERFECT NETWORK ONLY REPEATS ITS DEMONSTRATIONS. This is the limit of very many small steps: then almost every path ends in one of the training examples. The exception is a start exactly in the middle, x = 0: both weights stay equal, the arrow stays zero, and the path never leaves.
WITH A FINITE NUMBER OF STEPS there is no guarantee. Start at x = 1 and take two steps: 0.5, then 0.34, which is no example. Own calculation with 20,000 random starts, share of paths that end more than 0.01 away from both examples: 25% with 5 steps, 0.9% with 10, none with 20.
A trained network is smooth between the examples: this error is what makes it useful for new situations. The best training loss is not zero, either: the variance of a - epsilon at a given x remains.`,
  );
  await fig(s, A + 'D3_part1_G4_field.png', 'Field of arrows over time for one number with two good answers: paths from noise split and end at plus or minus 0.62', {});
  D.card(s, 5.7, 5.35, 7.03, 1.2);
  D.eq(s, 'D3_part1_eq_g4_exact', 5.8, 5.35, { fs: 17, w: 6.83, h: 1.2 });

  s = D.deep(
    'D3.G4',
    'Text left',
    'Exact arrows against a trained network',
    [
      'The robot follows the arrows in steps of length //h//.',
      'We trained a small network (148,000 parameters) five times on the 160 demonstrations around the vase and counted the paths that hit it.',
      'With ten steps none hits the vase with exact arrows, 2 to 3% with the network. Both sides stay equally likely.',
      'Methods with one or two steps learn the long arrows separately, for example **shortcut models**: the step length becomes an input of the network.',
    ],
    `THE EXPERIMENT (own calculation)
A path hits the vase if its line touches the circle in the picture. None of the 160 demonstrations does.
Exact arrows, 4,000 starts: 1 step 100%, 2 20.6%, 3 5.2%, 5 0.2%, 10 and 20 none.
Trained network, five trainings, mean: 98.4%, 23.8%, 12.5%, 5.5%, 2.7%, 1.7%. The spread at ten steps: 2.1 to 2.9%.
Side: 49 to 52% of the paths pass on the left.

EULER is the simplest method: x + h v. Methods of higher order need fewer steps for the same error but two or more calls per step.

WHY ARE THE WAYS CURVED if every training pair moves on a straight line? Because the arrows are means over many pairs. "Rectified flow" straightens the ways by training again with pairs that the first network has made.

SHORTCUT MODELS (2025) learn that one step of length 2h must lead to the same place as two steps of length h.`,
  );
  formula(s, 'D3_part1_eq_g4_euler', ['One step', 'of length //h//'], 5.7, 1.35, 7.03, 1.0, { fs: 23, split: 5.0, size: 16 });
  bar(
    s,
    ['1', '2', '3', '5', '10', '20'],
    [
      ['exact arrows', Object.values(N.vase.hit), 's'],
      ['trained network, mean of 5', ['1', '2', '3', '5', '10', '20'].map((k) => N.flow.hit[k][0]), 'a'],
    ],
    5.7,
    2.5,
    7.03,
    3.7,
    { hi: 116, f: '0.#', cf: 15, df: 14, xt: 'Number of steps', title: 'Paths that hit the vase, in percent', alt: `Bar chart, paths that hit the vase with 1, 2, 3, 5, 10 and 20 steps: ${Object.values(N.vase.hit).join(', ')} percent with exact arrows, ${['1', '2', '3', '5', '10', '20'].map((k) => N.flow.hit[k][0]).join(', ')} percent with the trained network` },
  );
  src(s, `Own calculation. One-step methods: ${cites('frans2025', 'liu2023flow')}`, 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G4',
    'Text left',
    'Flow matching and diffusion',
    [
      'Diffusion learns to remove noise. Its central quantity is the **score**: the direction in which the density of the mixtures grows fastest.',
      'With normally distributed noise the arrows of the flow and the score can be computed from each other.',
      'They differ on the way: diffusion often adds new noise in each step, the flow follows a fixed way after the random start.',
    ],
    `SCORE AND FLOW
For x_t = (1 - t) eps + t a with normal noise the formula on the right holds. Check it: the score is -(x - t m)/(1 - t)^2 with m the weighted mean of the demonstrations, and v = (m - x)/(1 - t). Insert it. The way back, from the score to the arrows, needs t > 0.

CONSEQUENCES
- A trained flow model can also be sampled with extra noise in each step (a stochastic differential equation), which repairs some errors of earlier steps.
- Diffusion can be run without new noise (DDIM, probability flow), which is nearly the same as a flow with another schedule.

IN ROBOTICS: Diffusion Policy (2023) used 100 noise levels in training and about 10 to 16 steps on the robot. π0 (2024) uses a flow with 10 steps, GR00T N1 with 4.

WHAT IS NOT SOLVED BY EITHER: both imitate the demonstrations. A bad demonstration is imitated, too.`,
  );
  formula(s, 'D3_part1_eq_g4_score', ['Score of the mixtures', 'from the arrows'], 5.7, 1.4, 7.03, 1.35, { fs: 22, split: 4.7, size: 16 });
  D.table(
    s,
    [
      ['', 'Diffusion', 'Flow matching'],
      ['**Learns**', 'the noise, or the score', 'the arrow from noise to data'],
      ['**On the way**', 'often new noise', 'a fixed way'],
      ['**Steps on a robot**', 'about 10 to 16', '4 to 10'],
      ['**Example**', 'Diffusion Policy', 'π0, GR00T N1, SmolVLA'],
    ],
    { x: 5.7, y: 3.0, w: 7.03, colW: [2.0, 2.4, 2.63], fs: 16.5, rowH: [0.5, 0.6, 0.55, 0.55, 0.6] },
  );
  src(s, cites('chi2023', 'black2025', 'nvidia2025gr00t', 'shukor2025'), 5.7, 6.2, 7.03);

  // ──────────────── G5
  s = D.deep(
    'D3.G5',
    'Text left',
    'Who may look at whom',
    [
      'This item opens a model with an action expert and shows why it is fast.',
      'The tokens of π0 form three blocks: pictures with the sentence, the state of the robot, and 50 noisy movements.',
      'A block may look at itself and at earlier blocks, never at later ones. The movements see everything. The pictures do not see the movements.',
      'So the first block stays the same while the movements change in ten steps.',
    ],
    `THE BLOCK MASK OF π0
The table shows allowed (1) and forbidden (0) attention, rows look at columns.

Block 1: pictures (256 tokens each) and sentence. It is separated from the rest so that the language model sees the kind of input it was trained with.
Block 2: the state (joint angles), one token.
Block 3: 50 movements, one token each, mixed with noise. They may look at each other in both directions: the whole chunk is made together.

TWO SETS OF WEIGHTS: tokens of block 1 go through the parameters of PaliGemma (width 2,048), those of blocks 2 and 3 through the action expert (width 1,024). They meet only in the attention: queries, keys and values of both are put together.

THE TIME t is mixed into the movement tokens. π0.5 and GR00T N1 use it to scale the layers of the expert (adaptive normalisation).`,
  );
  {
    const L = ['pictures, sentence', 'state', '50 movements'],
      x0 = 8.05,
      y0 = 2.15,
      c = 1.45;
    D.txt(s, '**may look at**', { x: x0, y: 1.32, w: 3 * c + 0.3, h: 0.32, fontSize: 16, align: 'center' });
    L.forEach((t, j) => D.txt(s, t, { x: x0 + j * (c + 0.1) - 0.05, y: 1.65, w: c + 0.1, h: 0.45, fontSize: 14, align: 'center', valign: 'middle' }));
    L.forEach((t, i) => {
      D.txt(s, '**' + t + '**', { x: 5.7, y: y0 + i * 1.05, w: 2.25, h: 0.95, fontSize: 16, valign: 'middle', align: 'right' });
      L.forEach((_, j) => box(s, j <= i ? 'yes' : 'no', '', x0 + j * (c + 0.1), y0 + i * 1.05, c, 0.95, j <= i ? [X.S, X.T, X.A][i] : 'B9C3CA', { fs: 18 }));
    });
  }
  keyCard(s, 'The first row never depends on the movements. Its results are computed **once** and kept.', 5.7, 5.5, 7.03, 0.85, 17);
  src(s, cites('black2025'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D3.G5',
    'Text left',
    'Where the 73 milliseconds go',
    [
      'The large part computes the keys and values of 778 tokens once: 32 ms. They are stored (cache, G1).',
      'In each of the ten flow steps only 51 small tokens are computed. They read the stored ones: 2.7 ms per step.',
      'Without the cache the large part would run ten times. The answer would take about 0.36 s, by our calculation.',
      'With a slow connection to a computer elsewhere, the way of the pictures adds to this.',
    ],
    `TIME BUDGET (paper on π0, RTX 4090)
Image encoders 14 ms, large part 32 ms, ten steps of the expert 27 ms, together 73 ms. With a computer in another place the authors measured 13 ms more for the network: 86 ms.

OUR CALCULATION without a cache: 14 + 10 x (32 + 2.7) = 361 ms.

778 TOKENS holds for three cameras with 256 tokens each and a sentence of 10 tokens.

WHAT TO DO ON A SMALL COMPUTER: fewer cameras, joined squares, fewer steps, numbers with fewer bits (D4). Each acts on another term of the sum, so measure first which one is largest.

THE REACTION TIME of the robot is longer than 73 ms: exposure and transport of the picture, waiting for the next free look, the remaining movements of the old chunk. D3.5 and D4 deal with that.`,
  );
  bar(s, ['π0 as built', 'without a cache'], [['pictures to tokens', [14, 14], 's'], ['large part', [32, 320], 't'], ['action expert, 10 steps', [27, 27], 'a']], 5.7, 1.35, 7.03, 3.9, {
    dir: 'bar',
    hi: 380,
    f: '0',
    cf: 17,
    df: 16,
    gap: 40,
    title: 'Milliseconds for one answer',
    alt: 'Bar chart: with the cache 14, 32 and 27 milliseconds; without it the large part takes 320 milliseconds',
  });
  keyCard(s, '14 + 32 + 27 = **73 ms**.   Without the cache: 14 + 320 + 27 = **361 ms**.', 5.7, 5.4, 7.03, 0.8, 17);
  src(s, `First bar group: ${cites('black2025')}, RTX 4090. Second: own calculation`, 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G5',
    'Text left',
    'The expert can damage the large part',
    [
      'In training the error of the movements also flows back into the large part. A fresh expert gives noisy corrections and disturbs what the language model knew.',
      '**Knowledge insulation** (2025) stops this flow. The large part learns from tokens instead: compressed movements and questions about pictures.',
      'The expert learns with flow and may read the large part, but cannot change it.',
      'On the robot only the expert writes the movements.',
    ],
    `KNOWLEDGE INSULATION
The authors (Physical Intelligence) compare several trainings on real robots. In one task (clearing a table) π0 needed 7.5 times as many training steps as the new method to reach a similar result, and models that were trained without protection followed the instructions less well.

WHY TOKENS FOR THE LARGE PART? It was trained to guess tokens. Compressed movements (FAST) are a task of the same kind, so its inner numbers learn what matters for movements without a shock.

"STOP GRADIENT": in the program one line. The forward calculation is unchanged, in the backward calculation the derivative at this place is set to zero.

COMPARE G9: this is a remedy against forgetting, too. There one limits which parameters learn, here one limits from which error they learn.

The authors tested their own method. π0.5 was trained in this style.`,
  );
  {
    box(s, 'Large part', 'pictures, sentence', 5.9, 2.0, 2.9, 1.5, X.DK, { fs: 20, fs2: 15 });
    box(s, 'Action expert', 'flow, 50 movements', 9.7, 2.0, 2.9, 1.5, X.A, { fs: 20, fs2: 15 });
    D.line(s, 8.85, 2.45, 9.65, 2.45, { arrow: true, w: 3, color: X.INK });
    D.line(s, 9.65, 3.1, 9.3, 3.1, { arrow: true, w: 3, color: X.A });
    D.line(s, 9.22, 2.85, 9.22, 3.35, { w: 5, color: X.A });
    D.txt(s, 'reads', { x: 8.75, y: 2.05, w: 1.0, h: 0.32, fontSize: 14, align: 'center' });
    D.txt(s, 'error is stopped', { x: 8.35, y: 3.55, w: 1.8, h: 0.32, fontSize: 14, align: 'center', color: X.A });
    D.line(s, 7.35, 3.55, 7.35, 4.0, { arrow: true, w: 3, color: X.INK });
    D.line(s, 11.15, 3.55, 11.15, 4.0, { arrow: true, w: 3, color: X.INK });
    box(s, 'learns from tokens', 'movements (FAST), questions', 5.9, 4.05, 2.9, 0.95, X.T, { fs: 17, fs2: 14 });
    box(s, 'learns from arrows', 'flow matching', 9.7, 4.05, 2.9, 0.95, X.S, { fs: 17, fs2: 14 });
  }
  keyCard(s, 'In one task π0 needed 7.5 times as many training steps to become equally good (tests by the authors).', 5.7, 5.3, 7.03, 0.95, 17);
  src(s, cites('driess2025'), 5.7, 6.45, 7.03);

  // ──────────────── G6
  s = D.deep(
    'D3.G6',
    'Text left',
    'A form with empty places',
    [
      'This item compares ways to train one network with many bodies.',
      'The simplest way fills the missing places with zeros. It helps if the loss does not count them. Otherwise the network spends effort on places that no robot reads.',
      'A **mask** //m// is 1 for real places and 0 for empty ones.',
      'Each robot keeps its own percentiles, so that all real places lie between −1 and 1.',
      'What stays unsolved: place 3 can be an elbow here and a wheel there.',
    ],
    `PADDING AND MASK
d runs over the places of the form, m_d is 1 or 0, a-hat the prediction, a the example. Divide by the number of real places, not by 32. Otherwise a robot with 6 motors gets a much smaller weight in the training than one with 29. With flow matching a and a-hat are the arrows. In an empty place the right arrow is not zero, because noise was mixed in: 0 - noise.

IT IS A CHOICE, NO LAW: the open program of π0 averages over all 32 places and works, too.

IN USE the robot ignores the empty places.

MISSING CAMERAS are handled in the same way: black pictures whose tokens are masked in the attention.

THE LABEL of the body can be a word in the sentence ("robot: panda"), a learned list of numbers, or nothing at all: from the camera picture the network can often see which robot it is. The authors of RT-X did not give an explicit label for the action space.

ALIGNING THE PLACES by meaning helps: "right hand forward" always in the same place, joint angles in others, and masks for whatever is missing.`,
  );
  formula(s, 'D3_part1_eq_g6_mask', ['The mean only over', 'the real places'], 5.7, 1.4, 7.03, 1.6, { fs: 24, split: 4.6, size: 16 });
  [
    ['SO-101', 6],
    ['ALOHA', 14],
    ['Unitree G1', 29],
  ].forEach(([n, m], i) => {
    const y = 3.35 + i * 0.85;
    D.txt(s, `**${n}**`, { x: 5.7, y, w: 1.5, h: 0.45, fontSize: 17, valign: 'middle' });
    for (let k = 0; k < 32; k++)
      s.addShape(S.rect, { x: 7.25 + k * 0.171, y: y + 0.03, w: 0.145, h: 0.4, fill: { color: k < m ? X.A : 'D5DCE1' }, line: { type: 'none' }, objectName: 'Place' });
  });
  D.txt(s, 'Orange: counted. Grey: filled with zeros, not counted.', { x: 5.7, y: 5.9, w: 7.03, h: 0.32, fontSize: 15, color: X.G });
  src(s, `32 places: ${cites('openpi')}. Data without explicit label: ${cites('openx2024')}`, 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G6',
    'Title only',
    'Four ways to mix bodies',
    null,
    `FOUR WAYS
1. PADDING: simple, one network, one output. A new robot can use it at once. π0.
2. OWN INPUTS AND OUTPUTS around a shared trunk: every body has small networks for its state and its movements. HPT (2024) calls them stem, trunk and head and trained with 52 data sets; the authors report more than 20% better success on tasks that were not in the training. GR00T N1 does the same per body. A new robot needs new small networks, which must be trained first. Our toy robots have only the second half: a common part for picture and word, and for each robot an output of its own (98 numbers), but no input of its own.
3. A SHARED SPACE: all arms are described by the movement of the hand and the gripper, as in RT-X. This fits single arms. It hides the elbow and does not fit legs.
4. LATENT ACTIONS: a learned small code for "what changed between two pictures", which works even for films without any robot (G7).

A GRAPH OR A SEQUENCE OF JOINTS as input is a further line of research: the network then reads the structure of the body itself.

ALIGNMENT MEANS: similar situations of different bodies should have similar inner numbers. One test: train a tiny classifier that guesses the robot from the inner numbers. If it succeeds easily, the network still keeps the bodies apart. This is a hint and no proof: it can store the name of the robot beside features that all bodies share. Better: show two robots the same scene and compare the inner numbers, or train the output with one robot and test it with the other.`,
  );
  D.table(
    s,
    [
      ['Way', 'What is shared', 'New robot', 'Example'],
      ['**Padding**', 'everything, with empty places', 'works at once, badly', 'π0'],
      ['**Own inputs and outputs**', 'the large middle part', 'needs new small networks', 'GR00T N1, HPT'],
      ['**Shared space**', 'everything, as hand movement', 'if it is an arm with a gripper', 'RT-X, OpenVLA'],
      ['**Latent actions**', 'a learned code for changes', 'needs a translator to its motors', 'LAPA'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 3.4, 3.45, 2.28], fs: 17, rowH: [0.52, 0.78, 0.78, 0.78, 0.78] },
  );
  keyCard(s, '**Aligned** means: two robots in the same situation have similar inner numbers. For seeing this is easier than for moving.', 0.6, 5.45, 12.13, 0.9, 18);
  src(s, cites('black2025', 'nvidia2025gr00t', 'wang2024hpt', 'openx2024', 'kim2025openvla', 'ye2025lapa'));

  s = D.deep(
    'D3.G6',
    'Text left',
    'When does sharing help?',
    [
      'The authors of Open X-Embodiment trained networks with the data of one laboratory, and with **shared data** of 9 types of robots.',
      '**Small data sets:** the shared network succeeded 50% more often than the original method of the laboratory, on average over five of them.',
      '**Large data sets:** the small shared network (35 million parameters) got worse. The one with 55 billion was better, equal, or one point lower.',
      'A network needs enough parameters to hold many bodies. Otherwise they compete.',
    ],
    `NUMBERS FROM TABLE I OF THE PAPER
Bridge data, tested in Stanford: original method 13%, RT-1 trained with this data only 40%, RT-1-X (shared data) 27%, RT-2-X (shared data, 55 billion) 50%. Tested in Berkeley: 13, 30, 27, 30%. Google robot: RT-1 92%, RT-1-X 73%, RT-2-X 91%.

NOT THE WHOLE COLLECTION: the shared data came from 9 types of robots. The 22 types of the paper are the state at publication; the collection had grown after the experiment.

THE WORDS: underfitting means that a network has too few parameters (or too little training) to fit its examples.

NOT A PURE TEST OF SHARING: RT-2-X also had web pretraining. The paper contains further comparisons for this.

HOW TO TEST IT YOURSELF: (1) your data only, (2) shared pretraining and then your data, (3) the same number of additional examples of your own robot instead of foreign ones. Only (3) tells you whether the foreign data were worth collecting.

In our toy the shared pretraining gave ${toy('A_50')} against ${toy('B_50')}% at 50 demonstrations.`,
  );
  bar(
    s,
    ['Bridge arm (Stanford)', 'Bridge arm (Berkeley)', 'Google robot'],
    [
      ['small network, own data', [40, 30, 92], 's'],
      ['small network, shared data', [27, 27, 73], 'a'],
      ['55 billion, shared data', [50, 30, 91], 't'],
    ],
    5.7,
    1.35,
    7.03,
    4.7,
    { hi: 110, f: '0', cf: 14.5, df: 16, title: 'Successful trials in percent, large data sets', alt: 'Bar chart: the small shared network is worse than the one with own data in all three places (27, 27 and 73 against 40, 30 and 92 percent); the large shared one is better in Stanford (50), equal in Berkeley (30) and one point lower with the Google robot (91)' },
  );
  src(s, `Tests by the authors: ${cites('openx2024')}`, 5.7, 6.4, 7.03);

  // ──────────────── G7
  s = D.deep(
    'D3.G7',
    'Text left',
    'From a hand to a gripper: retargeting',
    [
      'This item shows three ways to turn a film into something that a robot can learn from.',
      'The first way computes robot commands from the hand:',
      '1. find 21 points of the hand in each picture',
      '2. take the pose of the wrist, in metres, from a depth camera, trackers or a known hand size',
      '3. distance of thumb and finger → opening of the gripper',
      '4. inverse kinematics, and throw away what the arm cannot reach',
    ],
    `RETARGETING means: put the movement of one body onto another one.

WHERE ERRORS ARISE
- Scale: a single camera does not see metres (A3). The size of the hand has to be assumed.
- Covered fingers, exactly when the hand grasps.
- The robot is slower than a hand: stretch the time, and keep the limits of speed.
- The camera on the head moves. Its way must be subtracted (C3).
- The picture shows a hand, the robot later sees a gripper. Some methods paint the hand over, or cover both with the same mask.

FORCE IS MISSING in every film. For tasks with contact the robot has to practise itself, or people wear gloves with sensors.

21 POINTS are the usual number in hand trackers: the wrist and four points for each finger.

For hands with five fingers the retargeting solves a small optimisation: finger tips of robot and person should have the same distances from each other.`,
  );
  [
    ['Film', 'hand in every picture', X.S],
    ['Hand', 'wrist pose, distance of the fingers', X.T],
    ['Gripper', 'pose and opening', X.A],
    ['Arm', 'joint angles that it can reach', X.INK],
  ].forEach((r, i) => {
    box(s, r[0], r[1], 6.6, 1.4 + i * 1.12, 5.2, 0.85, r[2], { fs: 19, fs2: 15 });
    if (i < 3) D.line(s, 9.2, 2.27 + i * 1.12, 9.2, 2.5 + i * 1.12, { arrow: true, w: 3, color: X.INK });
  });
  keyCard(s, 'Lost on the way: force, touch, and the play of the fingers.', 5.7, 5.95, 7.03, 0.7, 17);

  s = D.deep(
    'D3.G7',
    'Text left',
    'Latent actions: words for “what changed”',
    [
      'This way needs no hand tracking. A network sees two pictures of a film, now and a moment later, and describes the change with a few tokens.',
      'A second network rebuilds the later picture from the first one and these tokens. So they must contain what moved.',
      'A VLA learns to guess these tokens. A few robot recordings then teach the way from tokens to motors.',
      'In LAPA some of them turned out to mean “left and forward” or “do not move”.',
    ],
    `LAPA (2024, published 2025)
STEP 1: a quantised autoencoder (VQ-VAE) with a tiny code book between two pictures. The code book is the list of the possible tokens; LAPA uses very few. The code is the latent action.
STEP 2: a vision-language model learns to predict this code from the picture and the sentence.
STEP 3: fine-tuning with real robot data; the output for the code is replaced by one for robot commands.

REPORTED for one real arm, as an average SCORE with partial points (for example 0.5 if the arm reaches the right object but does not knock it over):
- LAPA, pretrained on the robot recordings of Open X-Embodiment, films only, without the commands: 50.1%
- OpenVLA, pretrained on the same collection with the true commands: 43.9%
- LAPA, pretrained on films of PEOPLE: 34.0%; without any pretraining 21.2%.
So the 50% do not come from films of people. With two arms 30 against 26%. The pretraining needed about 30 times less computing. Tests by the authors.

THE THIRD WAY is an inverse dynamics model: a network that learns from robot data which command lies between two pictures. It then labels films with guessed commands. GR00T N1 used both ways, as additional "bodies" in the training.

THE RISK: the code describes everything that changes, also a moving camera or a person in the background. Films with a steady camera are easier.`,
  );
  {
    box(s, 'picture now', '', 5.7, 1.6, 2.1, 0.8, X.S, { fs: 17 });
    box(s, 'picture later', '', 5.7, 2.6, 2.1, 0.8, X.S, { fs: 17 });
    D.line(s, 7.85, 2.0, 8.3, 2.35, { arrow: true, w: 2.5, color: X.INK });
    D.line(s, 7.85, 3.0, 8.3, 2.7, { arrow: true, w: 2.5, color: X.INK });
    box(s, 'tokens', 'what changed?', 8.35, 2.05, 1.95, 0.95, X.T, { fs: 18, fs2: 14 });
    D.line(s, 10.35, 2.52, 10.75, 2.52, { arrow: true, w: 2.5, color: X.INK });
    box(s, 'picture later', 'rebuilt', 10.8, 2.05, 1.93, 0.95, X.A, { fs: 17, fs2: 14 });
    D.line(s, 7.85, 1.8, 11.76, 1.8, { w: 2.5, color: X.INK });
    D.line(s, 11.76, 1.8, 11.76, 2.02, { arrow: true, w: 2.5, color: X.INK });
  }
  D.table(
    s,
    [
      ['Way', 'Needs', 'Gives'],
      ['**Retargeting**', 'a visible hand', 'robot commands'],
      ['**Latent actions**', 'any film', 'a code, translated later'],
      ['**Inverse dynamics**', 'some robot data first', 'guessed commands'],
    ],
    { x: 5.7, y: 3.75, w: 7.03, colW: [2.3, 2.3, 2.43], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6] },
  );
  src(s, cites('ye2025lapa', 'nvidia2025gr00t'), 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G7',
    'Text left',
    'What the studies measured',
    [
      'The inventors tested their own methods, with their own robots.',
      'EgoScale found a law like those of language models: ten times more hours lower the error by the same amount each time.',
      'A lower error meant more success on the robot.',
      'The bridge was a small set of **matching** recordings: hand and robot in the same scene.',
    ],
    `THE STUDIES
EGOMIMIC (Georgia Tech and others): films from glasses (Project Aria), the hand and the robot are trained in one network. Reported: one additional hour of hand data helped more than one additional hour of robot data.

EGOSCALE (NVIDIA, 2026): 20,854 hours of film with hand poses, a log-linear relation between hours and validation loss, 54% better average success than without this pretraining, with a robot hand of 22 joints. The bridge: 344 table tasks, about 50 hours of matching human recordings and 4 hours of robot data.

GR00T 2 (NVIDIA, 2026): 402,730 hours according to the company, 100,000 hours published.

LAPA (2024): the two lines of the table are the same method with other films. Films of people gave a score of 34.0%, the films of the robots in Open X-Embodiment 50.1%. OpenVLA, trained with the true commands of the same robots, had 43.9%. The score gives partial points, for example for reaching the right object, so it is higher than a success rate as in D3.4.

QUESTIONS THAT ARE OPEN: how much of the gain comes from better seeing and how much from better moving? Does it hold for simple grippers? How does one get consent for thousands of hours in private homes (E3)?`,
  );
  D.table(
    s,
    [
      ['Study', 'Films', 'Result reported by the authors'],
      ['**EgoMimic**, 2024', 'glasses, a few hours', '1 hour of hands helped more than 1 of robot'],
      ['**EgoScale**, 2026', '20,854 hours', 'success 54% higher than without films'],
      ['**LAPA**, 2024', 'films of people', 'score 34%, without films 21%'],
      ['the same', 'films of robots, no commands', 'score 50%, with commands 44%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.0, 1.9, 3.13], fs: 16, rowH: [0.5, 0.85, 0.75, 0.7, 0.85] },
  );
  cap(s, 'Score: partial points count.', 5.7, 5.2, 7.03, 0.3);
  keyCard(s, 'Independent tests are rare. Read such numbers as a promise.', 5.7, 5.55, 7.03, 0.75, 17);
  src(s, cites('kareer2025', 'zheng2026egoscale', 'ye2025lapa'), 5.7, 6.4, 7.03);

  // ──────────────── G8
  //   picture D3_part1_G8_symmetry.png made by D3/D3_part1_figures_2d.py, part "symmetry"
  s = D.deep(
    'D3.G8',
    'Text left',
    'If the table turns, the answer turns',
    [
      'This item shows what else can be put into a network so that it needs fewer examples.',
      'Turn the box and the goal by 90°. The right place for the hand turns by 90°, too. A function with this property is called **equivariant**.',
      'An ordinary network does not know it. It must see examples in all directions.',
      'One can show it turned copies of the examples (augmentation), or build the network so that the rule always holds.',
    ],
    `EQUIVARIANCE
R is a rotation, x the scene, f(x) the action. INVARIANT is the special case in which the answer does not change at all: "is there a lemon?" is invariant for turns.

THREE WAYS
1. Augmentation: turned copies of the examples. Simple, only approximately right.
2. Special layers (group convolutions, Cohen and Welling 2016): exact, more complicated.
3. A standard position: turn every scene into the same direction, compute, turn back. The next slide does this.

WHERE THE SYMMETRY ENDS: gravity breaks turns about a horizontal axis. The arm breaks them, too: a place behind the base is out of reach. The camera sees the table at an angle, so a turn of the table is no turn of the picture.

EQUIVARIANT DIFFUSION POLICY (2024): the authors report for 12 simulated tasks with 100 demonstrations each an average success of 63.9%, against 42.0% for the best ordinary version: 21.9 points more. With 1,000 demonstrations the difference is 6.5 points.`,
  );
  await fig(s, A + 'D3_part1_G8_symmetry.png', 'A box, a goal and the place for the hand, and the same scene turned by 90 degrees: the answer turns with it', {});
  formula(s, 'D3_part1_eq_g8_eq', ['Turn first, or', 'turn the answer'], 5.7, 5.35, 7.03, 1.0, { fs: 25, split: 4.4, size: 16 });
  src(s, cites('cohen2016', 'wang2025eqdp'), 5.7, 6.55, 7.03);

  s = D.deep(
    'D3.G8',
    'Text left',
    'An experiment: with and without the symmetry',
    [
      'Task: where must the hand go to push the box towards the goal? The right place is 6 cm behind the box.',
      'Both networks are equal. The second one gets every scene turned, so that the box lies on the same axis. Its answer is turned back.',
      'With 50 examples the error falls from 16 to 4 mm. The ordinary network needs four times as many examples for the same.',
      'The rule must be true. A wrong symmetry is a mistake that no example can repair.',
    ],
    `THE EXPERIMENT (own calculation)
Box and goal at random places, 10 to 30 cm apart. Network: 4 inputs, two layers of 64, 2 outputs. 6,000 training steps, ten trainings per bar, tested with 2,000 new scenes. Mean error in mm, without and with the turn: 10 examples 50.8 and 23.0; 25: 31.7 and 9.7; 50: 16.2 and 4.3; 100: 7.9 and 2.4; 200: 4.4 and 1.6.

THE FORMULA: alpha is the direction of the box, R_alpha the turn by it, f-hat the ordinary network.

A WEAK POINT of the standard position: if the box lies close to the centre, a tiny change of its place makes alpha jump. Here the box is at least 10 cm away.

WHY NOT ALWAYS? Large networks with many varied examples learn much of the symmetry themselves. The gain is largest with few examples.`,
  );
  formula(s, 'D3_part1_eq_g8_turn', ['Turn back, compute,', 'turn the answer'], 5.7, 1.35, 7.03, 0.95, { fs: 23, split: 4.5, size: 16 });
  {
    const n = ['10', '25', '50', '100', '200'];
    bar(s, n, [['ordinary network', n.map((k) => N.sym[k][0]), 'a'], ['with the turn', n.map((k) => N.sym[k][2]), 's']], 5.7, 2.45, 7.03, 3.75, {
      hi: 58,
      f: '0.0',
      cf: 15,
      df: 15,
      xt: 'Examples',
      title: 'Mean error on new scenes, in mm',
      alt: 'Bar chart: the error of the ordinary network falls from 50.8 to 4.4 mm, that of the network with the turn from 23.0 to 1.6 mm',
    });
  }
  src(s, 'Own calculation, mean of 10 trainings, 2,000 test scenes', 5.7, 6.4, 7.03);

  s = D.deep(
    'D3.G8',
    'Text left',
    'Eyes that learned without labels',
    [
      '**Self-supervision** makes the training task from the data itself. People need not label the pictures.',
      'Texts from the web teach what a thing **is**. Rebuilding and comparing views teach **where** its parts are.',
      'OpenVLA uses two encoders for this reason: SigLIP (text) and DINOv2 (views).',
      'In a test with 17 robot tasks no encoder was best for all (VC-1).',
    ],
    `SELF-SUPERVISION FOR ROBOTS
CLIP and SigLIP: a picture and its text should have similar lists, a picture and a foreign text different ones. Good for names, weak for exact places. (Strictly this uses text as a label from the web.)
MAE: hide 75% of the squares and rebuild them. Used in VC-1 on films of people and on pictures.
DINOv2: two different cut-outs of one picture should give similar lists. Its features for single squares are good for matching parts.

R3M was trained with films of people: neighbouring pictures in time, and text. The authors report more than 20% better success than training from zero and more than 10% better than CLIP. This is an average over 12 simulated tasks and over three amounts of training data: 5, 10 and 25 demonstrations, for the two tasks with a robot hand 25, 50 and 100. A second experiment used a real arm with 20 demonstrations for each of five tasks: 56% success, against 24% with CLIP (ten trials per task).

OPENVLA: the authors report that fine-tuning both encoders was important for the success.

WHAT A ROBOT NEEDS FROM ITS EYES: places to the millimetre, contact yes or no, and the same answer in other light. A test for pictures from the web measures none of this. So test the encoder with the robot task.`,
  );
  D.table(
    s,
    [
      ['Training task', 'Teaches', 'Example'],
      ['Which text belongs to this picture?', 'names', 'CLIP, SigLIP'],
      ['Rebuild the hidden squares', 'shape, context', 'MAE, VC-1'],
      ['Two cut-outs, one picture', 'parts and places', 'DINOv2'],
      ['Same moment, or another one?', 'progress, contact', 'R3M, TCN'],
    ],
    { x: 5.7, y: 1.45, w: 7.03, colW: [3.2, 1.9, 1.93], fs: 17, rowH: [0.52, 0.72, 0.65, 0.65, 0.65] },
  );
  keyCard(s, 'Test the image encoder with **your** task, and count successes.', 5.7, 5.1, 7.03, 0.9, 17);
  src(s, cites('radford2021', 'zhai2023siglip', 'he2022', 'oquab2024', 'nair2023', 'majumdar2023'), 5.7, 6.3, 7.03);

  s = D.deep(
    'D3.G8',
    'Text left',
    'Features that know about time',
    [
      'For a robot the state “just before contact” matters more than the colour of the table.',
      '**Time-contrastive** learning: two cameras at the same moment should give similar lists //f//, one camera a little later a different one.',
      'So the network must ignore the view and notice what changes.',
      '**Predicting** goes further: guess the inner numbers of the next pictures. V-JEPA 2 learned this from more than a million hours of film, then less than 62 hours of robot film were enough for planning with an arm.',
    ],
    `TIME
TCN (Sermanet et al., 2018): x_i is the anchor, x_i+ the same moment from another camera, x_i- the same camera at another time, m a margin. The distance to the positive must be smaller by the margin.

V-JEPA 2 (Assran et al., 2025): predicts hidden parts of a film in the space of features, not pixels. The second stage adds robot actions to the predictor; the arm then plans by searching for actions whose predicted features come close to those of a goal picture. The authors tested picking and placing in rooms that were not in the training.

LINK: this is a world model, topic D3.8.

A SIMPLE USE OF TIME in imitation: give the network several past pictures. It costs tokens, and there is a trap: the network may copy its own last movement instead of looking (causal confusion, D2). Many VLAs therefore see one moment only, and then they cannot know how fast a thing moves.`,
  );
  D.card(s, 5.7, 1.4, 7.03, 1.25);
  D.eq(s, 'D3_part1_eq_g8_tcn', 5.85, 1.4, { fs: 20, w: 6.73, h: 1.25 });
  {
    const c = (t, u, x, y, col) => box(s, t, u, x, y, 2.6, 0.95, col, { fs: 17, fs2: 14 });
    c('camera 1, now', 'anchor', 5.7, 3.45, X.S);
    c('camera 2, now', 'pull together', 10.13, 2.95, X.S);
    c('camera 1, later', 'push apart', 10.13, 4.15, X.A);
    D.line(s, 8.4, 3.75, 10.05, 3.42, { w: 3, color: X.S });
    D.line(s, 8.4, 4.1, 10.05, 4.6, { w: 3, color: X.A, dash: 'dash' });
  }
  keyCard(s, 'A model that sees one picture only cannot know how fast a thing moves.', 5.7, 5.4, 7.03, 0.8, 17);
  src(s, cites('sermanet2018', 'assran2025'), 5.7, 6.4, 7.03);

  // ──────────────── G9
  s = D.deep(
    'D3.G9',
    'Text left',
    'LoRA: a correction of low rank',
    [
      'This item explains how LoRA works, how much memory it saves and what helps against forgetting.',
      'A layer of the network is a matrix //W//. Fine-tuning adds a correction. LoRA writes it as the product of two narrow matrices, //A// (4,096 × 32) and //B// (32 × 4,096).',
      'Only //A// and //B// learn: 262,144 instead of 16.8 million numbers.',
      'At the start //B// is zero, so nothing changes. After the training the product can be added to //W//. The network is then as fast as before.',
    ],
    `LoRA
The width 32 is called the rank r. A product of rank r can change the output only in r directions.

THE SCALE: in most programs the product is multiplied by alpha / r. If you change r, check alpha.

WHERE? In every layer or only in the attention matrices. OpenVLA: r = 32 in all linear layers, 1.4% of the parameters, about as good as training everything, 10 to 15 hours on one A100. Training only the last layer, or freezing the eyes, was clearly worse there.

WHEN IT IS NOT ENOUGH: a new kind of camera, a completely new action space. Then more has to learn: at least the new inputs and outputs fully, the rest with LoRA.

SEVERAL TASKS: one can keep one small pair of matrices per task, some megabytes each, and load the right one.`,
  );
  formula(s, 'D3_part1_eq_lora', ['Large matrix, fixed.', 'Small correction, learned'], 5.7, 1.4, 7.03, 1.15, { fs: 28, split: 4.0, size: 16 });
  formula(s, 'D3_part1_eq_loran', ['Share of the numbers', 'that learn'], 5.7, 2.75, 7.03, 1.35, { fs: 23, split: 4.4, size: 16 });
  D.table(
    s,
    [
      ['Rank', 'Numbers that learn', 'Share'],
      ['8', '65,536', '0.4%'],
      ['32', '262,144', '1.6%'],
      ['128', '1,048,576', '6.3%'],
    ],
    { x: 5.7, y: 4.35, w: 7.03, colW: [1.6, 3.2, 2.23], fs: 17, rowH: [0.46, 0.48, 0.48, 0.48] },
  );
  src(s, cites('hu2022', 'kim2025openvla'), 5.7, 6.45, 7.03);

  s = D.deep(
    'D3.G9',
    'Text left',
    'Why training needs so much memory',
    [
      'For every parameter that learns, the usual method keeps the number itself, its derivative, and two running means.',
      'For 7 billion parameters this is 7 × (2 + 2 + 8) = **84 GB**, before any picture is stored.',
      'With LoRA the large part needs only its 2 bytes. The four numbers are kept for 1.4% of the parameters.',
      'Pictures and intermediate results come on top. They grow with the number of examples that are processed together.',
    ],
    `MEMORY OF THE TRAINING (own calculation)
Parameters with 2 bytes, derivatives with 2 bytes, two running means of the optimiser Adam with 4 bytes each: 12 bytes per parameter. 7 x 12 = 84 GB. Many programs keep a further copy of the parameters with 4 bytes: 112 GB.

LoRA: 7 x 2 = 14 GB fixed, plus 0.014 x 7 x 12 = 1.2 GB. Together about 15 GB, plus intermediate results.

THE PROJECT OPENPI gives for models with 3.3 billion parameters: more than 22.5 GB for LoRA and more than 70 GB for everything.

WAYS TO SAVE MORE: numbers with 4 bits for the fixed part, recompute intermediate results instead of storing them, fewer examples at a time and several rounds before each change.

FOR THE ROBOT the memory of training does not matter. Train on a rented computer, run on the small one.`,
  );
  bar(s, ['Run it', 'Train with LoRA', 'Train everything'], [['GB', [14, 15, 84], 't']], 5.7, 1.35, 7.03, 3.5, {
    dir: 'bar',
    cols: ['5B51B8'],
    hi: 102,
    f: '0" GB"',
    cf: 17,
    df: 20,
    gap: 40,
    title: '7 billion parameters, without pictures and intermediate results',
    alt: 'Bar chart: 14 gigabytes to run, 15 to train with LoRA, 84 to train everything',
  });
  D.table(
    s,
    [
      ['Kept for each learning parameter', 'Bytes'],
      ['the number and its derivative', '2 + 2'],
      ['two running means (Adam)', '4 + 4'],
    ],
    { x: 5.7, y: 5.0, w: 7.03, colW: [5.0, 2.03], fs: 16, rowH: [0.42, 0.44, 0.44] },
  );
  src(s, 'Own calculation, rule of thumb', 5.7, 6.5, 7.03);

  s = D.deep(
    'D3.G9',
    'Text left',
    'Four remedies against forgetting',
    [
      '**Rehearsal:** old examples in every step. One needs the old data.',
      '**Fewer learning parameters:** LoRA, or only the output. It limits the damage and the learning.',
      '**A brake:** parameters that were important for old tasks may change less (EWC, formula).',
      '**Pull back:** average the old and the new parameters at the end.',
      'In our toy rehearsal kept 98% on the old robots and lost 2 points on the new one, compared with “only the output”.',
    ],
    `REMEDIES
EWC, elastic weight consolidation (Kirkpatrick et al., 2017): theta_i old is the parameter before, F_i says how much the old task depends on it (Fisher information, estimated from squared derivatives), lambda sets the strength of the brake.

THE TOY, 12 trainings, new and old robots in percent:
all parameters ${toy('all_new')} / ${toy('all_old')}, only the output ${toy('head_new')} / ${toy('head_old')}, rehearsal ${toy('mixed_new')} / ${toy('mixed_old')}.
The spread for "all parameters" on the old robots is large: ${toyR('all_old')}.

"ONLY THE OUTPUT" keeps the old robots by construction, because each robot has its own output there.

FOR A VLA the question is which old abilities you need. Make a small test set for them before you start: 20 questions about pictures, 20 trials with unusual objects. Repeat the test after the training. Without such a test one notices the loss by chance.

D5 (learning at work) comes back to this.`,
  );
  formula(s, 'D3_part1_eq_g9_ewc', ['New error', 'plus a brake'], 5.7, 1.35, 7.03, 1.3, { fs: 20, split: 5.3, size: 16 });
  bar(
    s,
    ['All parameters', 'Only the output', 'Rehearsal'],
    [
      ['new robot', ['all_new', 'head_new', 'mixed_new'].map(toy), 's'],
      ['old robots', ['all_old', 'head_old', 'mixed_old'].map(toy), 't'],
    ],
    5.7,
    2.8,
    7.03,
    3.45,
    { hi: 116, f: '0', cf: 15, df: 16, title: 'Toy robots: successful trials in percent', alt: `Bar chart: all parameters ${toy('all_new')} and ${toy('all_old')} percent, only the output ${toy('head_new')} and ${toy('head_old')}, rehearsal ${toy('mixed_new')} and ${toy('mixed_old')}` },
  );
  src(s, `Own simulation, 12 trainings. Brake: ${cites('kirkpatrick2017')}`, 5.7, 6.45, 7.03);

  // ──────────────── G10
  s = D.deep(
    'D3.G10',
    'Text left',
    'A claim, word by word: the task horizon',
    [
      'This item practises careful reading with a claim of December 2026.',
      'Physical Intelligence compares its models by the **length of a task** at which the robot reaches half of the progress. The length is the time of an expert who steers the same robot.',
      'A news page quotes from the report: 8 s for π0.5, 39 s for π0.7, 6 min 53 s for π1.',
      'It does **not** say that π1 finishes tasks of seven minutes. On average it gets half of the way.',
    ],
    `THE CLAIM (π1, 16 December 2026)
Source: a news page (Unite.AI) that quotes the technical report. The values 8 s, 39 s and 6 min 53 s = 413 s are quoted from there. We could not open the page of the company with our program. The report is linked at pi.website (Figure 7 shows the curve). Read it before you cite the numbers.

WHAT THE WORDS MEAN
- "Progress": the share of the necessary steps that were done. Who defined the steps?
- "50%": a curve was fitted to the results of several hundred instructions, and it crosses one half there. The spread around the curve can be large.
- "Expert": the time of a person who steers the same robot, not the time of a hand.
- The same report says that the most elaborate demonstrations needed training for the special task.

A GOOD SIDE of this measure: it is a scale. A success rate alone says nothing if the tasks are easy.

THE SAME IDEA is used for language models: the length of a programming task that a model solves in half of the cases.`,
  );
  bar(s, ['π0.5  (April 2025)', 'π0.7  (April 2026)', 'π1  (December 2026)'], [['Seconds', [8, 39, 413], 'a']], 5.7, 1.35, 7.03, 3.0, {
    dir: 'bar',
    log: true,
    lo: 1,
    hi: 3000,
    f: '#,##0" s"',
    cf: 15,
    df: 18,
    gap: 45,
    title: 'Length of a task at half progress (each step ×10)',
    alt: 'Bar chart with logarithmic scale: 8, 39 and 413 seconds',
  });
  rows(
    s,
    [
      ['Who counted?', 'the company itself', X.A],
      ['Which tasks?', 'its own choice', X.T],
      ['Half of what?', 'of the steps, not of the trials', X.S],
      ['Extra training?', 'yes, for the longest demonstrations', X.INK],
    ],
    5.7,
    4.5,
    7.03,
    0.4,
    0.07,
    2.1,
    { f1: 15.5, f2: 15.5 },
  );
  src(s, `Claims of the company, quoted by ${cites('uniteai2026')}`, 5.7, 6.5, 7.03);

  s = D.deep(
    'D3.G10',
    'Title only',
    'Licences along the chain',
    null,
    `LICENCES ALONG THE CHAIN (read on 26 December 2026)
A robot model is built on other models. Every one of them has its own licence, and a later one cannot give more rights than the earlier ones allow.

OPENVLA: code MIT. The page of the project says that the weights are derived from Llama 2 and are subject to its licence. This is a licence of Meta with conditions, among others for very large companies.

π0: openpi is Apache 2.0. The weights are built on PaliGemma, for which the Gemma terms hold, with a list of forbidden uses that has to be passed on.

SmolVLA: built on SmolVLM2, Apache 2.0 as well.

GR00T N1.7: code Apache 2.0, weights NVIDIA Open Model License, which allows commercial use under conditions.

THE RECORDINGS have licences, too. Open X-Embodiment: CC BY 4.0 for the material of the project; the single data sets come from many laboratories.

This is no legal advice. For a product ask somebody who knows the law, and keep a list like this one from the first day.`,
  );
  D.table(
    s,
    [
      ['Model', 'Built on', 'Code', 'Weights'],
      ['**OpenVLA**', 'Llama 2, SigLIP, DINOv2', 'MIT', 'Llama 2 licence of Meta'],
      ['**π0, π0.5**', 'PaliGemma (Gemma, SigLIP)', 'Apache 2.0', 'the Gemma terms hold, too'],
      ['**SmolVLA**', 'SmolVLM2', 'Apache 2.0', 'Apache 2.0'],
      ['**GR00T N1.7**', 'Cosmos-Reason2', 'Apache 2.0', 'NVIDIA Open Model License'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.4, 3.9, 2.0, 3.83], fs: 18, rowH: [0.52, 0.75, 0.75, 0.75, 0.75] },
  );
  keyCard(s, 'A model cannot give you more rights than the models inside it. Note the licence of every link, with the date on which you read it.', 0.6, 5.3, 12.13, 0.95, 18);
  src(s, cites('openvla_code', 'openpi', 'gemma_terms', 'shukor2025', 'groot_code'));

  await D.save(path.join(__dirname, '../decks/D3_1_From_Words_to_Actions.pptx'));
})();
