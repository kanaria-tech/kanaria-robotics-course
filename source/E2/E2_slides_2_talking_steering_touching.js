// E2.3 (speech, gestures, language), E2.4 (steering together), E2.5 (robots that touch us)
module.exports = async (H, { N, C, M }) => {
  const { D, pres, X, A, G, S, tb, W, src, cap, opener, fig, pic, bars, steps, formula, cites, box, big, rows, lines, DAMB } = H;
  let s;
  // ════════════════ E2.3
  D.section('E2.3 Speech, gestures, language', 'E2.3');
  s = opener(
    'E2.3',
    'That red one, please',
    ['How well does a robot hear?', 'When is it its turn to speak?', 'What if somebody does not hear?'],
    '30 minutes',
    `TOPIC E2.3 (1 min)
A person points at a shelf and says "that red one, please". Ask: "What must the robot do between this sentence and the right book?" Collect on the board: hear the words, see the finger, find the shelf, find the red books, choose one, or ask.

Speech is comfortable for many people, and it leaves out others. The last two slides of this topic turn that round.`,
  );
  await D.fit(s, G + 'E2_slide24_topic3_opener.gif', 5.5, 1.0, 7.25, 5.5, 'A person points at a book in a shelf and speaks to the cart');

  s = D.slide(
    'Title only',
    'How many words were wrong?',
    null,
    `WORD ERROR RATE (2 min)
Let the class find the three mistakes before you point at them.

said:        please bring THE red BOOK to my office
understood:  please bring red COOK to my OWN office

One word is missing (the), one is wrong (cook), one is extra (own). Three mistakes, eight words were said: 3/8 = 37.5%.

THE NAME: word error rate, WER. It is the usual number for programs that turn speech into text. It can be larger than 100%, if the program invents many words.

LOOK AT THE THREE MISTAKES AGAIN: "the" is missing, and nothing happens. "own" is extra, and nothing happens. "cook" instead of "book" sends the cart to the kitchen shelf. All three count the same in the number. That is the reason for the next slide.

FOR WHOM IS IT 5%? The error rate of a product depends on the speaker. In a study of 2020, five commercial systems made on average 35% errors for Black speakers and 19% for white speakers in recordings from the United States (Koenecke et al.). Dialects, accents, age and speech that is affected by an illness have the same problem. Ask for the number for YOUR users.`,
  );
  {
    const said = ['please', 'bring', 'the', 'red', 'book', 'to', 'my', '', 'office'],
      got = ['please', 'bring', '', 'red', 'cook', 'to', 'my', 'own', 'office'],
      kind = { 2: ['missing', 'B03A2E'], 4: ['wrong', 'B03A2E'], 7: ['extra', 'B03A2E'] };
    [['said', said, X.S, 1.5], ['understood', got, X.T, 2.55]].forEach(([l, ws, c, y]) => {
      D.txt(s, l, { x: 0.6, y, w: 1.6, h: 0.75, fontSize: 17, bold: true, color: c, valign: 'middle' });
      ws.forEach((q, i) => {
        const x = 2.2 + i * 1.17;
        s.addText(q || '–', { shape: S.roundRect, rectRadius: 0.07, x, y, w: 1.07, h: 0.75, fill: { color: q ? (kind[i] ? 'FCE9E4' : X.LT) : X.W }, line: q ? { type: 'none' } : { color: 'AEB9C2', width: 1.25, dashType: 'dash' }, color: kind[i] ? 'B03A2E' : X.INK, bold: !!kind[i], fontSize: 17, align: 'center', valign: 'middle', margin: 0, objectName: q || 'no word' });
      });
    });
    Object.entries(kind).forEach(([i, [t, c]]) => D.txt(s, t, { x: 2.2 + i * 1.17 - 0.1, y: 3.34, w: 1.27, h: 0.35, fontSize: 16, bold: true, color: c, align: 'center' }));
  }
  D.txt(s, ['Programs turn speech into text. To test one, count three kinds of mistakes: a word is **missing**, **wrong**, or **extra**. Divide by the number of words that were said.', 'The result is the **word error rate**. Here it is 3 of 8 words, 37.5%.'], { x: 0.6, y: 3.95, w: 7.3, h: 1.75, fontSize: 18, paraSpaceAfter: 9 });
  D.card(s, 8.2, 3.95, 4.53, 1.75);
  D.txt(s, ['**Which of the three mistakes matters?**', 'Two are harmless. One sends the cart to the kitchen shelf. The number counts them alike.'], { x: 8.42, y: 3.95, w: 4.1, h: 1.75, fontSize: 17, valign: 'middle', paraSpaceAfter: 5 });
  D.txt(s, 'The rate depends on the speaker. Five commercial programs made 35% errors for Black and 19% for white speakers in a study from the United States (2020).', { x: 0.6, y: 5.85, w: 12.13, h: 0.65, fontSize: 17 });
  src(s, `Source: ${cites('koenecke2020')}`, 0.6, 6.55);
  D.deeper(s, 'E2.G6', 'Counting errors');

  s = D.slide(
    'Title only',
    'Count right actions as well as right words',
    null,
    `A CHAIN OF STEPS (2 min)
A robot that listens has a chain of steps, and each one can fail. If one step fails, the wrong book comes. So multiply.

0.98 × 0.95 × 0.92 × 0.96 × 0.95 = 0.78. About one request in five goes wrong, although every step looks excellent.

THE NUMBERS ARE EXAMPLES. Measure your own. The calculation also assumes that the steps fail independently of each other. In reality noise makes hearing worse and understanding worse at the same time.

WHAT TO MEASURE: the share of requests with the right action, and what happens in the other cases. A wrong book is annoying. A question back costs 5 seconds. "I did not understand" three times in a row makes people go to the shelf themselves.

A CHAIN CAN BE SHORTER: a screen with four pictures of books needs no microphone, no speech recognition, no language model.

QUESTION: "Improve one step to 100%. Which one?" Finding the right book (0.92): the product rises to 0.85.`,
  );
  {
    const q = [['hear that somebody speaks', '98%', X.S], ['turn speech into words', '95%', X.S], ['find what is meant', '92%', X.T], ['find the book in the shelf', '96%', X.S], ['bring it', '95%', X.A]];
    q.forEach((r, i) => {
      const x = 0.6 + i * 2.48;
      D.card(s, x, 1.45, 2.2, 1.75);
      D.txt(s, r[1], { x, y: 1.58, w: 2.2, h: 0.65, fontSize: 32, bold: true, color: r[2], align: 'center', valign: 'middle' });
      D.txt(s, r[0], { x: x + 0.12, y: 2.25, w: 1.96, h: 0.85, fontSize: 16, align: 'center' });
      if (i < 4) D.txt(s, '×', { x: x + 2.2, y: 1.95, w: 0.28, h: 0.5, fontSize: 22, bold: true, align: 'center', valign: 'middle' });
    });
  }
  D.card(s, 0.6, 3.5, 12.13, 1.0, { fill: X.DK });
  D.txt(s, '0.98 × 0.95 × 0.92 × 0.96 × 0.95 = **78%**. About one request in five goes wrong.', { x: 0.6, y: 3.5, w: 12.13, h: 1.0, fontSize: 24, color: X.W, align: 'center', valign: 'middle' });
  D.txt(s, ['Every step looks good, and the whole chain does not. The numbers are examples: measure your own.', 'So report two rates: how many words were right, and how often the robot did the right thing. **The second one is what people notice.**'], { x: 0.6, y: 4.8, w: 12.13, h: 1.5, fontSize: 19, paraSpaceAfter: 9 });

  s = D.slide(
    'Text left',
    'The robot cannot hear you from the kitchen',
    [
      'A voice becomes weaker with distance. Each time the distance doubles, it loses 6 decibels.',
      'The noise in the room stays the same: other people, the fan of the robot itself.',
      'In our example a voice has 60 decibels at 1 metre. A noisy library café has 55. Beyond 1.8 metres the noise is louder than the voice.',
      'People move closer or speak louder. A robot can **drive closer**, use several microphones, or offer a button.',
    ],
    `HEARING AT A DISTANCE (3 min)
DECIBEL is a scale that works with factors. Here it measures the sound that arrives at the microphone (sound pressure level). 10 decibels more means ten times the intensity. Minus 6 means a quarter of the intensity. The voice itself does not change: the same sound is spread over a larger area.

READ THE CHART: it shows the sound pressure level. (LOUDNESS is something else: how strong a sound seems to a person.) The falling curve is the voice: 60 dB at 1 m, 54 at 2 m, 48 at 4 m, 42 at 8 m. The straight line is the noise. Where they cross, voice and noise are equally strong, at 1.8 m.

OUR ASSUMPTIONS: 60 dB at 1 metre for a normal voice, no echo, one constant noise of 55 dB. In a real room the echo makes it a little louder far away and much harder to understand.

WHAT HELPS
1. Distance. Coming from 4 m to 1 m wins 12 dB, free of charge for a robot with wheels.
2. Several microphones that listen in one direction. Eight of them win 9 dB in a simple model (E2.G7). Sixteen would win 12 dB, as much as coming from 4 m to 1 m.
3. Another channel: a button, a phone, a raised hand.

QUESTION: "What is the level at 4 metres?" 48 dB.`,
  );
  lines(s, N.snr.r.map((v) => +v.toFixed(2)), [['voice', N.snr.level, 's'], ['noise in the room', N.snr.r.map(() => 55), 'a']], 5.7, 1.3, 7.03, 4.4, { title: 'Sound pressure level (dB)', xt: 'Distance to the person (m)', xu: 1, xf: '0', x0: 0, x1: 8, lo: 35, hi: 70, unit: 5, alt: 'The voice falls from 60 decibels at 1 metre to 42 at 8 metres; the noise stays at 55. The lines cross at 1.8 metres' });
  D.card(s, 5.7, 5.75, 7.03, 0.68);
  D.txt(s, 'Eight microphones win 9 dB. Going from 4 m to 1 m: **12 dB**.', { x: 5.95, y: 5.75, w: 6.55, h: 0.68, fontSize: 18, valign: 'middle' });
  src(s, 'Own calculation with example values, without echo', 5.7, 6.5, 7.03);
  D.deeper(s, 'E2.G7', 'Hearing at a distance');

  s = D.slide(
    'Text left',
    'When is it my turn?',
    [
      'A person says: “Please bring the … red book to my office.” In the middle is a pause of 0.65 seconds.',
      'If the robot answers after 0.4 seconds of silence, it interrupts. If it waits 2 seconds, people think that it did not hear them.',
      'People are fast. In ten languages, answers to yes-or-no questions came **0.2 seconds** after the question on average.',
      'So people do not wait for silence. They hear the end of the sentence coming.',
    ],
    `TURNS (2 min)
THE ANIMATION: the same sentence, three robots. 0.4 s: it speaks into the pause. 1.0 s: it works here. 2.0 s: safe and slow.

THE STUDY: Stivers and colleagues (2009) measured conversations in ten languages, from Danish to a language of Papua New Guinea, and looked at answers to yes-or-no questions. Mean over all: 208 milliseconds after the end of the question. The most frequent value was 0. The medians of the languages lie between 0 and 300 ms, the means between 7 ms (Japanese) and 469 ms (Danish).

WHAT YOU MAY SAY: in these conversations people answer within a few tenths of a second, in all ten languages. What you may not say: "Danish people think slowly". Conversations at home and other kinds of questions differ.

WHY SO FAST? To speak a word takes the brain longer than 0.2 s, so listeners must prepare their answer before the other person has finished.

A robot that only waits for silence can never be as fast. New voice models listen all the time and decide themselves; the next slide has their numbers.`,
  );
  await pic(s, G + 'E2_slide27_topic3_turn.gif', 'A sentence with a pause of 0.65 seconds. A robot that waits 0.4 seconds interrupts, 1 second fits, 2 seconds is slow', { cap: 'Own example. Violet: the person. Below: three robots.', src: `Answers in ten languages: ${cites('stivers2009')}` });

  s = D.slide(
    'Title only',
    'Answer in three steps, so that silence is short',
    null,
    `THREE STEPS (2 min)
A robot needs time to think. People accept that, if they know that it has heard them.

STEP 1, a light or a small movement towards the person, within 0.2 s: "I heard you." No understanding needed.
STEP 2, a short word after about 1 second: "The red book. One moment." It repeats what was understood, so the person can correct it.
STEP 3, the action.

THE TIMES ON THE SLIDE ARE OUR DESIGN, not a standard.

HOW FAST ARE VOICE MODELS? (state of December 2026) Two numbers for GPT-Live-1, from two sources with different methods:
- July 2026: about 1.1 s to the first sound in the phone app, measured by Agora, a company that sells voice infrastructure. One phone, one place, 30 trials.
- 10 September 2026: 0.798 s in the programming interface, in a chart by OpenAI, the maker.
Such numbers grow old within months, so always write the date and who says it. Both depend on the network.

FOR A ROBOT: the first step must not depend on the network. A light that is switched on by the robot itself also works when the internet is slow.

DEAF PEOPLE see step 1 and step 3. For step 2 show the words on the screen.`,
  );
  steps(
    s,
    [
      ['at once: a light', '“I heard you.” The robot turns a little towards the person. This step needs no understanding.', X.S],
      ['after 1 second: words', '“The red book. One moment.” The robot repeats what it understood, aloud and on the screen.', X.T],
      ['then: the movement', 'The cart starts, and its arrow points to the shelf.', X.A],
    ],
    0.6, 1.4, 12.13, 2.75, 0.25, { f1: 18, f2: 18 },
  );
  D.txt(s, 'The second step also catches mistakes: “The blue book?” “No!”', { x: 0.6, y: 4.4, w: 12.13, h: 0.4, fontSize: 19 });
  D.table(
    s,
    [
      ['How fast do voice models answer?', 'Time to the first sound', 'Who says it'],
      ['GPT-Live-1 in the phone app, July 2026', 'about 1.1 s', 'Agora, a seller of voice services'],
      ['GPT-Live-1 for programmers, September 2026', '0.8 s', 'OpenAI, the maker'],
    ],
    { x: 0.6, y: 4.95, w: 12.13, colW: [5.2, 2.93, 4.0], fs: 16, rowH: [0.42, 0.45, 0.45] },
  );
  src(s, `Sources: ${cites('agora2026', 'openai2026gptliveapi')}. State: December 2026`, 0.6, 6.45);

  s = D.slide(
    'Title only',
    '“That one!” But which one?',
    null,
    `POINTING (2 min)
CLASS EXPERIMENT: one person points at a book or a poster 3 metres away, without words. Three others write down which one. Compare.

CALCULATE: if the direction of the arm is wrong by 8 degrees, the place on a shelf 3 metres away is wrong by 3 m × tan(8°) = 42 cm. In 42 cm there is room for a dozen books. The 8 degrees are an example value.

WHERE DOES THE LINE BEGIN? People often point along the line from the eye over the fingertip. A program that extends the forearm finds another place.

WORDS ALONE: "the red one": there are three red books.

SOME PEOPLE point with the chin, with the eyes, with a head pointer, or with words only. A robot that knows only the stretched arm misses them.

ASK before the next slide: "Neither hint is enough. How can two weak hints together give the answer?"`,
  );
  {
    // fan of pointing directions, seen from above
    s.addShape(S.rect, { x: 7.9, y: 1.5, w: 0.75, h: 4.3, fill: { color: 'B98B5E' }, line: { type: 'none' }, objectName: 'Shelf' });
    const cols = ['D93B2B', '2E70DB', 'D93B2B', '2E9E5B', 'F2A93B', 'D93B2B', '2E70DB'];
    cols.forEach((c, i) => s.addShape(S.roundRect, { x: 7.98, y: 1.62 + i * 0.59, w: 0.58, h: 0.5, rectRadius: 0.04, fill: { color: c }, line: { type: 'none' }, objectName: 'Book ' + (i + 1) }));
    D.dot(s, 1.0, 3.35, 0.7, X.T, '');
    D.line(s, 1.7, 3.7, 7.85, 2.84, { color: 'AEB9C2', w: 2, dash: 'dash' });
    D.line(s, 1.7, 3.7, 7.85, 4.56, { color: 'AEB9C2', w: 2, dash: 'dash' });
    D.line(s, 1.7, 3.7, 7.85, 3.7, { color: X.S, w: 4, arrow: true });
    D.txt(s, 'the finger', { x: 5.9, y: 3.3, w: 1.6, h: 0.36, fontSize: 17, bold: true, color: X.S });
    D.txt(s, '8° too far left', { x: 3.1, y: 2.65, w: 2, h: 0.36, fontSize: 16, color: X.G });
    D.txt(s, '8° too far right', { x: 3.1, y: 4.4, w: 2, h: 0.36, fontSize: 16, color: X.G });
    D.line(s, 1.7, 5.35, 7.85, 5.35, { both: true, arrow: true, w: 2, color: X.INK });
    D.txt(s, '3 metres', { x: 3.9, y: 5.42, w: 1.8, h: 0.36, fontSize: 17, bold: true, align: 'center' });
  }
  D.txt(s, ['An arm that points 8 degrees wrong misses by **42 cm** at a distance of 3 metres.', 'That is a dozen books.', '“The red one” does not help enough either: there are three red ones.', 'Neither the finger nor the words can decide it alone.'], { x: 9.1, y: 1.5, w: 3.63, h: 3.6, fontSize: 18, paraSpaceAfter: 11 });
  D.card(s, 9.1, 5.0, 3.63, 1.1, { fill: X.DK });
  D.txt(s, 'What would you do with two weak hints?', { x: 9.3, y: 5.0, w: 3.25, h: 1.1, fontSize: 18, color: X.W, valign: 'middle' });
  src(s, 'Own example, seen from above. 3 m × tan 8° = 0.42 m', 0.6, 6.45);

  s = D.slide(
    'Text left',
    'Two weak hints make a strong one',
    [
      'Give every book a number for each hint: how well does it fit the finger, how well does it fit the words?',
      'Then **multiply** the two numbers of each book, and scale the results so that they add up to 100%.',
      'Finger alone: 47% for the best book. Words alone: 31%. Both together: **93%**.',
      'You know this rule from lecture C3: it is **Bayes**, with two sensors. It holds if every book was equally probable before, and if finger and words make their mistakes independently.',
    ],
    `MULTIPLY (2 min)
THE NUMBERS, book 1 to 7:
finger 0, 3.6, 47.1, 42.2, 6.6, 0.5, 0 percent
words 31, 1.7, 31, 1.7, 1.7, 31, 1.7 percent (three red books; a little for the others, because the word may have been misheard)
product, scaled to 100%: book 3 gets 93%, book 4 gets 5%.

WHY MULTIPLY? A book must fit both hints. The multiplication is right under two conditions. FIRST, before the hints all books were equally probable. If one book is wanted much more often, multiply by a third number, how often it is wanted (the prior of C3). SECOND, for a given book the two hints make their mistakes independently. A person who is confused about the shelf may point wrong and speak wrong together, and then 93% is too much.
THE SCALING for book 3: 0.471 × 0.31 = 0.146. The sum over all seven books is 0.156. 0.146/0.156 = 93%.
A zero in one hint removes a book for ever, so never write an exact zero for "impossible".

IN THE LANGUAGE OF C3: finger and words are two sensors that measure the same thing, the wanted book.

A vision-language model does something similar inside (D3). The advantage of the simple version: you can look at the numbers, and the robot knows how sure it is. That we need on the next slide.`,
  );
  await pic(s, G + 'E2_slide28_topic3_point.gif', 'A person points at a shelf with seven books and says that red one. Bars for finger, words and both together: 47, 31 and 93 percent', { cap: 'Own example with invented numbers.' });

  s = D.slide(
    'Text left',
    'Ask, or guess?',
    [
      'Bringing the wrong book costs 60 seconds. A question costs 5 seconds.',
      'If the robot is sure to 93%, a guess costs 7% of 60 seconds on average: about 4 seconds. That is less than a question. **Guess.**',
      'If it is sure to 60%, a guess costs 24 seconds on average. **Ask.**',
      'The border is at 92%. The worse the mistake, the higher the border.',
    ],
    `ASK OR GUESS (2 min)
THE RULE: compare (1 − p) × cost of a mistake with the cost of a question. p is how sure the robot is.
Border: p = 1 − 5/60 = 0.917.

CHANGE THE NUMBERS with the class: a wrong medicine instead of a wrong book. Then the cost of a mistake is huge, and the robot always asks. A robot that pours tea into one of two equal cups: never ask.

BEHIND THE RULE
1. The robot must know how sure it is. A language model that says "I am 95% sure" is often wrong about that (C6.6 and D3). Ren and colleagues (2023) turned the answers of a language model into a small set of possible answers with a guarantee: if more than one is left, the robot asks. E2.G8 has the calculation.
2. Questions also annoy. Ten questions in a row cost more than ten times 5 seconds.
3. A good question has few answers: "The one on the left or on the right?"

CHECK YOURSELF has the same calculation with 4 and 40 seconds.`,
  );
  lines(s, N.ask.p.map((v) => +(v * 100).toFixed(0)), [['guess: average loss', N.ask.guess, 'a'], ['ask: always 5 s', N.ask.p.map(() => 5), 's']], 5.7, 1.3, 7.03, 4.3, { title: 'Lost time in seconds', xt: 'How sure is the robot? (%)', xu: 10, xf: '0', x0: 50, x1: 100, lo: 0, hi: 30, unit: 5, alt: 'The average loss of a guess falls from 30 seconds at 50 percent to 0 at 100 percent and crosses the 5 seconds of a question at 92 percent' });
  D.card(s, 5.7, 5.68, 7.03, 0.75);
  D.txt(s, 'Ask when the question is cheaper than the expected mistake.', { x: 5.95, y: 5.68, w: 6.55, h: 0.75, fontSize: 18, bold: true, valign: 'middle' });
  src(s, 'Own example', 5.7, 6.5, 7.03);
  D.deeper(s, 'E2.G8', 'Asking with a guarantee');

  s = D.slide(
    'Title only',
    'What a good question sounds like',
    null,
    `THREE KINDS OF BEHAVIOUR (2 min)
Act, act and say it, ask. The middle one is used too rarely: the robot does what is most probable and says it aloud, so that the person can stop it.

A GOOD QUESTION
- shows what was understood: "A red book"
- has two or three possible answers
- can be answered with a word, a finger, a nod or a button

BAD: "I did not understand. Please repeat." It gives no new information, and the person says the same sentence louder.

AFTER THE SECOND MISUNDERSTANDING change the channel: show pictures on the screen, or call a person. C6.7 has a slide on how a robot asks a person for help, with the same rule: say what you need in one sentence.

EXERCISE (one minute): "Bring me the thing for the wall." Write a good question. Possible answer: "For hanging a picture: the hammer or the tape?"`,
  );
  D.table(
    s,
    [
      ['How sure?', 'What the robot does', 'Example'],
      ['very sure', '**acts**', 'drives to the red book'],
      ['quite sure', '**acts and says it**, so that the person can stop it', '“I am bringing the red one on the left.”'],
      ['unsure', '**asks**, with two or three possible answers', '“The thick red one or the thin one?”'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 5.0, 4.93], fs: 18, rowH: [0.5, 0.75, 0.75, 0.75] },
  );
  D.card(s, 0.6, 4.5, 5.95, 1.6, { fill: 'FCE9E4' });
  D.txt(s, ['**Weak:** “I did not understand. Please repeat.”', 'The person says the same words again, louder.'], { x: 0.85, y: 4.5, w: 5.5, h: 1.6, fontSize: 18, valign: 'middle', paraSpaceAfter: 6 });
  D.card(s, 6.78, 4.5, 5.95, 1.6, { fill: 'E6F3EC' });
  D.txt(s, ['**Strong:** “A red book. This one, or this one?”', 'It shows what was understood. A word, a finger or a nod is enough as an answer.'], { x: 7.03, y: 4.5, w: 5.5, h: 1.6, fontSize: 18, valign: 'middle', paraSpaceAfter: 6 });

  s = D.slide(
    'Title only',
    'A voice makes promises',
    null,
    `PROMISES (2 min)
A robot that speaks like a person seems to understand like a person. People then ask things that it cannot do, and are disappointed, or trust it too much (E2.1).

THREE EXAMPLES OF PROMISES
- "I" and "I am sorry": sounds as if somebody feels something.
- A human face with moving eyes: "it sees me", although the camera is in the chest.
- Free conversation: "it can do everything that it can talk about". A language model can talk about surgery; the cart carries books.

LAW: in the European Union people must be told that they are dealing with an AI system, unless it is obvious (AI Act, article 50). E3 has the dates and the details.

THE NAME AND THE VOICE of a robot also carry pictures of roles: many assistants got a female voice and a serving role. A designer can choose otherwise. The students may discuss it; there is no single right answer.

ASK: "What should our cart say first?" A good first sentence says what it is and what it can do: "I am the book cart. I can bring books on this floor."`,
  );
  rows(
    s,
    [
      ['It says “I am sorry”', 'People expect that somebody feels sorry. A cart can say: “That was the wrong book. I am bringing the other one.”', X.T],
      ['It has eyes', 'People expect that it sees where they look. Let them follow the camera, or leave them out.', X.S],
      ['It talks about everything', 'People expect that it can also do everything. The cart only carries books.', X.A],
    ],
    0.6, 1.4, 12.13, 0.98, 0.15, 3.3, { f1: 19, f2: 18 },
  );
  D.card(s, 0.6, 5.0, 12.13, 1.25, { fill: X.DK });
  D.txt(s, 'A good first sentence: **“I am the book cart. I can bring books on this floor.”** It says what the machine is and can do.', { x: 0.9, y: 5.0, w: 11.5, h: 1.25, fontSize: 20, color: X.W, valign: 'middle' });
  src(s, 'European Union: people must be told that they talk to an AI system, unless it is obvious (AI Act, article 50). More in E3', 0.6, 6.4);

  s = D.slide(
    'Title only',
    'Three visitors, one cart: change the design',
    null,
    `DESIGN EXERCISE (5 min)
Three groups, one visitor each. Three minutes, then one minute per group. The next slide shows possible designs.

The task of the cart: a visitor orders a book, the cart brings it, the visitor takes it.

RULES FOR THE TALK
- The visitor is an expert for the own situation. Ask what works, and do not guess what somebody "cannot".
- The cart is the thing that has to change.
- Look at the whole way: finding the cart, ordering, waiting, meeting it in the corridor, taking the book.

THE CASE ON THE SLIDE. October 2019, Pittsburgh. A doctoral student who uses a power wheelchair reported that a delivery robot waited on the ramp of the kerb, the only place where a wheelchair can leave the street. The university paused the test of the robots on the same day. The company first apologised and spoke of a mistake in its map. After watching the video of the robot it withdrew the apology and said that the student had passed without stopping; the student answered that a change of the own way had been necessary. The map was corrected, and the test went on some days later. Whatever happened in those seconds, the design question remains: a robot must not wait where somebody else needs to pass.

A second report: Haben Girma, a deafblind advocate for disability rights, met such a robot in 2020. It stood still in front of her guide dog. The app of the robot did not work with her screen reader.

If somebody in the class has experience and wants to talk, give the floor. Never ask a person directly.`,
  );
  {
    const q = [
      [tb.TbWheelchair, 'uses a wheelchair', 'Where does the cart wait? How high is the book?', X.S],
      [tb.TbEarOff, 'is deaf', 'How does this visitor notice a cart from behind, or its question?', X.T],
      [tb.TbMessageOff, 'does not speak', 'How does this visitor order a book, say no, and stop the cart?', X.A],
    ];
    for (let i = 0; i < 3; i++) {
      const x = 0.6 + i * 4.13;
      D.card(s, x, 1.35, 3.87, 2.95);
      await D.icon(s, q[i][0], x + 0.25, 1.55, 0.8, q[i][3], q[i][1]);
      D.txt(s, ['A visitor', `**${q[i][1]}**`], { x: x + 1.25, y: 1.5, w: 2.5, h: 0.95, fontSize: 19, valign: 'middle' });
      D.txt(s, q[i][2], { x: x + 0.25, y: 2.65, w: 3.4, h: 1.5, fontSize: 18 });
    }
  }
  D.txt(s, '**Your task:** redesign the order, the meeting in the corridor and the handover. Change the cart and not the visitor.', { x: 0.6, y: 4.5, w: 12.13, h: 0.72, fontSize: 19 });
  D.card(s, 0.6, 5.35, 12.13, 1.02);
  D.txt(s, '**A case from 2019:** a student who uses a wheelchair reported that a delivery robot in Pittsburgh was waiting on the ramp that leads off the street. The university paused the test. The company described it differently.', { x: 0.85, y: 5.35, w: 11.65, h: 1.02, fontSize: 17, valign: 'middle' });
  src(s, `Sources: ${cites('wolfe2019', 'pittnews2019')}. Icons: Tabler Icons`, 0.6, 6.47);

  s = D.slide(
    'Title only',
    'More than one way to every function',
    null,
    `POSSIBLE DESIGNS (3 min)
Compare with the groups. The table is not complete, and the people concerned know better.

READ IT BY ROWS and find the pattern: the same cart offers several ways for ordering, for saying no and for taking the book. No visitor needs a special robot.

WHAT IS STILL MISSING? Ask the class. Two visitors who use a wheelchair do not have the same arms, and not every deaf visitor likes to read long texts. A cart that comes from behind stays a problem: light on the floor only helps a person who looks down. So our cart does not overtake closely. It waits until it is seen, or it takes another way.

WHO ELSE GAINS? A person with a suitcase uses the free ramp. Somebody in a loud café reads the screen. A tourist uses the pictures. Somebody with a cup in each hand uses the tray.

STOP is special. A stop word only works for people who speak. So the cart also has a large button that can be reached from a wheelchair, and it stops when it sees a raised hand.
THESE ARE WISHES, AND NO PROTECTION. A microphone or a camera can miss a word or a hand, and a program can hang. So nobody tests the cart by standing in its way with a raised hand. What protects people is a separate, tested safety function that stops the cart whether somebody asks for it or not (E3).

DESIGN FOR WHAT PEOPLE CAN DO: Wobbrock and colleagues (2011) call it ability-based design. Start from what a person can do, and let the machine adapt.

ASK PEOPLE EARLY. Han and colleagues (2024) planned sidewalk robots together with people with mobility disabilities, robot makers and others. Many problems were visible in the first conversation, long before a prototype.

LINK TO E2.6: a study with twelve students who all see, hear, speak and walk tells little about the visitors on this slide.`,
  );
  D.table(
    s,
    [
      ['', 'Uses a wheelchair', 'Is deaf', 'Does not speak'],
      ['Order', 'low screen, own phone', 'text on screen, own phone', 'pictures, own phone'],
      ['Meet in the corridor', 'ramps and doors stay free', 'cart waits until it is seen', 'as for everybody'],
      ['Say no, or ask it to stop', 'low button, raised hand', 'button, raised hand', 'button, card, raised hand'],
      ['Take the book', 'from gripper or tray', 'light and text say “ready”', 'take it or leave it'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 3.5, 3.1, 3.33], fs: 16.5, rowH: [0.46, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 0.6, 5.0, 12.13, 1.35);
  D.txt(s, ['The same cart offers several ways, and the visitor chooses. Plan it **together** with people who need it.', 'A raised hand is a wish that a program can miss. A separate safety function must stop the cart anyway (E3).'], { x: 0.88, y: 5.0, w: 11.6, h: 1.35, fontSize: 18, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `Ability-based design: ${cites('wobbrock2011')}. Planning together: ${cites('han2024')}`, 0.6, 6.47);

  // ════════════════ E2.4
  D.section('E2.4 Steering together', 'E2.4');
  s = opener(
    'E2.4',
    'Who has the wheel?',
    ['How can two steer at once?', 'What does the person want?', 'How many robots can one person help?'],
    '17 minutes',
    `TOPIC E2.4 (1 min)
Until now the robot drove and people were around it. Now a person steers too: from a wheelchair, with a joystick for an arm, or from an office two floors away.

Ask: "Where have you already steered together with a machine?" Lane assistant in a car, electric bicycle, autocorrection on the phone, a camera that holds the horizon.`,
  );
  await D.fit(s, G + 'E2_slide31_topic4_opener.gif', 5.5, 1.0, 7.25, 5.5, 'A person steers a robot arm with a small stick, and the robot helps');

  s = D.slide(
    'Title only',
    'Who does what? Five steps from hand to robot',
    null,
    `LEVELS (2 min)
Between "the person does everything" and "the robot does everything" are many steps. The five on the slide are ours, for teaching. A list by Parasuraman, Sheridan and Wickens (2000), much used in research, has ten.

TWO IDEAS FROM THAT PAPER
1. The level belongs to a task, and not to a robot. The cart may find its way alone (step 5) and still ask before it enters an office (step 3).
2. Seeing, understanding, deciding and acting can have different levels.

CHOOSE THE LEVEL BY ASKING: what happens if the robot is wrong, how much time does a person have to correct it, and does the person WANT to do it alone?

THE LAST QUESTION IS OFTEN FORGOTTEN. A study of 2020 (Bhattacharjee et al.) tried a robot that helps with eating, with ten people who cannot use their arms well. More automation was not clearly preferred. Doing it oneself has a value.

THE TRAP OF STEP 4: a person who only watches gets bored and reacts late. So the person who watches does not protect the people beside the robot. That is the job of a separate, tested safety function on the robot (E3).`,
  );
  {
    const L = [
      ['1', 'The person steers, the robot obeys', 'a toy car with a remote control', X.S],
      ['2', 'The robot corrects small mistakes', 'keeps the tray level, stops before the wall', X.S],
      ['3', 'Both steer', 'the person says where, the robot finds the way', X.T],
      ['4', 'The robot works, the person watches and can stop it', 'one helper for several carts', X.A],
      ['5', 'The robot works alone and calls when it is stuck', 'the library cart at night', X.A],
    ];
    L.forEach((r, i) => {
      const y = 1.35 + i * 0.86;
      D.card(s, 0.6, y, 12.13, 0.74);
      D.dot(s, 0.82, y + 0.12, 0.5, r[3], r[0], { fs: 18 });
      D.txt(s, r[1], { x: 1.6, y, w: 5.6, h: 0.74, fontSize: 18, bold: true, valign: 'middle' });
      D.txt(s, r[2], { x: 7.3, y, w: 5.3, h: 0.74, fontSize: 17, valign: 'middle' });
    });
  }
  D.txt(s, 'The step belongs to a **task**. One robot can drive alone (5) and still ask before it enters an office (3).', { x: 0.6, y: 5.8, w: 12.13, h: 0.4, fontSize: 18 });
  src(s, `Our own five steps. A much used list with ten: ${cites('parasuraman2000')}`, 0.6, 6.4);

  s = D.slide(
    'Text left',
    'Mix two wishes',
    [
      'An electric wheelchair drives through a door. The door is a little wider than the chair.',
      'We disturb the signal of the stick strongly, as a tremor of the hand or a rough floor can do. Alone, this signal hits the door frame in 8 of 10 runs.',
      'Now the computer adds its own proposal: “towards the middle of the door”. It counts 60%, the stick 40%.',
      'The chair hits the frame in 2 of the 10 runs shown. This mixture is called **shared control**.',
    ],
    `SHARED CONTROL (2 min)
FIRST SAY WHAT THE PICTURE IS: a simulation with an invented, strongly disturbed signal. Most people who drive a wheelchair pass doors every day without any help. The help is for a signal that is hard to give, for example with a tremor, and the person decides whether to use it. It stays a simulation in this course: nobody sits in a chair that is steered by a program of a student.

THE FORMULA: speed = 40% × stick + 60% × computer. The share of the computer, 60%, is often called alpha.

THE ANIMATION shows 10 runs. In 400 runs the share is 82% without help and 9% with 60% help. The next slide has the whole curve.

WHERE YOU MEET IT: lane assistant, camera stabiliser, robot arms on wheelchairs.

ASK: "What if the person does not want to go through the door, but wants to stop beside it?" Then the helper pushes the wrong way. That problem fills the next slides.`,
  );
  await pic(s, G + 'E2_slide33_topic4_blend.gif', 'A wheelchair drives to a door. Above only with the disturbed signal of the stick, below with 60 percent help of a computer', { cap: 'Own simulation with an invented, strongly disturbed signal.' });

  s = D.slide(
    'Text left',
    'How much help is good?',
    [
      'More help, fewer hits. At 80% the chair does not touch the frame any more.',
      'Now a pillar stands behind the door. The person sees it and steers around it. The computer does not know the pillar.',
      'Without help 37% of the chairs that came through the door touched the pillar. With 40% help it was 78%, with 60% **every one**.',
      'So the amount of help should depend on **how sure** the computer is about the wish of the person and about the world.',
    ],
    `HOW MUCH HELP? (2 min)
THE NUMBERS: 400 runs for each amount of help. Hits: 82% without help, 61% with 20%, 37% with 40%, 9% with 60%, none at 80% and 100%.

Read as advice "80% is best"? No. The chart only measures the door. It does not measure the things that the computer does not know.

THE PILLAR is a second calculation with the same disturbed signal: 400 runs for each amount of help, a pillar 1.7 m behind the door. The person wants to pass 0.8 m beside it, the computer drives straight on. Of the chairs that came through the door, these touched the pillar: 37% without help, 53% with 20%, 78% with 40%, all with 60% or more. The numbers belong to this pillar and this disturbance. What remains true: with full help the person has no influence any more.

THE SAME QUESTION in a car: how strongly may the lane assistant pull? Weak enough that a person can always win.

A HUMAN VALUE: control over one's own movement. Many people prefer to do a thing alone and a little worse. Ask before you help, in software as in life.`,
  );
  bars(s, C.blend.alpha.map((v) => Math.round(v * 100) + '%'), [['hits', C.blend.hits.map((v) => Math.round(v)), X.A]], 5.7, 1.3, 7.03, 4.15, { title: 'Runs in which the chair hits the door frame (%)', max: 100, unit: 25, xt: 'Share of the computer', alt: 'Bar chart: 82, 61, 37, 9, 0 and 0 percent of the runs hit the frame for 0, 20, 40, 60, 80 and 100 percent help' });
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, 'The chart counts the door. **It does not count what the person wanted.**', { x: 5.95, y: 5.6, w: 6.55, h: 0.8, fontSize: 18, valign: 'middle' });
  src(s, 'Own simulations, 400 runs per value', 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'What does the person want?',
    [
      'A person moves a gripper with a small stick. Three things lie on the table: a cup, a book, a phone.',
      'At first the robot does not know the goal. All three are possible, and it does not help.',
      'Each movement of the stick fits one goal better than the others. The bars change.',
      'After 2.8 of 5.3 seconds the robot is 90% sure. The surer it is, the more it helps.',
      'To conclude from the actions what somebody wants is called **intent inference**.',
    ],
    `READING A WISH (2 min)
INTENT INFERENCE uses the same rule as for the finger and the words: for each goal ask "how well does this movement fit?", multiply over time, scale to 100%. The robot of E2.1 that showed its goal early used the rule from the other side: there a person read the robot, here the robot reads the person.

NUMBERS: the phone passes 50% after 0.65 s, it passes 90% after 2.8 s, and the movement takes 5.3 s. The help grows to 70% and never to 100%: the person always keeps a part.

THE LIMIT: the robot can only guess goals from its list. If the person wants the pen that is not on the list, the three listed things still share 100% among them. So the robot can become very sure, and wrong. So the list needs one more line: "something else". When no goal fits, the help goes back to zero.

E2.G9 calculates an example with three doors, and shows what a robot can do as long as it is unsure.`,
  );
  await pic(s, G + 'E2_slide34_topic4_goal.gif', 'A gripper moves to a phone. Bars show how probable cup, book and phone are, and how much the robot helps', { cap: 'Own simulation. Teal arrow: stick. Orange arrow: movement.' });
  D.deeper(s, 'E2.G9', 'Reading a wish');

  s = D.slide(
    'Title only',
    'The person must be able to win',
    null,
    `WHO IS STRONGER? (2 min)
Four rules for every machine that helps while a person steers.

1. A strong, clear signal of the person always wins. Technically: the help fades out when stick and help disagree for longer than a moment.
2. "Something else" is one of the goals. The robot may be sure only when something fits well.
3. Show the help. A person who does not know that the machine corrects thinks that the own hand did it, and is surprised when the help is off. Light, sound, or a soft force in the stick.
4. A switch for no help, and it stays off until the person turns it on again.

THE DANGEROUS CIRCLE: the robot guesses the phone, pushes towards the phone, sees that the gripper goes to the phone, and becomes surer. It listens to its own echo. What helps: guess from the stick of the person, and never from the movement of the gripper.

EXAMPLE from traffic: a lane assistant can be overruled by a hand on the wheel. If it could not, nobody would switch it on.

E3 asks the next question: who is responsible when both steered?`,
  );
  rows(
    s,
    [
      ['The person wins', 'If stick and help disagree for longer than a moment, the help fades out.', X.S],
      ['“Something else”', 'The list of goals has one more line. If nothing fits, the robot does not help.', X.T],
      ['Visible help', 'A light or a soft force in the stick shows when the robot corrects.', X.S],
      ['Off means off', 'A switch turns the help off, and it stays off until the person changes it.', X.A],
    ],
    0.6, 1.4, 12.13, 0.82, 0.13, 3.0, { f1: 19, f2: 18 },
  );
  D.card(s, 0.6, 5.35, 12.13, 1.0, { fill: 'FCE9E4' });
  D.txt(s, '**The echo:** the robot guesses “phone”, pushes to the phone, sees the gripper go there and counts this as new evidence. So guess from the **stick**, never from the robot’s own movement.', { x: 0.88, y: 5.35, w: 11.6, h: 1.0, fontSize: 17.5, valign: 'middle' });

  s = D.slide(
    'Text left',
    'Steering through a slow line',
    [
      'A helper steers the cart from far away. Camera picture and command both need time.',
      'Without delay the cart stays on the road. With 0.3 seconds it swings a little.',
      'With 0.6 seconds the same steering makes it swing more and more: it is off the road for 55% of the time.',
      'The helper corrects a mistake that is already over. The new command arrives when it is wrong again.',
    ],
    `DELAY (2 min)
A SIMULATED DRIVER who steers in proportion to the error, at 1.2 m/s, with a road that winds. Only the delay changes. Off the road: 0%, 0%, 55%.

Let the class feel it on paper: one student follows a winding line with a pencil and closed eyes, another says "left" and "right" with a delay of one second. (Nobody walks with closed eyes for this.)

THE LINE PROTECTS NOBODY. The helper sees an old picture, and the command to stop needs time too, if it arrives at all. So the protection of the people beside the cart is on the cart: a separate, tested safety function that stops it without the helper and without the line (E3).

It is the same effect as in a shower with a long pipe, and as in the control loops of A2 part 2 and A6: a delay takes away stability.

WHERE DOES THE TIME GO? Camera, compression, network, screen, eye and hand, network again. Measure the whole loop: film a clock and the screen that shows the clock.

THE MOON: light needs 2.6 seconds for the way there and back (384,400 km). No engineer can shorten that.`,
  );
  await pic(s, G + 'E2_slide35_topic4_delay.gif', 'Three carts on a winding road with no delay, 0.3 and 0.6 seconds delay. The last one leaves the road again and again', { cap: 'Own simulation at 1.2 metres per second with a simple driver.' });

  s = D.slide(
    'Title only',
    'Against delay: give goals instead of movements',
    null,
    `WHAT HELPS AGAINST DELAY (2 min)
FIRST ROW: people do it by themselves. Ferrell showed it in 1965: with a delayed picture people move a little, wait for the picture, and move again. Safe and slow. B2 has the calculation of the waiting times.

SECOND ROW: a goal is not in a hurry. "Drive to the end of the shelf" is still right after one second. "Left, now" is not. So the fast loop runs in the robot, the slow one in the person. C6 has the same rule for a robot and its own computer: reflexes near the wheels, plans further away.

THIRD ROW: the screen shows where the cart will be when the command arrives. A computer calculates it from the commands on the way.

FOURTH ROW: a robot that loses the line must know what to do. Stop, stay visible, try again. For people beside the cart this is not enough: the safety function on the cart works all the time, with the line and without it. E1 has the numbers of radio links, and E3 the question what a safe state is.

FEELING FORCES through a slow line is harder still: the arm can start to swing by itself. E2.G11 explains why with a wall that does not exist. Surgery over a distance is in E7.`,
  );
  D.table(
    s,
    [
      ['Idea', 'Example', 'What it costs'],
      ['Move a little, then wait', 'half a metre, look, go on', 'time'],
      ['**Give a goal**', '“Drive to the end of this shelf.”', 'the robot must be able to do it'],
      ['Show the future', 'a drawn cart runs ahead of the real one', 'a good model of the cart'],
      ['Know what to do without a line', 'the cart stops, blinks, and waits', 'a stop at a bad place'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 5.2, 3.33], fs: 18, rowH: [0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 0.6, 5.2, 12.13, 0.95);
  D.txt(s, 'Fast decisions in the robot, slow ones with the person. “Drive to the end of the shelf” is still right one second later. “Left, now!” is not.', { x: 0.88, y: 5.2, w: 11.6, h: 0.95, fontSize: 18, valign: 'middle' });
  src(s, `Move and wait: ${cites('ferrell1965')}`, 0.6, 6.4);
  D.deeper(s, 'E2.G11', 'A wall you can feel');

  s = D.slide(
    'Text left',
    'One helper, many robots',
    [
      'A cart works alone for 80 seconds. Then it is stuck, and a person needs 20 seconds to help.',
      'How many carts can one person serve? The first guess: 80/20 + 1 = **5**.',
      'But the calls do not come in turn. Sometimes two carts call at once, and one of them waits.',
      'With 5 carts 3.2 are working on average, with 10 carts 4.0. **More robots hardly help any more**, because the person is busy nearly all the time.',
    ],
    `HOW MANY ROBOTS PER PERSON? (2 min)
FAN-OUT is the name for this number (Olsen and Goodrich 2003). The simple formula: (time alone + time with help) / time with help = 100/20 = 5.

WITH CHANCE: our calculation lets both times vary by chance (exponential times, one helper). Carts that work on average: 0.8 of 1; 2.2 of 3; 3.2 of 5; 3.9 of 8; 4.0 of 10. The helper is busy for 80% of the time with 5 carts and 99.5% with 10. The mean can never be larger than 80/20 = 4. At one moment more can work: with 5 carts all five are working for 20% of the time.

WHAT RAISES THE LIMIT: longer time alone. If the cart learns to pass the threshold, the 80 becomes 800, and one person can serve about 40.

WHAT IS LEFT OUT: the time that a person needs to understand a new situation. Between two calls the head must change from one place to another.
The helper frees carts that are stuck. The helper does not protect the people beside the carts; with ten carts and one pair of eyes nobody could.

C6.7 calculates the waiting time of the robots for a hotel fleet; E2.G10 brings the two together. A PERSON WHO IS BUSY 99% OF THE TIME MAKES MISTAKES AND LEAVES THE JOB. Plan for less.

CHECK YOURSELF: 120 s alone, 30 s help. (120 + 30)/30 = 5.`,
  );
  bars(s, ['1', '2', '3', '4', '5', '6', '8', '10', '12'], [['working carts', [1, 2, 3, 4, 5, 6, 8, 10, 12].map((q) => N.helper[q].working), X.S]], 5.7, 1.3, 7.03, 4.15, { title: 'Carts that are working, on average', max: 5, unit: 1, xt: 'Carts for one helper', vfmt: '0.0', alt: 'Bar chart: with 1 to 12 carts per helper 0.8, 1.5, 2.2, 2.8, 3.2, 3.5, 3.9, 4.0 and 4.0 are working' });
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, 'On average never more than 80/20 = **4 working carts**. A better robot helps more than another robot.', { x: 5.95, y: 5.6, w: 6.55, h: 0.8, fontSize: 17.5, valign: 'middle' });
  src(s, `Own calculation. The idea of “fan-out”: ${cites('olsen2003')}`, 5.7, 6.5, 7.03);
  D.deeper(s, 'E2.G10', 'The queue of the helper');

  // ════════════════ E2.5
  D.section('E2.5 Robots that touch us', 'E2.5');
  s = opener(
    'E2.5',
    'Lift, guide, feed, hold',
    ['What changes when a robot touches somebody?', 'How do you steer an arm with one finger?', 'When should help stop?'],
    '15 minutes',
    `TOPIC E2.5 (1 min)
Some robots have to touch people: an arm that brings a spoon to the mouth, a machine that moves a leg, a device that carries a part of the body weight.

This topic has what everybody needs who builds a robot near a body. Surgery, training after a stroke, exoskeletons and prostheses have their own lecture, E7.`,
  );
  await D.fit(s, G + 'E2_slide38_topic5_opener.gif', 5.5, 1.0, 7.25, 5.5, 'A person walks with an orange frame along one leg that helps the leg to move');

  s = D.slide(
    'Title only',
    'Three jobs close to the body',
    null,
    `THREE JOBS (2 min)
Sort them by the question "who should do the work in ten years?"

REPLACE A MOVEMENT: the person cannot do it, and the robot does it, now and later. Example: an arm on a wheelchair brings a glass. Success: the person decides what happens and when.
TRAIN A MOVEMENT: the person should do it alone again. Example: a device that moves the hand after a stroke. Success: the help becomes less.
SUPPORT A SPECIALIST: a surgeon or a nurse works with a machine. Success: better work for the patient, and the responsibility stays clear.

The same motor and the same arm can serve all three. The software has three different goals, and mixing them up does harm: a training robot that does everything prevents the training.

LANGUAGE: say "a person who uses a wheelchair" and "a person after a stroke". The person comes first, and a disability is no illness to be repaired.

E7 looks at all three, with studies of real devices.`,
  );
  steps(
    s,
    [
      ['Do it instead', ['An arm on a wheelchair brings a glass to the mouth.', '**Good, if** the person decides what happens, and when.'], X.S],
      ['Train', ['A device moves a hand after a stroke.', '**Good, if** the person needs less help every week.'], X.T],
      ['Support a specialist', ['A surgeon works with small instruments that a machine holds.', '**Good, if** the patient gains, and it is clear who decides.'], X.A],
    ],
    0.6, 1.4, 12.13, 3.2, 0.25, { f1: 19, f2: 18 },
  );
  D.txt(s, 'The motors can be the same. The goals are different: a training robot that does all the work has failed, and an arm that feeds a person has done its job.', { x: 0.6, y: 4.85, w: 12.13, h: 0.75, fontSize: 19 });
  D.card(s, 0.6, 5.75, 12.13, 0.65);
  D.txt(s, 'Real devices, surgery, exoskeletons and prostheses: lecture **E7**.', { x: 0.88, y: 5.75, w: 11.6, h: 0.65, fontSize: 18, valign: 'middle' });

  s = D.slide(
    'Title only',
    'Before a robot touches somebody',
    null,
    `TOUCH (3 min)
THE FOUR STEPS are good manners, known from every nurse and every hairdresser. They are not a safety concept. Nobody in this course tries them with a real arm and a program of their own, not even slowly and softly: a low speed or a small force alone protects nobody.

1. SAY AND SHOW what comes: "I am going to touch your left arm." With words and with light or text.
2. WAIT FOR A YES. A word, a nod, a button. No answer means no.
3. SLOWLY AND SOFTLY, and always in view of the person. B2 has the control that gives way. This control is a program too, and it can fail.
4. STOP AT ANY TIME: a button in the hand of the person, a word, or the person draws the own arm back. These are wishes that the robot must notice. A real device also needs protection that works when the program notices nothing.

THE STUDY: Chen, King, Thomaz and Kemp (2011), United States. A robot touched and wiped the forearm of 56 people. Some were told that the robot wipes the arm to clean it, others that it wants to comfort them. The movement was the same. The people liked the touch better when they believed it had a purpose (cleaning). What the robot SEEMS TO WANT changes how its touch feels.
And a surprise from the same study: people who were warned first did not like it better, rather less. One study, one robot. It does not cancel step 1: a warning is also a matter of respect and of the right to say no.

SAFETY: how strong a contact may be depends on the part of the body, on the shape of the tool, on how long it lasts and on the person. Which standard applies depends on what the robot is made for. ISO 10218-2:2025 is for robots in industry. It cannot be used for a patient or for feeding; a device with a medical purpose has other rules (E7). This slide has no numbers on purpose. E3 shows how to work with a risk assessment.`,
  );
  steps(
    s,
    [
      ['Say and show', '“I am going to touch your left arm.” In words, light or text.', X.T],
      ['Wait for a yes', 'A word, a nod, a button. No answer means no.', X.S],
      ['Slowly, in view', 'The person sees the hand coming. It is soft and gives way.', X.A],
      ['Stop at any time', 'A button, a word, or the person draws back.', 'B03A2E'],
    ],
    0.6, 1.4, 12.13, 2.55, 0.2, { f1: 18, f2: 17.5 },
  );
  D.txt(s, 'In a study in the United States (2011) a robot wiped the forearm of 56 people. They liked it better as “cleaning” than as “comforting”. **The purpose changes how a touch feels.**', { x: 0.6, y: 4.25, w: 12.13, h: 0.95, fontSize: 18.5 });
  D.card(s, 0.6, 5.45, 12.13, 0.92, { fill: 'FCE9E4' });
  D.txt(s, '**These steps are manners, no safety design.** Each use needs a risk assessment (E3). Nobody tries them with a real arm and a program of their own.', { x: 0.88, y: 5.45, w: 11.6, h: 0.92, fontSize: 17.5, valign: 'middle' });
  src(s, `Source: ${cites('chen2011touch')}`, 0.6, 6.47);

  s = D.slide(
    'Text left',
    'Seven motions, one small stick',
    [
      'An arm on a wheelchair can move its hand in 6 ways: along three directions and around three axes. The gripper makes 7.',
      'A stick has 2 directions. So the person must switch: first the hand to the left and forward, then up, then turn, then grip.',
      '7 motions divided by 2 gives **4 modes**, because 3 are not enough.',
      'In a study with 6 people without disabilities, switching took **17% of the time**.',
    ],
    `MODES (2 min)
Try it with your phone: move a mouse pointer with two arrow keys and a third key that changes "left/right" into "up/down".

CALCULATE: 6 directions + 1 gripper = 7. Two per stick movement: 7/2 = 3.5, rounded up 4 modes. With a stick that has three axes: 7/3, rounded up, 3 modes. The study used such a stick.

THE STUDY: Herlant, Holladay and Srinivasa (2016), United States. In the first part six people without disabilities did three household tasks with the arm MICO; 17.4% of the time went into changing the mode. The authors also talked to people who use such an arm every day. These users found the switching slow and tiring.

WHY DO I NAME "WITHOUT DISABILITIES"? Because the people in the study are not the people for whom the arm is built. The authors say so themselves.

OTHER INPUTS: a head movement, a breath into a tube, an eye tracker, a voice. Each has its own number of directions, and the calculation is the same.`,
  );
  await fig(s, A + 'E2_topic5_arm_seven.png', 'A person in a wheelchair moves a robot arm with a small stick. A drawing beside it shows the seven motions: three directions, three turns, open and close', { cap: 'Drawn and rendered for this course.', src: `Source: ${cites('herlant2016')}` });

  s = D.slide(
    'Title only',
    '“Faster” and “liked” are two measurements',
    null,
    `TWO MEASUREMENTS (2 min)
THE IDEA of the same study: let the robot switch the mode by itself, at the moment when it would save the most time.

THE RESULT with 13 people without disabilities: they preferred the help significantly. The tasks did not become clearly faster. In other words, the clock and the people gave different answers, and both are true.

WHY? Switching costs attention. Without it people could keep their eyes on the glass. A clock does not see attention.

"I TRUST IT NOW": at the first automatic switch many were startled. Later all but two liked it. So measure more than the first minute.

CONCLUSION for your own project: decide BEFORE the study what counts as success, and measure both the task and the experience (E2.6).

COMPARE with E2.1: there people understood the legible arm earlier and liked it, and the total time was not clearly shorter either.`,
  );
  D.card(s, 0.6, 1.4, 5.95, 2.6);
  D.txt(s, 'The clock', { x: 0.9, y: 1.55, w: 5.4, h: 0.5, fontSize: 22, bold: true, color: X.S });
  D.txt(s, 'When the arm switched its modes by itself, the tasks were **not clearly faster**.', { x: 0.9, y: 2.15, w: 5.4, h: 1.6, fontSize: 20 });
  D.card(s, 6.78, 1.4, 5.95, 2.6);
  D.txt(s, 'The people', { x: 7.08, y: 1.55, w: 5.4, h: 0.5, fontSize: 22, bold: true, color: X.T });
  D.txt(s, 'The 13 participants **liked it better**, after a surprise at the first switch.', { x: 7.08, y: 2.15, w: 5.4, h: 1.6, fontSize: 20 });
  D.txt(s, ['Both results are true. Switching costs **attention**, and a clock does not see attention.', 'So choose before the study what counts as success, and measure the task **and** the experience. All participants were people without disabilities. For the people who use such an arm every day, the question must be asked again.'], { x: 0.6, y: 4.3, w: 12.13, h: 1.85, fontSize: 19, paraSpaceAfter: 9 });
  src(s, `Source: ${cites('herlant2016')}`, 0.6, 6.4);

  s = D.slide(
    'Text left',
    'Help that makes itself unnecessary',
    [
      'A person trains an arm movement, and a robot helps.',
      'Above, the robot always gives the same help. The movement looks perfect from the first day, and the person learns little.',
      'Below, the robot helps **only as much as needed**, and a little less every day. The movement is worse at first. After 40 days the person does it almost alone. This is called **assist as needed**.',
      'This is a small model with a simple rule: who works more, learns more.',
    ],
    `HELP THAT GOES AWAY (2 min)
THE RULE of the model: next help = 0.9 × help today + a part that depends on the error. Without errors the help fades. If the error grows, the help comes back. And skill grows with the person's own share of the work.

NUMBERS OF THE MODEL on day 40: constant help 85%, own skill 41%. Fading help 4%, own skill 96%.

IT IS A MODEL. It shows the idea, and it proves nothing about people. Real training after a stroke is slower, very different from person to person, and planned by therapists. What studies found is in E7.

WHERE ELSE? Stabilisers on a child's bicycle, a teacher who gives fewer hints, a language app. And the other way round: a satnav that always helps, and people who do not learn the way.

BACK TO THE THREE JOBS: this is right for "train". For "do it instead" fading help would be cruel.`,
  );
  await pic(s, G + 'E2_slide41_topic5_rehab.gif', 'Two training curves over 40 days: constant help of 85 percent, and help that fades from 85 to 4 percent while the own skill rises', { cap: 'Own model with a simple rule of learning. Not measured with people.' });

  s = D.slide(
    'Title only',
    'Three questions before you build',
    null,
    `BEFORE YOU BUILD (3 min)
Use them for a graduation project. Let two students try them on an idea of their own.

1. WHAT DOES THE PERSON WANT TO DO, AND WHO ASKED? The first idea of an engineer is often to replace a movement. The person may want something else: to choose the moment, to eat together with friends, to be quicker at the bus stop.

2. WHAT HAPPENS IF IT FAILS IN THE WORST SECOND? The spoon is in the mouth. The arm holds a hot cup. The person cannot get away. This question decides about the design: what does the robot do without power?

3. WHO IS RESPONSIBLE, AND WHO MAINTAINS IT? A device that stands in a cupboard after three months helps nobody. Who charges it, who repairs it, who explains it to the next nurse? As soon as a device has a medical purpose, it is a medical product with its own law (E3, E7).

A SAYING FROM THE DISABILITY MOVEMENT: "Nothing about us without us." People who will use the machine belong in the team from the first day, and their time is paid like any other expert's.`,
  );
  steps(
    s,
    [
      ['Who asked for it?', ['What does the person want to do, and in which way?', 'Have you asked, or guessed?'], X.S],
      ['And if it fails?', ['The arm holds a hot cup, and the power goes off.', 'What happens in this second?'], 'B03A2E'],
      ['Who keeps it going?', ['Who charges it, repairs it, explains it?', 'What will it do in three years?'], X.T],
    ],
    0.6, 1.4, 12.13, 2.9, 0.25, { f1: 20, f2: 18.5 },
  );
  D.card(s, 0.6, 4.6, 12.13, 1.6, { fill: X.DK });
  D.txt(s, ['**“Nothing about us without us.”**', 'This sentence comes from the disability rights movement. People who will use the machine belong in the team from the first day.'], { x: 0.95, y: 4.6, w: 11.4, h: 1.6, fontSize: 20, color: X.W, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `Source of the sentence: ${cites('un2004nothing')}`, 0.6, 6.4);
};
