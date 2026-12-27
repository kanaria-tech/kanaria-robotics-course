// E2.6 (your own small user study), exercise, sentences to take home, questions, words, sources
module.exports = async (H, { N, C, M }) => {
  const { D, pres, X, A, G, S, tb, W, src, cap, opener, fig, pic, bars, steps, formula, cites, box, big, rows, lines, DAMB } = H;
  const w = (k) => M[k].webots,
    T = N.twelve;
  let s;
  // ════════════════ E2.6
  D.section('E2.6 Your own small user study', 'E2.6');
  s = opener(
    'E2.6',
    'So, how was it?',
    ['How do I ask people without steering them?', 'How many people do I need?', 'And when may I believe the result?'],
    '27 minutes',
    `TOPIC E2.6 (1 min)
Play it: a proud student shows a robot to a friend and asks "Do you like it?" The friend says yes. Ask the class: "What do we know now?" We know that the friend is polite.

This topic is a recipe for a small and fair study. It fits for a graduation project, a course project, an app. One example runs through all slides: does an early signal of the cart help people?`,
  );
  await D.fit(s, G + 'E2_slide47_topic6_opener.gif', 5.5, 1.0, 7.25, 5.5, 'Twelve small figures in two colours. Below them their answers from 1 to 7 as dots, with the mean of each colour');

  s = D.slide(
    'Title only',
    'From an opinion to a question',
    null,
    `A QUESTION THAT CAN BE ANSWERED (3 min)
"Our robot is friendly" is an opinion. Go down the four steps with the class, and do it once more with an idea from the class.

THE FOUR PARTS
1. WHO: which people, and how do we find them? "Students of our faculty" is a clear answer. "Users" is not.
2. WHAT CHANGES: exactly one thing. The early or the late signal. Same cart, same corridor, same speed.
3. WHAT WE MEASURE: a time, a distance, an answer from 1 to 7.
4. WHAT WE EXPECT, and what would prove us wrong. Written down BEFORE the first person comes.

WORDS: the thing that we change is called the CONDITION (here: early, late). The expectation is the HYPOTHESIS.

WHY WRITE IT DOWN BEFORE? After the study everybody finds a story that fits. A date on a sheet of paper protects you from yourself. Researchers register such plans publicly.

ONE MINUTE FOR PAIRS: turn "People like our app" into a question with four parts.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 0.8, { fill: 'FCE9E4' });
  D.txt(s, '**An opinion:** “Our cart is friendly.” There is no way to find out whether it is wrong.', { x: 0.88, y: 1.35, w: 11.6, h: 0.8, fontSize: 19, valign: 'middle' });
  rows(
    s,
    [
      ['Who?', 'twelve visitors of our library', X.S],
      ['What do we change?', 'one thing only: the arrow on the floor appears 8 metres before the person, or 2 metres', X.A],
      ['What do we measure?', 'the answer to “I knew where the cart was going”, from 1 (no) to 7 (yes)', X.T],
      ['What do we expect?', 'higher answers with the early arrow. If they are not higher, we were wrong.', X.OK],
    ],
    0.6, 2.35, 12.13, 0.8, 0.11, 3.2, { f1: 19, f2: 18 },
  );
  D.txt(s, 'Write all four down **before** the first person comes. Afterwards everybody finds a story that fits.', { x: 0.6, y: 6.05, w: 12.13, h: 0.4, fontSize: 18 });

  s = D.slide(
    'Title only',
    'Two groups, or everybody tries both?',
    null,
    `TWO PLANS (2 min)
BETWEEN: one group sees the early signal, another group sees the late one. Each person has one experience.
WITHIN: everybody sees both, and we compare each person with the same person.

WHY WITHIN NEEDS FEWER PEOPLE: some people always give a 6, others always give a 3. In the within plan this habit falls out of the difference.

THE PRICE OF WITHIN IS THE ORDER: the second time people know the cart. So chance decides who starts with early and who with late. Next slide.

WHEN YOU MUST USE BETWEEN: when the first version spoils the second. A surprise works once. A person who has learned the way through a building cannot unlearn it.

EXAMPLES TO SORT with the class: two colours of an app (within), two ways to explain a new robot (between), two fire alarms (between), two handles for a gripper (within).

HOW MANY PEOPLE: for a medium difference about 34 people within, or 64 in EACH of the two groups between (calculated on a later slide and in E2.G12).`,
  );
  [
    ['Two groups', 'between', ['Group 1 sees the early arrow, group 2 the late one.', '**Good:** each person is fresh.', '**Weak:** people are different, so you need many of them.', '**Use it** when the first version spoils the second: surprises, learning, alarms.'], X.T, 0.6],
    ['Everybody tries both', 'within', ['Each person sees both arrows. We compare each person with the same person.', '**Good:** needs far fewer people.', '**Weak:** the second time is never like the first.', '**Use it** when people can judge both one after the other.'], X.S, 6.78],
  ].forEach(([h, e, t, c, x]) => {
    D.card(s, x, 1.4, 5.95, 3.95);
    D.txt(s, h, { x: x + 0.3, y: 1.55, w: 3.6, h: 0.5, fontSize: 22, bold: true, color: c, valign: 'middle' });
    D.txt(s, `called “${e}”`, { x: x + 3.6, y: 1.55, w: 2.1, h: 0.5, fontSize: 16, color: X.G, align: 'right', valign: 'middle' });
    D.txt(s, t, { x: x + 0.3, y: 2.2, w: 5.4, h: 3.0, fontSize: 18.5, paraSpaceAfter: 9 });
  });
  D.txt(s, 'Our question about the arrow: everybody can try both. We take **within**, and we must think about the order.', { x: 0.6, y: 5.6, w: 12.13, h: 0.75, fontSize: 19 });

  s = D.slide(
    'Text left',
    'Which version comes first?',
    [
      'If the early arrow always comes second, a better answer may only mean: “Now I know this cart.”',
      'So chance decides the order: in our study a **coin** for each person.',
      'With four versions a table helps. Each version stands once in every place, and follows every other one exactly once.',
      'Lots decide who gets which row.',
    ],
    `THE ORDER (2 min)
WITH TWO VERSIONS: early-late or late-early, and a coin decides for each person. With twelve people it can be 7 and 5, or 8 and 4. That is allowed: the calculation on the slide "Could it be chance?" uses the same coins.
ANOTHER GOOD PLAN: lots decide which six people start with early and which six with late. Then learning weighs the same on both sides. But this plan needs its own calculation, with the 924 ways to choose six of twelve. Decide on one plan before the study, and write it down.

WITH FOUR: the table on the slide is a balanced Latin square. LATIN SQUARE: each letter once in each row and once in each column. BALANCED: B follows A once, A follows C once, and so on for all 12 neighbours. Our program checked it. With four versions the number of people should be a multiple of four.

ALL ORDERS of three versions are 3 × 2 × 1 = 6, and of four versions 24. With 24 orders and 12 people you cannot try them all, so the table is a good compromise.

CHANCE DECIDES who gets which row. If friends choose, the careful people come first and the late ones last.

E2.G12 shows how to build such tables, when the order still matters, and how to calculate the number of people.`,
  );
  {
    const L = ['ABDC', 'BCAD', 'CDBA', 'DACB'],
      col = { A: X.S, B: X.A, C: X.T, D: DAMB };
    ['1st', '2nd', '3rd', '4th'].forEach((q, j) => D.txt(s, q, { x: 7.55 + j * 1.25, y: 1.4, w: 1.1, h: 0.4, fontSize: 17, bold: true, color: X.G, align: 'center' }));
    L.forEach((r, i) => {
      D.txt(s, `person ${i + 1}`, { x: 5.75, y: 1.9 + i * 0.92, w: 1.65, h: 0.78, fontSize: 18, bold: true, valign: 'middle' });
      [...r].forEach((c, j) => box(s, c, null, 7.55 + j * 1.25, 1.9 + i * 0.92, 1.1, 0.78, col[c], { fs: 24 }));
    });
    D.txt(s, 'Person 5 starts again with row 1.', { x: 5.75, y: 5.6, w: 6.9, h: 0.35, fontSize: 16, color: X.G });
  }
  D.card(s, 5.7, 5.98, 7.03, 0.5);
  D.txt(s, 'A, B, C, D: four versions of the signal', { x: 5.95, y: 5.98, w: 6.55, h: 0.5, fontSize: 16, valign: 'middle' });
  D.deeper(s, 'E2.G12', 'The plan of a study');

  s = D.slide(
    'Title only',
    'What do you write down?',
    null,
    `THREE KINDS OF DATA (2 min)
WHAT PEOPLE DO: a time, a distance, how often somebody stepped aside, how often they looked at the cart. Often a program can count it from a video or from the laser.

WHAT PEOPLE ANSWER: a number from 1 to 7 for a sentence. Use sentences, not questions that push: "I knew where the cart was going" and not "Did you like our clear arrow?" Mix positive and negative sentences.

WHAT PEOPLE SAY: one open question at the end. "What surprised you?" Five answers to this question are often worth more than a hundred numbers, because they tell you things that you did not ask.

TAKE TWO KINDS AT LEAST. They can disagree, as with the arm that switched its modes: the clock saw nothing, the people did.

COLLECT AS LITTLE AS POSSIBLE. Do you need the age? The name? The video? What you do not have cannot be lost. That is also what the data protection law asks for.

TRY THE WHOLE STUDY FIRST WITH TWO PEOPLE. In the first run something always goes wrong, and their data do not count. They get the same protection and the same page about consent as everybody else, and with a moving robot the risk assessment comes before them, too.`,
  );
  steps(
    s,
    [
      ['What people do', ['seconds, centimetres, steps to the side', 'A camera or a laser can count it.'], X.S],
      ['What people answer', ['“I knew where the cart was going.”', '1 (no) to 7 (yes)'], X.T],
      ['What people say', ['“What surprised you?”', 'One open question at the end, written down word by word.'], X.A],
    ],
    0.6, 1.4, 12.13, 2.75, 0.25, { f1: 19, f2: 18 },
  );
  D.txt(s, ['Use at least two of the three. They can disagree, and then you learn the most.', 'Do not push: “Did you like our clear arrow?” asks for a yes.'], { x: 0.6, y: 4.4, w: 12.13, h: 0.95, fontSize: 19, paraSpaceAfter: 7 });
  D.card(s, 0.6, 5.55, 12.13, 0.85);
  D.txt(s, 'Collect as **little** as possible. A name or a video that you do not have cannot be lost.', { x: 0.88, y: 5.55, w: 11.6, h: 0.85, fontSize: 19, valign: 'middle' });

  s = D.slide(
    'Text left',
    'A questionnaire that others have tested',
    [
      'You do not have to invent everything. For “how easy is it to use?” there is the **System Usability Scale**, SUS, with ten sentences from 1996.',
      'People answer from 1 to 5. Five sentences are positive, five are negative.',
      'The points are added so that the result lies between 0 and 100. This is **not** a percentage.',
      'A result of 68 is about average for many tested products. Our example has 82.5.',
    ],
    `SUS (2 min)
HOW TO COUNT: for the sentences 1, 3, 5, 7, 9 (positive) take the answer minus 1. For 2, 4, 6, 8, 10 (negative) take 5 minus the answer. Add all ten and multiply by 2.5.

THE EXAMPLE: answers 4, 2, 5, 1, 4, 2, 4, 2, 5, 2.
Positive: 3 + 4 + 3 + 3 + 4 = 17. Negative: 3 + 4 + 3 + 3 + 3 = 16. Together 33. Times 2.5 = 82.5.

WHAT IS AVERAGE? Lewis and Sauro (2018) call 68 "an average overall system score"; their scale is based on 241 studies and surveys, most of them about software in companies. For robots there is no such large collection.

THE TEN SENTENCES are in the paper of Brooke (1996). Use them word for word, because a changed sentence is a new questionnaire. For Turkish look for a tested translation.

OTHER TESTED QUESTIONNAIRES: Godspeed for how a robot seems to people (Bartneck and others 2009), NASA-TLX for how tiring a task was (Hart and Staveland 1988). E2.G14 says what they can and cannot do.`,
  );
  {
    const a = [4, 2, 5, 1, 4, 2, 4, 2, 5, 2];
    D.txt(s, 'sentence', { x: 5.7, y: 1.4, w: 1.6, h: 0.36, fontSize: 15, color: X.G, valign: 'middle' });
    D.txt(s, 'answer', { x: 5.7, y: 1.95, w: 1.6, h: 0.5, fontSize: 17, bold: true, valign: 'middle' });
    D.txt(s, 'points', { x: 5.7, y: 2.75, w: 1.6, h: 0.5, fontSize: 17, bold: true, valign: 'middle' });
    a.forEach((v, i) => {
      const x = 7.0 + i * 0.575,
        pos = i % 2 === 0;
      D.txt(s, String(i + 1), { x, y: 1.4, w: 0.5, h: 0.36, fontSize: 15, color: X.G, align: 'center', valign: 'middle' });
      box(s, String(v), null, x, 1.95, 0.5, 0.5, pos ? X.S : X.T, { fs: 17 });
      D.txt(s, String(pos ? v - 1 : 5 - v), { x, y: 2.75, w: 0.5, h: 0.5, fontSize: 19, bold: true, align: 'center', valign: 'middle' });
    });
    D.txt(s, ['[[s|positive sentence]]: answer − 1', '[[t|negative sentence]]: 5 − answer'], { x: 5.7, y: 3.45, w: 7.03, h: 0.75, fontSize: 17, paraSpaceAfter: 4 });
    D.card(s, 5.7, 4.4, 7.03, 1.0, { fill: X.DK });
    D.txt(s, 'sum 33 × 2.5 = **82.5**', { x: 5.7, y: 4.4, w: 7.03, h: 1.0, fontSize: 26, color: X.W, align: 'center', valign: 'middle' });
    D.txt(s, 'One example person. A study takes the mean of all people.', { x: 5.7, y: 5.55, w: 7.03, h: 0.4, fontSize: 16, color: X.G });
  }
  src(s, `Sources: ${cites('brooke1996')}; average: ${cites('lewissauro2018')}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'How many people do you need?',
    [
      'Suppose the early arrow really helps. Will your study notice it?',
      'That depends on the size of the difference and on the number of people. This chance is called **power**.',
      'A **large** difference: 15 people are enough for a chance of 80%.',
      'A **medium** one: 34 people. A **small** one: 199.',
      'With 12 people you find a medium difference only in one study out of three.',
      'Large, medium, small: 0.8, 0.5 and 0.2 times the usual spread of the differences.',
    ],
    `POWER (2 min)
The chance to find a difference that exists is called POWER. 80% is a usual aim.

WHAT DO SMALL, MEDIUM, LARGE MEAN? The mean difference divided by the usual spread of the differences: 0.2, 0.5, 0.8. The names come from Cohen (1992), who gave them as rough values for psychology. In your study think in real units first: how many centimetres, how many points matter to a visitor?

THE NUMBERS (calculated for the within plan, paired t test, two-sided, 5%, differences that follow a bell curve): 199, 34, 15 people for 80%. With two groups: 394, 64, 26 people PER GROUP.
With 12 people: 10%, 35%, 71%.

"IN ONE STUDY OUT OF THREE" is the 35%.

THE HARD QUESTION: what if you only get 12 people? Then test something with a large effect, measure each person several times, use the study as a first look, and write clearly what it can show.

NEVER add people one by one until the result is good. E2.G13 shows why.`,
  );
  lines(s, N.people['curve n'], [['large difference', N.people.curve['0.8'], 'k'], ['medium', N.people.curve['0.5'], 't'], ['small', N.people.curve['0.2'], 'a']], 5.7, 1.3, 7.03, 4.55, { title: 'Chance to find the difference (%)', xt: 'Number of people (everybody tries both)', xu: 8, xf: '0', x0: 0, x1: 64, lo: 0, hi: 100, unit: 20, alt: 'Three rising curves: large differences are found with 15 people, medium with 34, small ones hardly with 64' });
  D.card(s, 5.7, 5.9, 7.03, 0.5);
  D.txt(s, 'Think about the number **before** you invite people.', { x: 5.95, y: 5.9, w: 6.55, h: 0.5, fontSize: 18, valign: 'middle' });
  src(s, `Own calculation. Small, medium, large: ${cites('cohen1992')}`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Twelve people, two arrows',
    [
      'Our study is done. Each line is one person: left the answer for the late arrow, right for the early one.',
      `**${T.better}** people gave a higher number for the early arrow, **${T.same}** the same, **${T.worse}** a lower one.`,
      `On average the early arrow is **${T.mean} points** better on the scale from 1 to 7.`,
      'It looks good. But some lines go up by luck. A person was in a good mood, or the sun was shining.',
      '**Could the whole result be luck?**',
    ],
    `LOOK AT THE DATA FIRST (2 min)
THE ANSWERS ARE INVENTED for this lecture. Say so. A coin decided for each person which arrow came first.
Early: ${T.A.join(', ')}. Late: ${T.B.join(', ')}.
Differences: ${T.d.join(', ')}. Mean ${T.mean}.

ALWAYS DRAW EACH PERSON. A bar chart with two means would hide that one person found the early arrow worse. Talk to this person: perhaps the arrow pointed at the person's feet.

WHY COMPARE WITHIN A PERSON: the person who gives 3 to both and the person who gives 6 to both say the same thing about the arrow.

THE QUESTION AT THE END leads to the test on the next slide. Let the class guess: "If the arrow made no difference at all, how often would we see such a picture?" Collect numbers.`,
  );
  await pic(s, A + 'E2_topic6_pairs.png', 'Twelve lines from the answer for the late arrow to the answer for the early arrow: eight go up, three stay level, one goes down', { cap: 'Invented answers. The number in a circle: how many people.' });

  s = D.slide(
    'Text left',
    'Could it be chance?',
    [
      'Suppose the arrow makes no difference. Then for each person it is luck which of the two answers is the higher one.',
      'So we play luck: we toss a coin for each person and swap the two answers if it shows heads. Then we calculate the mean difference again, thousands of times. Most means lie near 0.',
      'Only **2.3%** of all possible results are as far from 0 as ours. Luck can do it, but it rarely does.',
      'This is a **permutation test**, and the share is its **p-value**: p = 0.023.',
    ],
    `THE COIN TEST (2 min)
THE CONDITION: if the arrow makes no difference, a plus and a minus are equally probable for each person, and people do not influence each other. In our study a coin decided for each person which arrow came first. This makes it true.
THE CALCULATION FOLLOWS THE PLAN. If lots had chosen exactly six people for each order, only the 924 ways with six and six would be possible, and only these may be tried. The answer then depends on who started with which arrow. For our differences it lies between 0.6% and 3.9%, and 0.023 would be the wrong number to report.

IT CAN BE DONE EXACTLY: 12 people, 2 × 2 × … = 4,096 ways to set the signs. In ${T['as large']} of them the mean is at least 11/12 = 0.92 away from 0, on either side. ${T['as large']}/4,096 = 2.3%. The animation tosses coins 4,000 times and gets nearly the same.

ON EITHER SIDE: we also count results where the late arrow would be better by 0.92, because before the study we did not know the direction for sure.

A HABIT in many fields: below 5% people call the result "statistically significant". The 5% is an agreement, and nothing happens in nature between 4.9% and 5.1%.

DO IT IN CLASS with 12 coins: about 1 of 43 tables of coins would come as far as ours.

This test needs no bell curve and only the idea of a coin. E2.G13 adds the size of the effect and its uncertainty.`,
  );
  await pic(s, G + 'E2_slide52_topic6_perm.gif', 'Twelve differences with random signs, and a histogram of the mean that grows; the measured mean of 0.92 lies at its edge', { cap: 'Own calculation with the invented answers. Orange: as far from 0 as ours.' });
  D.deeper(s, 'E2.G13', 'Statistics, small study');

  s = D.slide(
    'Title only',
    'What the 2.3% say, and what they do not say',
    null,
    `READING A P-VALUE (2 min)
Read the left column aloud, then ask for each line on the right: "Why is this wrong?"

"2.3% chance that the arrow does not help": the calculation started with "suppose the arrow makes no difference". So it cannot say how probable this supposition is.
"The effect is large": with 5,000 people a tiny difference gets a tiny p. The size is a separate number: 0.92 points, and with 95% confidence between 0.28 and 1.55 (E2.G13).
"True for everybody": twelve visitors of one library, on one day.

THE SENTENCE FOR THE REPORT: "Twelve visitors rated the early arrow 0.92 points higher on average (95% interval 0.28 to 1.55, permutation test, p = 0.023). Eight rated it higher, one lower."
It has the number of people, the size, the uncertainty, the test and the people who disagreed.

A LARGE p does not prove that there is no difference. That gets its own slide next.`,
  );
  D.card(s, 0.6, 1.4, 5.95, 3.3, { fill: 'E6F3EC' });
  D.txt(s, 'You may say', { x: 0.88, y: 1.52, w: 5.4, h: 0.45, fontSize: 21, bold: true, color: X.OK });
  D.txt(s, ['“If the arrow made no difference, a result as far from 0 as ours would come in 2.3% of all cases.”', '“So luck alone is a poor explanation.”'], { x: 0.88, y: 2.1, w: 5.4, h: 2.4, fontSize: 19, paraSpaceAfter: 12 });
  D.card(s, 6.78, 1.4, 5.95, 3.3, { fill: 'FCE9E4' });
  D.txt(s, 'You may not say', { x: 7.06, y: 1.52, w: 5.4, h: 0.45, fontSize: 21, bold: true, color: 'B03A2E' });
  D.txt(s, ['“The arrow helps with a probability of 97.7%.”', '“The effect is large.” Its size is another number: 0.92 points.', '“This is true for all people.” They were twelve visitors of one library.'], { x: 7.06, y: 2.1, w: 5.4, h: 2.5, fontSize: 19, paraSpaceAfter: 10 });
  D.card(s, 0.6, 4.95, 12.13, 1.4);
  D.txt(s, ['**A good sentence for a report:**', '“Twelve visitors rated the early arrow 0.92 points higher on average (scale 1 to 7, p = 0.023). Eight rated it higher, three the same, one lower.”'], { x: 0.88, y: 4.95, w: 11.6, h: 1.4, fontSize: 18.5, valign: 'middle', paraSpaceAfter: 4 });

  s = D.slide(
    'Title only',
    '“Not significant” does not mean “no difference”',
    null,
    `A NON-SIGNIFICANT RESULT (2 min)
A small study can miss a real difference. With 12 people a medium difference is missed in two studies out of three (65%).

THE EXAMPLE IS REAL. Bhattacharjee and colleagues (2020), United States: a robot arm brings bites of food to the mouth. Ten people with mobility impairments compared versions in which the robot did more or fewer steps by itself. The paper writes that the experiment did not find statistically significant differences between the levels, and that there were trends.

READ IT CAREFULLY. The title asks "Is more autonomy always better?", and the summary says that the participants had no clear preference for more. That is a fair sentence. "More autonomy makes no difference to people" would not be fair. With ten people a medium difference is found in 29% of such studies.

WHY ONLY TEN? It is hard work to find people who really need the machine, to travel to them, and to be careful with their time. Ten such people can tell things about this robot that a hundred students cannot know.

IF YOU WANT TO SHOW "NO IMPORTANT DIFFERENCE" you need another kind of test, and you must say before the study which difference would be important (E2.G13).

"No difference found" and "no difference exists" are two sentences. Newspapers often mix them.`,
  );
  bars(s, ['12 people', '34 people', '64 people'], [['missed', [12, 34, 64].map((n) => Math.round(100 - N.people['power at'][n])), X.A]], 0.6, 1.3, 5.3, 2.95, { title: 'Studies that miss a medium difference (%)', max: 100, unit: 25, alt: 'Bar chart: with 12 people 65 percent of the studies miss a medium difference, with 34 people 19 percent, with 64 people 2 percent' });
  D.txt(s, ['A result with a p-value below 5% is usually called **statistically significant**. If yours is not, there may be no difference, or a small one, or your study missed it by chance.', '**Say which differences your study could have found.**'], { x: 6.3, y: 1.5, w: 6.43, h: 2.6, fontSize: 19.5, paraSpaceAfter: 12 });
  D.card(s, 0.6, 4.45, 12.13, 1.8);
  D.txt(s, ['**An example, 2020.** A robot arm helps with eating. Ten people with mobility impairments compared versions in which the robot did more or fewer steps alone.', 'The authors found no statistically significant difference. They did **not** write that the versions are equal.'], { x: 0.88, y: 4.45, w: 11.6, h: 1.8, fontSize: 18.5, valign: 'middle', paraSpaceAfter: 7 });
  src(s, `Source: ${cites('bhattacharjee2020')}. Shares: own calculation, everybody tries both`, 0.6, 6.4);

  s = D.slide(
    'Title only',
    'Before you invite anybody',
    null,
    `PERMISSION AND PRIVACY (3 min)
For a class exercise with your own classmates, where nobody collects data and no robot moves near them, talk is enough. For everything that you want to publish or put into a thesis, go through the list with your supervisor.

1. ETHICS COMMITTEE. In Türkiye TÜBİTAK asks for the approval of an ethics committee when data are collected from people by questionnaire, interview, focus group, experiment and the like. Universities have a committee for this. It takes weeks. The approval must be there BEFORE the study.

2. CONSENT. A page in plain language: what happens, how long, what is recorded, who sees it, how long it is kept, whom to ask. The person signs, may stop at any time without a reason, and gets no disadvantage. A student who gets a grade from you is not free to say no: ask others. For children the parents decide too, and the child may still say no.

3. DATA. Name, voice, face, a path through a building: all are personal data, in Türkiye under law 6698 (KVKK), in the European Union under the GDPR. Health and disability data have stronger protection. Store numbers without names, keep the list of names separately, and delete it on the day you promised.

4. SAFETY. A robot in a study is not a finished product. FIRST comes a risk assessment for this robot, this room and these people (E3). It gives the distances, the speed, and a separate, tested safety function that stops the robot in time. It is made and signed by somebody who may do this at your university, and not by the student alone. THEN, in addition, one person with an emergency stop who has no other job. The emergency stop replaces no other protection: a person reacts late, and the robot needs way to stop. A low speed alone protects nobody.
IF YOU CANNOT DO THIS, change the study: show a film or a simulation, or let people judge the robot from behind a barrier. Many questions about signals can be answered like this.

This is an overview, and no legal advice.`,
  );
  rows(
    s,
    [
      ['Ethics committee', 'Ask your university **before** the study. A questionnaire can already need approval. Plan several weeks.', X.T],
      ['Consent', 'One page in plain words: what happens, how long, what is recorded. Everybody may stop at any time, without a reason.', X.S],
      ['Data', 'Name, face, voice and the way through a building are personal data (KVKK, GDPR).', X.A],
      ['Safety', 'First a risk assessment and a separate, tested function that stops the robot in time (E3). A person with an emergency stop comes **in addition**.', 'B03A2E'],
    ],
    0.6, 1.4, 12.13, 0.98, 0.13, 2.9, { f1: 20, f2: 18 },
  );
  D.txt(s, 'A student whom you will grade cannot say no freely. Ask others.', { x: 0.6, y: 5.95, w: 12.13, h: 0.4, fontSize: 18 });
  src(s, `Sources: ${cites('tubitak_ethics', 'kvkk6698', 'eu2016-679')}. An overview, no legal advice`, 0.6, 6.47);

  s = D.slide(
    'Title only',
    'Four ways to fool yourself',
    null,
    `TRAPS (2 min)
Ask for each one: "How would I notice it in a report?"

1. MANY QUESTIONS. Twenty sentences, each tested at 5%, with no real difference anywhere: the chance that at least one looks "significant" is 1 − 0.95^20 = 64%. This holds if the questions are independent. If they ask nearly the same, the chance is smaller. Choose ONE main question before the study. Report how many you asked.

2. STOP WHEN IT LOOKS GOOD. Testing after every new person from the 5th to the 30th gives a false alarm in 23% of the studies, although each test promises 5% (own simulation, 20,000 studies, t test after each person).

3. FRIENDS. They are kind, they know you, and they know what you hope for. Even strangers are kind to a person who smiles. What helps: somebody else asks, answers without a name, a comparison instead of "do you like it".

4. NEW IS EXCITING. The first ten minutes with a robot are special. A cart that is loved on Monday can be annoying on Friday. Come back a week later, or say clearly that you measured a first impression.

And one more, for all studies: WHO WAS NOT ASKED? Twelve students who all see, hear and walk do not speak for the visitors of a library. E2.G14.`,
  );
  {
    const q = [
      ['Many questions', '20 independent questions without any real difference: with a chance of 64% at least one of them looks “significant”. Choose **one** main question before.', X.A],
      ['Stop when it looks good', 'Looking after every person turns 5% false alarms into 23%. Fix the number of people before.', 'B03A2E'],
      ['Friends', 'They are kind, and they know what you hope for. Let somebody else ask, and compare two versions.', X.T],
      ['New is exciting', 'The first ten minutes with a robot are special. Ask again after a week.', X.S],
    ];
    q.forEach((r, i) => {
      const x = 0.6 + (i % 2) * 6.18,
        y = 1.4 + Math.floor(i / 2) * 2.2;
      D.card(s, x, y, 5.95, 2.02);
      D.txt(s, r[0], { x: x + 0.28, y: y + 0.14, w: 5.4, h: 0.45, fontSize: 21, bold: true, color: r[2], valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.28, y: y + 0.68, w: 5.4, h: 1.25, fontSize: 18 });
    });
  }
  D.txt(s, 'And always ask: **who was not asked?** Twelve students who all see, hear and walk do not speak for everybody.', { x: 0.6, y: 5.9, w: 12.13, h: 0.4, fontSize: 18 });
  src(s, 'Shares: own calculation and own simulation', 0.6, 6.45);
  D.deeper(s, 'E2.G14', 'How valid is a study?');

  // ════════════════ exercise and closing
  D.section('This week in simulation', '');
  s = D.slide(
    'Title only',
    'This week in simulation: after you',
    null,
    `THE EXERCISE (2 min)
Folder E2_after_you. It needs Webots R2027a and Python, no other packages. One run takes half a minute. Nothing is collected and nothing is graded.

GUESS FIRST: the first run starts by itself as soon as the world is open. So let everybody write a guess now. The cart as delivered plans without discomfort (POLITE = 0). The corridor is 28 metres long, with five people in four meetings: 1 somebody comes towards the cart, 2 somebody reads at the shelf, 3 two people talk, 4 somebody walks slowly ahead. Which one gets the fewest points, and why? Do not give the answer: it stands on the slide "What we measured" and its notes.

IN THE BROWSER PANEL: choose experiment 1 to 6; the panel sets the values. IN THE PROGRAM: open controllers/library_cart/library_cart.py, change the line, for example POLITE = 1, save, and reload the world.

THE FILM shows the first cart (POLITE = 0) and the very polite one that asks.

HOW THE CART DECIDES: about five times per second it tries 27 lanes and 5 speeds, looks 6 seconds ahead, and takes the way with the lowest cost. If every way ends in a collision, it keeps its lane and brakes. This brake is a line in the program and no protective device. A real cart needs a separate, tested safety function (E3).

THE POINTS: each of the four situations starts with 10. Minus 1 for every 10 cm below 60 cm (at most 5), up to minus 2 for more than 0.5 m/s within 1 m of a person, minus 1 if the person steps aside by more than 30 cm, minus 2 if the person cannot walk forward for more than 0.2 s, minus 3 for driving between two people who talk. A situation that the cart never reaches counts 0. The total is the average of the four.

SAY IT CLEARLY: the people are small programs and the points are our invention.`,
  );
  await D.fit(s, G + 'E2_simulation_two_carts.gif', 0.6, 1.25, 8.2, 2.85, 'Webots: two runs of the library cart in the corridor, POLITE 0 on the left, POLITE 10 with asking on the right');
  D.txt(s, ['A cart brings books through a corridor and has four meetings with people. Each one gets points for comfort.', '**Guess before you open the world**, because the first run starts by itself: which meeting gets the fewest points?'], { x: 9.05, y: 1.3, w: 3.68, h: 2.8, fontSize: 18, paraSpaceAfter: 10 });
  [
    ['POLITE', 'how much discomfort counts', X.T],
    ['ANNOUNCE', 'from which distance on it plans with a person', X.S],
    ['SIDE', 'pass better on the right or on the left', X.A],
    ['EXCUSE_ME', 'a blocked cart may ask', DAMB],
  ].forEach(([h, e, c], i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 4.3, 2.86, 1.3);
    D.txt(s, h, { x: x + 0.2, y: 4.38, w: 2.5, h: 0.42, fontSize: 18, bold: true, color: c, valign: 'middle' });
    D.txt(s, e, { x: x + 0.2, y: 4.82, w: 2.5, h: 0.72, fontSize: 16 });
  });
  D.txt(s, 'The simulated people are small programs, and the points are invented. **Real people must be asked.**', { x: 0.6, y: 5.85, w: 12.13, h: 0.45, fontSize: 19 });
  src(s, 'Webots R2027a, own exercise world', 0.6, 6.45);

  // pictures: E2_panel_pictures.py
  s = D.slide(
    'Text left',
    'The control panel',
    [
      'It opens in your browser when you press play. Put it beside the Webots window.',
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'You see the corridor from above with the ways of the cart and the people, and the distance to the nearest person.',
      'Every finished run becomes a line in a table, so you can compare. Under **Your own values** you can change all numbers yourself.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. The answer that is chosen in the picture is only an example of a guess.

If it does not open by itself, copy the address behind "Control panel:" from the Webots console into the browser.

"Fast" at the top runs the simulation faster than real time.

THE LINE AT 0.6 m in the curve: below it the cart loses points for closeness, 1 for every 10 cm. There is a second limit without a line: whoever drives faster than 0.5 m/s within 1 m of a person loses points, too.

THE PROGRAM has the same values at the top of library_cart.py. Whoever prefers the program changes them there, saves the file, and reloads the world. The panel never changes the file.`,
  );
  await D.fit(s, A + 'E2_exercise_panel_first.png', 5.70, 1.35, 3.40, 3.40, 'Control panel in the browser: experiment 1 is open. It asks which of the four meetings gets the fewest points, offers four answers, and has a button Run');
  await D.fit(s, A + 'E2_exercise_panel_run.png', 9.33, 1.35, 3.40, 4.51, 'Control panel early in the run: the corridor from above, and a curve of the distance to the nearest person');

  s = D.slide(
    'Title only',
    'Six experiments: predict first',
    null,
    `SIX EXPERIMENTS (3 min)
In the panel choose the experiment: each button sets all values. In the program change the lines that stand in the second column. After row 3 set EXCUSE_ME back to False, after row 5 ANNOUNCE back to 8 and SIDE back to "right".

The guess for row 1 comes before the world is open, because the first run starts by itself. For the other rows write a prediction BEFORE you press Run: more or fewer points than in experiment 1, and faster or slower. A wrong prediction is worth more than a right one, because it shows where your picture of the robot is wrong.

QUESTIONS FOR THE CLASS NOW
Row 2: "Will 10 be better than 3?"
Row 4: "The cart drives at 1 m/s, the person comes at 1.2 m/s. How much time is left at a distance of 2 metres?" 2/(1 + 1.2) = 0.9 seconds until the two middles meet, and less until the bodies touch. The cart makes a new plan every 0.19 s, so its first plan with the person can come up to 0.42 m later: in our runs at 1.7 m.
Row 5: "Why should the left side be worse than the right one?"

Experiment 6 is free: write your own function for discomfort. An idea stands in the README. Our result belongs to POLITE = 2, ANNOUNCE = 8, SIDE = "right", EXCUSE_ME = False. The given function brings 8.3 points with POLITE = 2.

The next slide has our measurements. Show it after the exercise.`,
  );
  D.table(
    s,
    [
      ['', 'Set this', 'Question', 'Your prediction'],
      ['1', 'nothing (POLITE = 0)', 'Which of the four meetings gets the fewest points?', ''],
      ['2', 'POLITE = 1, then 3, then 10', 'What does politeness cost?', ''],
      ['3', 'POLITE = 10, EXCUSE_ME = True', 'Who solves the problem now?', ''],
      ['4', 'POLITE = 1, ANNOUNCE = 8, then 5, then 2', 'What does a late decision cost the first person?', ''],
      ['5', 'POLITE = 1, ANNOUNCE = 4, SIDE right, then left. Then left with ANNOUNCE = 8', 'What will the first person do?', ''],
      ['6', 'your own function “discomfort”', 'Do the points agree with what you see?', ''],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [0.5, 4.8, 4.33, 2.5], fs: 17, rowH: [0.48, 0.72, 0.72, 0.72, 0.72, 0.72, 0.72] },
  );

  {
    const f = (k) => w(k).comfort.toFixed(1),
      t = (k) => (w(k).time ? w(k).time.toFixed(1) + ' s' : 'does not arrive'),
      p1 = (k) => w(k).situations[0].comfort.toFixed(1);
    s = D.slide(
      'Title only',
      'What we measured: early and clear costs almost nothing',
      null,
      `RESULTS (4 min)
All runs were made again for this lecture in Webots R2027a (December 2026). The people follow fixed rules without chance, so you should get the same numbers. A plain Python copy of the program gives the same table for every run.
A LIMIT MAKES A JUMP: with ANNOUNCE = 5 the total is 7.6 and not 8.1, because the cart passes the last person with a gap of less than 1 metre at full speed, and this costs two points in this situation. Only 0.8 mm are missing. In the last run of experiment 5 (left, 8 m) it is 1 cm: 7.1 instead of 7.6. With ANNOUNCE = 2 it is 8 cm. Good points have no such jumps.

1. POLITE 0: ${f('1 polite 0')} points, ${t('1 polite 0')}. No collision, and gaps of 12 and 20 cm. The answer to the guess: meeting 1 gets the fewest points (${p1('1 polite 0')}), because the person also has to step aside. Meetings 3 and 4 get 3.2 each.
2. POLITE 1: ${f('2 polite 1')}, ${t('2 polite 1')}. POLITE 3: ${f('2 polite 3')}, ${t('2 polite 3')}. POLITE 10: ${f('2 polite 10')}, stops after ${w('2 polite 10').stopped_at} m.
3. POLITE 10 and it asks: ${f('3 polite 10 asks')}, ${t('3 polite 10 asks')}. The people solve the problem.
4. The first person gives ${p1('2 polite 1')} points at 8 m, ${p1('4 announce 5')} at 5 m, ${p1('4 announce 2')} at 2 m.
5. ANNOUNCE = 4 m, right: ${f('5 right 4')} points, first person ${p1('5 right 4')}. Left: ${f('5 left 4')}, first person ${p1('5 left 4')}. In this corridor people keep right, so both step to the same side. For almost 1.5 seconds the person comes no step forward and only moves sideways. If we change the habit in the program, right and left change places.
With ANNOUNCE = 8 m the left side is better (first person ${p1('5 left 8')}), but still worse than the right one. Here the habit is not the reason. The reader at the shelf stands on the left, too, and the cart keeps away from both. Without the reader the first person gives 8.0 points.
6. The idea from the README, with POLITE 2: ${f('6 own function')} points, ${t('6 own function')}.

DISCUSS: "Which of these results would you expect with real people, and which one comes from our program?" The side is a good example: the habit is written into the people.

A STUDY is the way to find out: E2.6.`,
    );
    D.table(
      s,
      [
        ['Setting', 'Comfort', 'Time', 'What happens'],
        ['1  POLITE = 0', f('1 polite 0'), t('1 polite 0'), 'gaps of 12 and 20 cm'],
        ['2  POLITE = 1', f('2 polite 1'), t('2 polite 1'), '0.7 s more, nearly double the points'],
        ['2  POLITE = 10', f('2 polite 10'), 'never', 'stops in front of the two who talk'],
        ['3  POLITE = 10, and it asks', f('3 polite 10 asks'), t('3 polite 10 asks'), 'people make room'],
        ['4  ANNOUNCE = 2 m', f('4 announce 2'), t('4 announce 2'), `first person: ${p1('4 announce 2')} instead of ${p1('2 polite 1')} points`],
        ['5  ANNOUNCE = 4 m, on the left', f('5 left 4'), t('5 left 4'), `both step to the same side; first person: ${p1('5 left 4')}`],
      ],
      { x: 0.6, y: 1.4, w: 12.13, colW: [4.3, 1.5, 1.6, 4.73], fs: 18, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
    );
    D.txt(s, ['Politeness is cheap when it comes **early** and is easy to read. It becomes expensive when it is exaggerated.', 'The points are invented, and the people are programs. Real visitors have not been asked.'], { x: 0.6, y: 5.6, w: 12.13, h: 0.85, fontSize: 18, paraSpaceAfter: 5 });
    src(s, 'Own simulation in Webots, exercise E2', 0.6, 6.55);
  }

  D.section('Wrap-up', '');
  s = D.slide(
    'Title only',
    'Six sentences to take home',
    null,
    `TAKE HOME (2 min)
Let six students read one sentence each, and give one example from their own life.

If you have only one minute: be early, be clear, ask when unsure, and ask people whether it worked.

Next lecture: E3, what if it goes wrong? Risk, stopping distances, law, and the question who is responsible.`,
  );
  H.takeaway(
    s,
    [
      ['E2.1', 'Keep a distance at which people feel well, and show **early** where you are going. Trust should fit what the robot can do.', X.S],
      ['E2.2', 'People react to the robot. Plan **with** their reaction. A separate safety function must stop it even if nobody reacts.', X.A],
      ['E2.3', 'Ask when a guess costs more on average than a question. Give every function more than one way.', X.T],
      ['E2.4', 'When two steer, the person must be able to win.', X.INK],
      ['E2.5', 'Protection first (E3). Then manners: say it, wait for a yes, go slowly, stop at any time.', X.OK],
      ['E2.6', 'One question, one change, enough people. Approval, consent and risk assessment **before** you start.', X.G],
    ],
    0.78, 0.88,
  );

  H.quiz(
    [
      {
        name: 'moving among people',
        ask: [
          'The person looks at the cart. Gap 40 cm, personal space 80 cm (30% more in front), speed 0.5 m/s. How large is the discomfort? Use (1 − gap/space) × (0.5 + speed).',
          'A person walks at 1.4 m/s. The robot thinks that the direction is 10 degrees different. How far off is its guess after 2 seconds?',
          'A cart with POLITE = 10 stands still in front of two people. What went wrong, and what can the cart do?',
          'Why is it a problem to train a new robot only with recordings of people who met another robot?',
        ],
      },
      {
        name: 'talking and steering',
        ask: [
          'Said: “bring the green book to me”. Understood: “bring green cook to me”. How large is the word error rate?',
          'A mistake costs 40 seconds, a question costs 4 seconds. Up to which probability should the robot ask?',
          'A cart works alone for 120 seconds, then a person needs 30 seconds. What is the first guess for the number of carts per person?',
          'A visitor does not speak. Name two ways to say “stop” to the cart.',
        ],
      },
      {
        name: 'a small study',
        ask: [
          'You compare two fire alarms. Does everybody hear both, or do you take two groups? Why?',
          'Your study with 12 people finds no significant difference. What may you write?',
          'You test 14 independent questions at 5% and nothing has a real effect. How probable is at least one false alarm?',
          'Name two things that must be done before the first person comes.',
        ],
      },
    ],
    [
      'Space in front 1.04 m. (1 − 0.40/1.04) × (0.5 + 0.5) = **0.62**.',
      '1.4 × 2 = 2.8 m of way. 2.8 × 2 × sin 5° = **0.49 m**, about half a metre.',
      'Every way costs more than waiting. It can ask, take another way, or come later.',
      'People react to the robot. A new robot moves differently, so people do too.',
      'One word is missing (the), one is wrong (cook): 2 of 6 = **33%**.',
      '(1 − p) × 40 = 4, so p = 90%. **Ask below 90%.**',
      '(120 + 30)/30 = **5**. With calls at random times, on average fewer than 4 are working.',
      'For example a raised hand, a large button, a card, their own phone.',
      '**Two groups:** the second alarm surprises nobody.',
      '“We found no significant difference.” Add: with 12 people the chance to find a medium one is 35%.',
      '1 − 0.95¹⁴ = **51%**, if the questions are independent.',
      'For example: risk assessment, approval, consent, a written question.',
    ],
    `ANSWERS WITH THE WAY TO THEM (4 min)
1. In front the space is 0.8 × 1.3 = 1.04 m. 0.40/1.04 = 0.385. 1 − 0.385 = 0.615. Times 1.0 = 0.62.
2. The guess and the truth are the two long sides of a narrow triangle, both 2.8 m. The short side is 2 × 2.8 × sin(5°) = 0.49 m.
3. The freezing robot (slides in E2.2). Mistake of the planner: it thinks that people do not react to the cart. (It does calculate that somebody who walks will walk on.) Too high a value of POLITE makes it worse.
4. Slide "The way of the robot changes the way of the person", E2.G4.
5. Six words were said. "the" is missing, "cook" is wrong: 2/6.
6. Border: 1 − 4/40 = 0.90.
7. The formula ignores that two carts can call at the same time. On average never more than 120/30 = 4 are working.
8. Any two that need no voice. Check that they can also be reached from a seat. All of them are wishes that the cart can miss. A separate safety function must stop it in time without them (E3).
9. The first alarm spoils the second. Between.
10. "No difference exists" would be wrong. With 12 people a large difference is found in 71% of the studies, a medium one in 35%.
11. 0.95^14 = 0.488.
12. Several answers are right. Without approval and consent the study must not start, and with a moving robot not without a risk assessment.`,
  );

  D.terms(
    [
      ['Personal space', 'The space around a person in which others disturb. It depends on the person, the relation, the place and the robot.', 'E2.1'],
      ['Legible motion', 'Movement that shows early where it is going. It can be a little longer than the shortest way.', 'E2.1'],
      ['Calibrated trust', 'Trust that fits what the robot can really do. Too much is as bad as too little.', 'E2.1'],
      ['Discomfort', 'A number in the planner for how unpleasant the robot is to a person at one moment. We chose the formula.', 'E2.2'],
      ['Constant velocity', 'The simplest prediction of a person: same direction, same speed. Good for one or two seconds.', 'E2.2'],
      ['Freezing robot problem', 'A planner that expects the worst from each person finds no free way and stops for ever.', 'E2.2'],
      ['Handover', 'An object goes from hand to hand. The giver lets go when the other one holds it.', 'E2.2'],
      ['Word error rate', 'Missing, wrong and extra words, divided by the number of words that were said.', 'E2.3'],
      ['Ability-based design', 'Design that starts from what a person can do and lets the machine adapt.', 'E2.3'],
      ['Shared control', 'A person and a computer steer the same machine at the same time.', 'E2.4'],
      ['Intent inference', 'To conclude from what a person does which goal the person has.', 'E2.4'],
      ['Fan-out', 'How many robots one person can look after at the same time.', 'E2.4'],
      ['Mode', 'What a stick moves at this moment, for example the hand or the gripper. The person switches between modes.', 'E2.5'],
      ['Assist as needed', 'A robot helps only as much as necessary, and a little less every day.', 'E2.5'],
      ['Condition', 'The one thing that you change on purpose in a study: early or late arrow.', 'E2.6'],
      ['Between, within', 'Between: each group sees one version. Within: everybody sees all versions, in different orders.', 'E2.6'],
      ['Permutation test', 'Mix the data by chance many times, and count how often chance looks like your result.', 'E2.6'],
      ['p-value', 'How often a result at least as far from zero would come if there were no difference.', 'E2.6'],
      ['Power', 'The chance that a study finds a difference that really exists.', 'E2.6'],
      ['System Usability Scale', 'Ten sentences about how easy something is to use. The result lies between 0 and 100 and is not a percentage.', 'E2.6'],
      ['Statistically significant', 'The p-value lies below a limit that was fixed before, usually 5%. It does not say how large the effect is.', 'E2.6'],
      ['Consent', 'A free yes from somebody who knows what will happen, and who may stop at any time.', 'E2.6'],
    ],
    `WORDS (3 min for all)
Each word was explained on a slide when it came first. Use the list before the next lecture: cover the explanation and say it in your own words, with an example from the library.

The glossary of the book has the Turkish words.`,
  );

  D.sources(
    [
      { head: 'Facts on the main slides', ids: ['hall1966', 'sorokowska2017', 'lehmann2020', 'dragan2013', 'dragan2015', 'lee2004', 'robinette2016', 'scholler2020', 'bohannon2011', 'trautman2010', 'trautman2015', 'munje2025', 'strabala2013', 'sadigh2016', 'koenecke2020', 'stivers2009', 'agora2026', 'openai2026gptliveapi', 'wolfe2019', 'pittnews2019', 'girma2020', 'wobbrock2011', 'han2024', 'parasuraman2000', 'ferrell1965', 'olsen2003', 'herlant2016', 'chen2011touch', 'un2004nothing', 'bhattacharjee2020', 'brooke1996', 'lewissauro2018', 'cohen1992', 'tubitak_ethics', 'kvkk6698', 'eu2016-679', 'eu2024-1689', 'iso10218-2-2025'] },
      { head: 'Go deeper', ids: ['kirby2010', 'ziebart2009', 'helbing1995', 'fiorini1998', 'vandenberg2008', 'vandenberg2011', 'fisac2019', 'francis2025', 'cai2026', 'ren2023', 'angelopoulos2023', 'dragan2013legible', 'dragan2013blend', 'javdani2018', 'colgate1994', 'colgate1997', 'anderson1989', 'rosenberg1993', 'williams1949', 'lakens2017', 'simmons2011', 'bartneck2009', 'hart1988', 'riek2012', 'henrich2010', 'seaborn2023', 'little1961'] },
      { head: 'To read next', ids: [['hoffman2020', 'How to plan and evaluate a study with people and robots. Clear, with examples']] },
      { head: 'Models and icons', ids: [['tabler', 'MIT licence']], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      { head: 'Made for this course', lines: ['All animations, charts and simulations: own work with invented people and values. Title picture and scenes: rendered with MuJoCo'] },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref, at arXiv or on the page itself.

Numbers that were read again in the original text in December 2026: Stivers 2009, Dragan 2015, Robinette 2016, Herlant 2016, Bhattacharjee 2020, Lewis and Sauro 2018, Olsen and Goodrich 2003, Sadigh 2016, Lehmann 2020.

Statements about people come from studies with few participants, most of them in one country. The slides name number, place and year where the source gives them.

Voice models: state of December 2026.`,
  );
};
