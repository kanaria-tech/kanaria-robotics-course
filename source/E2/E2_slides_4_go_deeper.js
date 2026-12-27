// E2, Go deeper: E2.G1 to E2.G14
module.exports = async (H, { N, C, M }) => {
  const { D, pres, X, A, G, S, W, src, cap, fig, pic, bars, formula, cites, box, big, rows, lines, DAMB } = H;
  const T = N.twelve;
  let s;
  D.deepOpener(
    [
      ['E2.G1', 'Comfort as a cost on the map', 'A bell with different widths, and where its numbers come from'],
      ['E2.G2', 'Legible movement, calculated', 'The observer as a formula, the best path and its limits'],
      ['E2.G3', 'Velocity obstacles', 'Forbidden speeds, and how two robots share the correction'],
      ['E2.G4', 'The robot changes the person', 'Who does which part, a game at a door, planning with a reaction'],
      ['E2.G5', 'Measuring social navigation', 'Principles, numbers, vision-language models in December 2026'],
      ['E2.G6', 'Counting the errors of speech recognition', 'Edit distance, characters, and what the number hides'],
      ['E2.G7', 'Hearing at a distance', 'Decibels, several microphones, echo'],
      ['E2.G8', 'Asking with a guarantee', 'Conformal prediction with 19 questions'],
      ['E2.G9', 'Reading a wish', 'Intent inference, mixing, and help while the goal is unknown'],
      ['E2.G10', 'The queue of the helper', 'Why five carts are not five working carts'],
      ['E2.G11', 'A wall that does not exist', 'Forces from a computer, and when they start to swing'],
      ['E2.G12', 'The plan of a study', 'Orders without favourites, number of people'],
      ['E2.G13', 'Statistics for a small study', 'Size and interval, choice of the test, stopping, “no difference”'],
      ['E2.G14', 'How valid is a study with people?', 'Four questions, hidden operators, protection of data'],
    ],
    `GO DEEPER
Fourteen items for readers who want formulas, limits and literature. They need probability (Bayes from C3) and some algebra. E2.G4, E2.G9 and E2.G13 are the most important ones for a graduation project with people.

In class, use an item only when somebody asks, or give one item to a group as homework.

Every item has a violet button that leads back to its main slide.`,
  );

  // ──────────────── G1
  s = D.deep(
    'E2.G1',
    'Text left',
    'The egg as a formula',
    [
      'This item shows how a feeling becomes a term in a planner.',
      'Many planners use a bell (Gaussian) around the person, with one width for the front, one for the back and one for the side.',
      'x is the distance ahead of the person, y the distance to the side, both in metres. **σ** (sigma) is the width in that direction.',
      'For x the width has two values: a small one behind the person, and a larger one in front that grows with the walking speed.',
      'The planner adds up the cost along its way and multiplies it by a weight, our POLITE.',
    ],
    `ASYMMETRIC GAUSSIAN
TWO HALVES: σ_x = σ_front for x ≥ 0 and σ_x = σ_back for x < 0. With one value the shape would be the same in front and behind.

Kirby (2010) used this family of shapes for a robot in corridors. The four values of the drawing on the main slide: σ_front = 0.56 × (0.9 + v), that is 0.50 m when standing, 0.89 m at 0.7 m/s and 1.29 m at 1.4 m/s; σ_side = 0.36 m; σ_back = 0.28 m. They were chosen for the drawing.

THE EXERCISE uses a straight line instead of a bell: 1 − gap/space, and 0 outside. Advantage: it really ends, so distant people cost nothing and nothing needs to be computed for them. A bell never becomes zero.

THE SUM over the way is an integral over TIME. A cart that passes quickly collects less closeness, so without a factor for the speed the planner learns to rush past people. That is why the function of the exercise contains the speed. But calculate: with the factor (0.5 + v) one way past a standing person costs (0.5 + v)/v times the closeness along the way, 2 at 0.5 m/s and 1.5 at 1 m/s. So the quick pass is still 25% cheaper. With v² (the idea for experiment 6) the quick pass is the more expensive one.

ALTERNATIVE: forces. Helbing and Molnár (1995) describe walking people by attraction to a goal and repulsion from others. The same model can predict people and steer a robot.`,
  );
  formula(s, 'E2_eq_zone', null, 5.7, 1.35, 7.03, 1.25, { fs: 24 });
  lines(s, N.bell_curve.x, [['behind', N.bell_curve.behind, 'g'], ['in front, standing', N.bell_curve['0'], 't'], ['in front, 0.7 m/s', N.bell_curve['0.7'], 's'], ['in front, 1.4 m/s', N.bell_curve['1.4'], 'a']], 5.7, 2.7, 7.03, 3.75, { title: 'Cost behind and in front of the person', xt: 'Distance from the person (m)', x0: 0, x1: 3, xu: 0.5, xf: '0.0', lo: 0, hi: 1, unit: 0.25, alt: 'Four curves that fall from 1: behind the person the cost falls to 0.2 after half a metre, in front it reaches further the faster the person walks' });
  src(s, `Shapes of this kind: ${cites('kirby2010')}. Values: own choice`, 5.7, 6.5, 7.03);

  s = D.deep(
    'E2.G1',
    'Title only',
    'Where do the numbers come from? From the ways people take',
    null,
    `LEARNING THE COST
INVERSE REINFORCEMENT LEARNING turns planning round. Planning: given the cost, find the way. Inverse: given many ways of people, find the cost for which these ways are good.

MAXIMUM ENTROPY FORM: P(way) is proportional to e^(−cost(way)). Cheap ways are probable, expensive ones rare, and none is impossible. One adjusts the weights until the calculated ways have the same average features (length, closeness to others, closeness to walls) as the recorded ones. Ziebart and colleagues (2009) used it to predict where people in a room will walk.

LIMITS
1. The recordings show people beside people. Beside a robot they may walk differently (E2.G4).
2. The average person does not exist. One weight for all means too close for some and too shy for others.
3. Recordings contain only those who were there. A corridor with a step at the entrance has no recordings of people in wheelchairs, and the learned cost knows nothing about them.
4. A learned habit need not be a good one: people also cut corners and squeeze through groups.

SO KEEP A HARD LOWER LIMIT that is not learned, and above it a setting for comfort that people can change. The limit that protects people comes from the risk assessment (E3).`,
  );
  rows(
    s,
    [
      ['Planning', 'The cost is known. Find the cheapest way.', X.A],
      ['Learning the cost', 'Many ways of people are known. Find the weights for which these ways are cheap.', X.T],
      ['The assumption', 'People take cheap ways often and expensive ones rarely: the probability falls exponentially with the cost.', X.S],
    ],
    0.6, 1.4, 12.13, 0.85, 0.13, 3.0, { f1: 19, f2: 18 },
  );
  D.txt(s, '**What such data cannot tell you**', { x: 0.6, y: 4.45, w: 12.13, h: 0.4, fontSize: 19 });
  D.txt(s, ['- how people walk beside **your** robot: they were recorded beside each other', '- what a single person wants: the weights describe an average', '- what people need who were not there, because the entrance has a step'], { x: 0.6, y: 4.9, w: 12.13, h: 1.35, fontSize: 18, paraSpaceAfter: 5 });
  src(s, `Method: ${cites('ziebart2009')}`, 0.6, 6.45);

  // ──────────────── G2
  s = D.deep(
    'E2.G2',
    'Text left',
    'The observer as a formula',
    [
      'This item calculates how early a movement tells its goal.',
      'The observer thinks: “If the goal were A, this way would be a detour of 53 cm. If it were B, a detour of 12 cm. So it is B.”',
      'Each centimetre of detour makes a goal less probable. The number **s** says how strictly: here 22 cm.',
      'P(goal) is what the observer expected before the movement. Here both shelves have 50%.',
    ],
    `BAYES OVER GOALS
For each goal: detour = way so far + shortest way still to go − direct way from the start. The probability falls with e^(−detour/s).

NUMBERS after 30% of the way:
readable way: detour 53.0 cm for A and 11.8 cm for B. e^(−(53.0 − 11.8)/22) = 0.154. P(B) = 1/(1 + 0.154) = 86.7%.
shortest way: detour 17.5 cm for A and 0 for B. e^(−17.5/22) = 0.451. P(B) = 68.9%.

THE MODEL behind it is the same as in E2.G1: people expect cheap ways. Dragan and colleagues (2013) derive it from the maximum entropy principle, with an approximation for the many possible ways.

THE SAME FORMULA IN THE OTHER DIRECTION is E2.G9: there the robot is the observer and the person moves.`,
  );
  formula(s, 'E2_eq_legshort', '**Δ:** detour = way so far + way still to go − direct way', 5.7, 1.35, 7.03, 0.95, { fs: 20, split: 3.9, size: 15.5 });
  lines(s, N.observer.part.map((v) => v * 100), [['shortest way', N.observer.shortest, 'g'], ['readable way', N.observer.readable, 's']], 5.7, 2.4, 7.03, 4.05, { title: 'How sure is the observer about shelf B? (%)', xt: 'Part of the way (%)', xu: 20, xf: '0', x0: 0, x1: 100, lo: 50, hi: 100, unit: 10, alt: 'Two curves from 50 to 100 percent: the readable way reaches 90 percent after 36 percent of the way, the shortest after more than half' });
  src(s, `After ${cites('dragan2013')}. Own numbers`, 5.7, 6.5, 7.03);

  s = D.deep(
    'E2.G2',
    'Title only',
    'The most legible way, and its limits',
    null,
    `THE BEST WAY
f(t) is a weight that is large at the beginning, because early information is worth more. λ is the cost of length.

WHY THE SECOND TERM? Without it a larger bend is always a little better for our observer, even when the way is three times as long. Dragan and Srinivasa (Generating legible motion, 2013) saw that very exaggerated movements confuse people, and they limit how far the movement may leave the expected one.

HOW WE FOUND OUR WAY: one number describes the bend, and the program tried 65 values. f(t) falls in a straight line from 1.6 to 0.4, and a way that is 1% longer costs 0.009 points of the first term. The best bend makes the way 3.2% longer. Other weights give another way: they are a choice.

THE LIMITS ON THE SLIDE matter in practice. The third one: from the side a bend to the left can look like no bend at all. So the calculation needs the eyes of the observer, and with two observers a compromise.

A CHEAPER WAY is often a direct sign: an arrow on the floor. It works for any number of goals, but only for those who see it.`,
  );
  formula(s, 'E2_eq_legscore', 'f(t): weight, large at the start\nλ: what a metre of detour costs', 0.6, 1.4, 12.13, 1.35, { fs: 24, split: 8.0, size: 17 });
  D.table(
    s,
    [
      ['Limit', 'What happens', 'What helps'],
      ['No limit for the detour', 'every larger bend is a little clearer, until people are confused', 'a price for length, a largest bend'],
      ['Many goals close together', 'a bend away from A points to C', 'an arrow, a light, words'],
      ['The place of the observer', 'seen from the side, the bend disappears', 'calculate with the eyes of the person'],
      ['Several observers', 'each one sees another movement', 'a sign that all can see'],
    ],
    { x: 0.6, y: 3.0, w: 12.13, colW: [3.4, 4.93, 3.8], fs: 17, rowH: [0.46, 0.62, 0.62, 0.62, 0.62] },
  );
  src(s, `Source: ${cites('dragan2013legible')}, “Generating legible motion”`, 0.6, 6.4);

  // ──────────────── G3
  s = D.deep(
    'E2.G3',
    'Text left',
    'Forbidden speeds',
    [
      'This item plans directly in the space of speeds.',
      'Each point in the lower picture is one possible speed of the cart: how fast forward, how fast sideways.',
      'If the cart keeps a red speed, it comes closer than 32 cm to the person within 4 seconds. All red speeds together are the **velocity obstacle**.',
      'The cart takes the green speed that is closest to its wish, and repeats this many times per second.',
    ],
    `VELOCITY OBSTACLE (Fiorini and Shiller 1998)
p: position of the person seen from the robot. v: speed of the robot. v_person: speed of the person. r: sum of both radii (53 cm) plus a margin (32 cm). So red means "too close", and only the inner part of it means "collision". τ (tau): how far we look ahead, here 4 s.

READING THE SET: with the relative speed v − v_person we move towards the person. If the distance falls below r at some moment t up to τ, the speed v is forbidden. Without the limit τ the set is a cone with its tip at v = v_person.
TWO PICTURES OF THE SAME SET: here it is drawn with the speed v of the cart. Drawn with the relative speed w = v − v_person it has the same shape, only moved by v_person, and its tip lies at 0. The next slide needs the second picture.

STRENGTH: it uses the movement of the person, it needs no grid, and it is fast.

WEAKNESS: it assumes that the person keeps the speed. And if BOTH use it, both leave the red area at the same time, see the other one leave it too, return to their wish, and meet again: the dance of the main slides, now with mathematics. The next slide has the repair.

THE WISH in the picture (white circle): 1 m/s forward, and back to the middle line as soon as the cart is beside it. So it moves up while the cart is on the right.
THE NUMBER IN THE ANIMATION: the two pass with a gap of 32 cm, the margin. The simulated cart can change its speed at once. A real cart cannot, so a real planner only tries speeds that the motors can reach in the next moment.`,
  );
  await pic(s, G + 'E2_slide17_topic2_vo.gif', 'Above, the cart avoids an oncoming person. Below, the plane of speeds: a red area comes too close, the chosen speed lies at its edge', { h: 4.05, cap: 'Own simulation.' });
  formula(s, 'E2_eq_vo', null, 5.7, 5.75, 7.03, 0.7, { fs: 16 });
  src(s, `Source: ${cites('fiorini1998')}`, 5.7, 6.5, 7.03);

  s = D.deep(
    'E2.G3',
    'Title only',
    'Each takes half of the correction',
    null,
    `RVO AND ORCA
RECIPROCAL VELOCITY OBSTACLES (van den Berg, Lin and Manocha 2008): each robot assumes that the other one does half of the work. This removes the dance when both follow the same rule.

ORCA (2011) gives a guarantee under conditions. It uses the set of forbidden RELATIVE speeds: all w = v_A − v_B with |p − w t| < r for some t between 0 and τ. u leads from the present relative speed v_A − v_B to the nearest point on the border of this set. n stands at right angles to the border in this point and points outwards.
CHECK WITH NUMBERS on one line: B is 2 m ahead, r = 1 m, τ = 2 s. Forbidden is every relative speed above (2 − 1)/2 = 0.5 m/s. A drives at 1.8 m/s, B at 1 m/s in the same direction: relative 0.8 m/s, so u = −0.3 m/s. A becomes 0.15 m/s slower, B 0.15 m/s faster. Whoever puts v_A = 1.8 itself into the relative set gets −1.3, and that is wrong.
 (If the two are on a collision course, u and n point the same way. If not, they point against each other, and the rule only says how far the robot may still turn towards the other one.) Each robot takes u/2. So the allowed speeds of a robot form a half-plane, one for each neighbour, and the best speed in the common part is a small linear program. Thousands of simulated agents run on one computer.

WHAT IS GUARANTEED: no collision within τ, if ALL use ORCA, know positions, speeds and sizes exactly, can take the new speed at once and keep it, AND if a speed exists that all half-planes allow and that the robot can drive. In a dense crowd the common part can be empty. Then the method takes the speed that breaks the rules least, and for this speed there is no guarantee any more (section 5.3 of the paper).

PEOPLE DO NOT RUN ORCA. Some take all of the correction, some none. The factor ½ is a guess about the person. E2.G4 asks what happens when the guess is wrong. Trautman and colleagues (2015) learn the cooperation from data instead.`,
  );
  D.table(
    s,
    [
      ['Method', 'What it thinks about the other one', 'Result when two robots use it'],
      ['velocity obstacle', '“keeps its speed, whatever I do”', 'both avoid too much, then return: the dance'],
      ['reciprocal (RVO)', '“does half of the work”', 'smooth, for two'],
      ['**ORCA**', '“does half of the smallest correction u”', 'no collision for a time τ, under conditions'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.9, 4.6, 4.63], fs: 18, rowH: [0.5, 0.62, 0.62, 0.62] },
  );
  formula(s, 'E2_eq_orca', '**u:** from the relative speed v_A − v_B to the nearest border of the forbidden ones\n**n:** points out of this set', 0.6, 4.0, 12.13, 1.1, { fs: 24, split: 6.4, size: 17 });
  D.card(s, 0.6, 5.3, 12.13, 1.0, { fill: 'FCE9E4' });
  D.txt(s, 'The guarantee needs all of this: **everybody** uses the rule, all is known exactly, speeds change at once, and an allowed speed **exists**. In a crowd it may not, and people do not follow the rule.', { x: 0.88, y: 5.3, w: 11.6, h: 1.0, fontSize: 18, valign: 'middle' });
  src(s, `Sources: ${cites('vandenberg2008', 'vandenberg2011')}`, 0.6, 6.45);

  // ──────────────── G4
  s = D.deep(
    'E2.G4',
    'Title only',
    'How much room will the person make?',
    null,
    `SHARES OF THE WORK
This item shows what a planner believes about people, and what this belief does.

d = 0.95 m is the distance that both want between their middles when passing (the value of our simulation: 53 cm for the two bodies, 42 cm of air). The robot believes that the person takes the share c, so it moves aside by (1 − c) × d. In reality the person takes the share r. Result: distance = (1 − c + r) × d.

READ THE TABLE, gap = distance − 0.53 m:
believes 0, real 0.5: 90 cm (exactly 89.5). Safe, and it needs much room. In a corridor with 40 cm of free room at the side it cannot do its 95 cm at all, so it stands still: the freezing robot.
believes 0.5, real 0.5: 42 cm. As both want.
believes 0.5, real 0: −6 cm. A touch, if nobody brakes. This is the person who does not see the robot.
believes 1, real 0: −53 cm. The robot counted on somebody else.

WHAT TO DO: estimate r while driving. If the person has started to move to the side, count on it; if not, take the whole work or stop. Belief may change the plan for comfort, and never the ability to stop.`,
  );
  formula(s, 'E2_eq_share', '**d:** wanted distance, here 95 cm between the middles\n**c:** share that the robot expects from the person. **r:** share that the person really takes', 0.6, 1.4, 12.13, 1.1, { fs: 24, split: 4.9, size: 16.5 });
  {
    const g = (c, r) => Math.round(N.share.rows.find((q) => q[0] === c && q[1] === r)[4] * 100),
      cell = (c, r) => (g(c, r) < 0 ? '**touch**' : `gap ${g(c, r)} cm`);
    D.table(
      s,
      [
        ['The robot expects …', 'person does nothing (r = 0)', 'person does half (r = 0.5)', 'person does all (r = 1)'],
        ['nothing (c = 0)', cell(0, 0), cell(0, 0.5), cell(0, 1)],
        ['half (c = 0.5)', cell(0.5, 0), cell(0.5, 0.5), cell(0.5, 1)],
        ['everything (c = 1)', cell(1, 0), cell(1, 0.5), cell(1, 1)],
      ],
      { x: 0.6, y: 2.75, w: 12.13, colW: [3.3, 3.0, 3.0, 2.83], fs: 18, rowH: [0.5, 0.58, 0.58, 0.58] },
    );
  }
  D.txt(s, ['**First row:** never a touch, but the robot needs 95 cm at its side. In a narrow corridor it freezes.', '**First column:** the person who does not see the robot. Expecting help is dangerous here.', 'So estimate r while driving, and keep the ability to stop for the case r = 0.'], { x: 0.6, y: 5.15, w: 12.13, h: 1.25, fontSize: 17.5, paraSpaceAfter: 5 });
  src(s, 'Own calculation. A gap of 42 cm is what both want', 0.6, 6.47);

  s = D.deep(
    'E2.G4',
    'Text left',
    'Two at a narrow door: a small game',
    [
      'In a **game** the result depends on what both do.',
      'The numbers are lost seconds that we chose. Both go: each loses 5. Both wait: 2. One goes: the other one loses 1.',
      '“Cart first” and “person first” are stable: neither gains by changing alone. This is a **Nash equilibrium**.',
      'Both are fine. The problem is to agree on **one**.',
    ],
    `COORDINATION GAME
Rows: the cart. Columns: the person. Each cell: (cart, person).

TWO PURE EQUILIBRIA: (go, wait) and (wait, go).

A THIRD ONE, with chance: both go with probability p so that the other one does not care. For the person: going gives −5p + 0(1−p), waiting gives −1p − 2(1−p). Equal for p = 1/3.
Then both go in 1/9 of the cases (11%), both wait in 4/9 (44%), and exactly one goes in 4/9 (44%). On average each loses 1.67 s, more than the one who waits politely in the good results. After three rounds of trying, 17% still have not solved it.
That is the dance, as a number.

WHAT ENDS IT: whoever shows a decision FIRST and visibly changes the game. If the cart stops at the side with a light, the best answer of the person is "go", with certainty. Game theory calls the first one the leader (Stackelberg game). So a polite robot can lead: it leads by waiting.

A rule such as "people first at doors" does the same without any talking.`,
  );
  D.table(
    s,
    [
      ['', 'person goes', 'person waits'],
      ['**cart goes**', '−5, −5', '**0, −1**'],
      ['**cart waits**', '**−1, 0**', '−2, −2'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [2.2, 2.4, 2.43], fs: 20, rowH: [0.5, 0.7, 0.7] },
  );
  D.txt(s, 'First number: the cart. Second: the person. Bold: stable.', { x: 5.7, y: 3.42, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  D.txt(s, 'Without a sign, each goes with probability p:', { x: 5.7, y: 3.95, w: 7.03, h: 0.38, fontSize: 17 });
  formula(s, 'E2_eq_door', null, 5.7, 4.4, 7.03, 0.72, { fs: 20 });
  D.card(s, 5.7, 5.25, 7.03, 1.2);
  D.txt(s, 'Then exactly one goes in only 44% of the cases. **If the cart shows “I wait” first, it is 100%.**', { x: 5.95, y: 5.25, w: 6.55, h: 1.2, fontSize: 18, valign: 'middle' });
  src(s, 'Own example with chosen numbers', 5.7, 6.52, 7.03);

  s = D.deep(
    'E2.G4',
    'Title only',
    'Planning with the answer of the person inside',
    null,
    `THE NESTED PROBLEM
u_R: what the robot does. u_H: what the person does. x: where both are. R_R and R_H: how good the result is for each. The star: the best choice.

IN WORDS: the robot chooses the action whose consequences are best AFTER the person has answered. The person is modelled as somebody who chooses the own best answer.

SADIGH AND COLLEAGUES (2016) solved it for a car. R_H was learned from recorded drives (inverse reinforcement learning, E2.G1). In a driving simulator with 10 people the car moved in front of the person so that the person slowed down, and rolled back at a crossing so that the person went first. Compared with a car that only avoids, the people did change their behaviour in the planned direction.

FISAC AND COLLEAGUES (2019) plan on two levels: a coarse game over a long time, and a fine plan for the next moments with the value of the game as its goal.

WHAT MAKES IT HARD: people do not optimise, they differ, they learn. The calculation grows quickly with the number of people. And R_H is a guess that nobody can look at directly.

LITERATURE WORDS: interaction-aware planning, Stackelberg game, theory of mind.`,
  );
  formula(s, 'E2_eq_game', null, 0.6, 1.4, 12.13, 1.0, { fs: 21 });
  D.txt(s, '**u:** action of the robot (R) or the human (H). **R:** how good the result is for this one. **x:** the situation. The best answer of the person stands inside the plan of the robot.', { x: 0.6, y: 2.5, w: 12.13, h: 0.7, fontSize: 17.5 });
  D.table(
    s,
    [
      ['What the robot thinks', 'What it does well', 'What goes wrong'],
      ['The person ignores me', 'keeps a distance in empty rooms', 'freezes in a crowd, misses offers'],
      ['The person answers my action', 'makes clear offers, merges into a crowd', 'pushes, if the model is too optimistic'],
      ['We both think about each other', 'explains bargaining at a door', 'heavy calculation'],
    ],
    { x: 0.6, y: 3.35, w: 12.13, colW: [3.7, 4.33, 4.1], fs: 17.5, rowH: [0.48, 0.62, 0.62, 0.62] },
  );
  D.txt(s, 'In a driving simulator (10 people) a car planned like this. People slowed down or drove first, as intended.', { x: 0.6, y: 5.85, w: 12.13, h: 0.4, fontSize: 17 });
  src(s, `Sources: ${cites('sadigh2016', 'fisac2019')}`, 0.6, 6.45);

  s = D.deep(
    'E2.G4',
    'Title only',
    'A robot that can influence people needs limits',
    null,
    `LIMITS OF INFLUENCE
As soon as the reaction of people is part of the plan, "drive at people so that they jump aside" becomes a possible plan, and often a fast one. The optimiser does not know that this is rude. It is told only what stands in its cost.

FOUR RULES for a project
1. SAFETY OUTSIDE THE GAME. Stopping in time is a hard condition for the worst case r = 0. It is the job of a separate, tested safety function that knows nothing about the model of the person (E3).
2. THE LOSS OF THE PERSON COUNTS in the cost of the robot: steps to the side, waiting, detours. Test it by asking who does the work: the share c of E2.G4, slide 1.
3. OFFERS YES, TRICKS NO. Showing "I wait" is information. Pretending to drive on so that people stop is a trick. A simple test: would the robot still do it if the person knew why?
4. WATCH THE EFFECT OVER TIME. People learn. If they learn that the cart always gives way, they stop looking. If they learn that it pushes, they avoid the library. Data must be collected again when the robot changes.

THE LAST POINT IS A STATISTICAL ONE: the distribution of the data depends on the policy of the robot. Offline tests with old recordings of people cannot show how people answer to a new planner. Simulations with reacting people help, and a study with people decides.`,
  );
  rows(
    s,
    [
      ['Safety first', 'A separate, tested safety function stops the robot in time, even if the person does nothing. It stands outside the game.', 'B03A2E'],
      ['Count their loss', 'Steps to the side, waiting and detours of people belong into the cost of the robot.', X.A],
      ['Offers, no tricks', 'Would the robot still do it if the person knew the reason?', X.T],
      ['Measure again', 'People learn. A new behaviour of the robot makes old recordings of people outdated.', X.S],
    ],
    0.6, 1.4, 12.13, 0.86, 0.13, 3.0, { f1: 19, f2: 18 },
  );
  D.card(s, 0.6, 5.5, 12.13, 0.9, { fill: X.DK });
  D.txt(s, 'Without the second rule, “drive at people until they jump” is a good plan for the optimiser.', { x: 0.9, y: 5.5, w: 11.5, h: 0.9, fontSize: 19, color: X.W, valign: 'middle' });

  // ──────────────── G5
  s = D.deep(
    'E2.G5',
    'Title only',
    'Numbers for “it moves well among people”',
    null,
    `METRICS
This item lists what research groups measure, and what each number hides.

FRANCIS AND 30 OTHER AUTHORS wrote guidelines (ACM Transactions on Human-Robot Interaction, 2025) with eight principles: safety, comfort, legibility, politeness, social competency, understanding other agents, proactivity, and responsiveness to the context.

THE TABLE goes from easy to hard.
TIME TO COLLISION: if the two move towards each other on one line, it is the gap divided by the closing speed. In the plane this is wrong, because two who pass each other never collide. There calculate as in E2.G3: the first time t ≥ 0 at which |p − (v − v_person) t| equals the sum of the radii. If there is no such time, the value is infinite.
SHARE OF TIME IN THE PERSONAL SPACE needs a radius, so report the radius.
WORK OF OTHERS: compare the way of the person with the way without the robot. In a simulation that is easy. In reality you need many passes without the robot as a comparison.
QUESTIONNAIRE: only a person knows it.

WHICH PRINCIPLE BELONGS TO WHICH ROW? Safety: smallest gap, time to collision. Comfort: time inside the personal space, questionnaire. Politeness: extra way of the people. Legibility: ask at which moment people knew the goal. For social competency, understanding others, proactivity and the context there is no simple number; they need scenes and judges.

COMPARE METHODS FAIRLY: the same scenes, the same people model, several starts, intervals (B2.G25 and C3 show how). And always report success and time together with comfort: a robot that never leaves its room keeps every distance and does no work. (In the points of our exercise a situation that the cart never reaches counts 0. There standing still does not pay.)`,
  );
  D.table(
    s,
    [
      ['Measure', 'What it says', 'What it hides'],
      ['arrived, time, length', 'the work was done', 'how people felt'],
      ['smallest gap', 'the worst moment', 'one bad second or a bad minute?'],
      ['time to collision', 'gap and speed together', 'that the person had long seen the robot'],
      ['time inside the personal space', 'how long it was close', 'the radius that somebody chose'],
      ['extra way of the people', 'who did the work', 'needs the way without the robot'],
      ['questionnaire', 'how it felt', 'what people did not dare to say'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.9, 3.8, 4.43], fs: 17.5, rowH: [0.48, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  D.txt(s, 'Eight principles from the guidelines of 2025: safety, comfort, legibility, politeness, social competency, understanding others, proactivity, and fitting the context.', { x: 0.6, y: 5.65, w: 12.13, h: 0.7, fontSize: 17.5 });
  src(s, `Source: ${cites('francis2025')}`, 0.6, 6.45);

  s = D.deep(
    'E2.G5',
    'Title only',
    'Large models in the corridor: state of December 2026',
    null,
    `VISION-LANGUAGE MODELS FOR SOCIAL NAVIGATION
WHY THEY ARE INTERESTING: "a queue", "a person with a white cane", "a birthday party" are situations, and pictures with text contain many of them.

WHAT WAS MEASURED: SocialNav-SUB (Munje and colleagues, Conference on Robot Learning 2025) shows scenes from real robot drives and asks questions about space, time and social meaning. The best model tested came close to people in some questions, and it was still below a simple rule-based program and below the agreement among people. The tested models (for example o4-mini and Gemini 2.0) are older than one year by now. Look for newer results before you repeat the sentence.

A SURVEY of June 2026 (Cai and colleagues) collects the attempts and argues for a HYBRID of a large model that understands the scene and a classical planner that drives. The numbers on the slide are ours: once per second or slower for the large model, because it needs that long, several times per second for the planner. The separate safety function is the advice of this course (C6.7). It is no third program beside the two: a line in the planner that says "too close, stop" is no protective device. It has its own sensor and its own tested way to the brakes, and E3 shows how its distance is calculated.

WHEN THE LARGE MODEL IS LATE, its rule is old. Give every rule a time at which it ends, and let the planner go back to its careful standard values.

WHY NOT LET THE MODEL DRIVE? Too slow for the fast loop, no guarantee, and it can invent a rule. C6 has the same division of work, and D3 has models that produce movements directly.

A GOOD PROJECT: 50 own pictures of your corridor, one question ("may the robot pass between these people?"), three friends as judges, one model, one simple rule. Count agreements.`,
  );
  {
    const q = [
      ['Large model', 'once per second or slower', ['“There is a queue at the desk.”', 'Sets the rules: side, distance, wait or go'], X.T],
      ['Planner', 'several times per second', ['Uses these rules as costs', 'Chooses the way and the speed'], X.A],
      ['Safety function', 'always, and separate', ['A tested protective device, no part of this program', 'Its distance comes from the risk assessment (E3)'], 'B03A2E'],
    ];
    q.forEach((r, i) => {
      const y = 1.4 + i * 1.12;
      box(s, r[0], r[1], 0.6, y, 3.4, 0.95, r[3], { fs: 19, fs2: 14.5 });
      D.card(s, 4.2, y, 8.53, 0.95);
      D.txt(s, r[2], { x: 4.45, y, w: 8.1, h: 0.95, fontSize: 17.5, valign: 'middle', paraSpaceAfter: 2 });
    });
  }
  D.txt(s, ['A survey from June 2026 argues for such a mix of a large model and a planner. The times and the separate safety function are our choice.', 'In the test SocialNav-SUB (2025) the best model was still **below a simple rule-based program**. Newer models may be better: check the date.'], { x: 0.6, y: 4.95, w: 12.13, h: 1.35, fontSize: 18, paraSpaceAfter: 7 });
  src(s, `Sources: ${cites('munje2025', 'cai2026')}`, 0.6, 6.45);

  // ──────────────── G6
  s = D.deep(
    'E2.G6',
    'Text left',
    'The smallest number of mistakes',
    [
      'This item shows how a program counts missing, wrong and extra words.',
      'It fills a table. Cell (i, j) holds the smallest number of mistakes between the first i words that were said and the first j words that were understood.',
      'Each cell needs only its three neighbours: above, left, and above left.',
      'The answer stands in the last corner: **3**. The coloured way back shows which mistakes they are.',
    ],
    `EDIT DISTANCE (Levenshtein distance), a standard example of dynamic programming.

THE THREE NEIGHBOURS
above: one more word was said, but nothing was understood: missing.
left: one more word was understood, but it was not said: extra.
above left: compare the two words. Same: no new mistake. Different: one wrong word.

THE FIRST ROW AND COLUMN are 0, 1, 2, … : all extra, all missing.

COST: for 8 × 8 words 64 cells. For two texts of 10,000 words 100 million, still no problem.

SEVERAL BEST WAYS can exist. Then the number is the same, but the sharing between wrong, missing and extra is not. So compare systems by the total.

THE SAME ALGORITHM compares genes, finds spelling suggestions and shows the difference between two versions of a program.

WORD ERROR RATE = 3/8 = 37.5%.`,
  );
  await pic(s, G + 'E2_slide25_topic3_wer.gif', 'Table of the edit distance between please bring the red book to my office and please bring red cook to my own office; the last cell is 3', { h: 3.95, cap: 'Green: same word. Orange: a mistake.' });
  formula(s, 'E2_eq_edit', null, 5.7, 5.72, 7.03, 0.88, { fs: 13 });

  s = D.deep(
    'E2.G6',
    'Title only',
    'What the word error rate hides',
    null,
    `FOUR REMARKS FOR A REPORT
1. LANGUAGE. In Turkish one word can carry what English says in three. "kitaplarımızdan" (from our books) and "kitaplarımızda" (in our books) differ in one letter. The word counts as completely wrong: 1 of 1. By letters it is 1 of 15, 6.7%. So for Turkish report the character error rate too, and never compare word error rates between languages.

2. MEANING. A wrong ending can be harmless or can turn the order round ("from the shelf", "to the shelf"). Count the actions of the robot.

3. SPEAKERS. Koenecke and colleagues (2020) tested five commercial systems with recordings from the United States: 35% for Black speakers, 19% for white speakers. Report the rate for groups of YOUR users, and the worst one, not only the mean. People whose speech is affected by an illness are often missing in the training data.

4. NUMBER OF RECORDINGS. 8 words tell nothing. Mistakes of one speaker belong together, so the number of speakers matters more than the number of words. Calculate an interval by drawing speakers again and again with replacement (bootstrap).

ROOM: test at the distance and in the noise of the real place (E2.G7).`,
  );
  D.table(
    s,
    [
      ['Question', 'Why it matters', 'What to report'],
      ['Which language?', 'In Turkish one wrong ending makes the whole word wrong: “kitaplarımızda” instead of “kitaplarımızdan”', 'also the rate for letters: here 1 of 15, 6.7%'],
      ['Which words?', 'a missing “the” changes nothing, “cook” for “book” changes everything', 'share of right actions'],
      ['Which speakers?', 'five programs: 35% errors for Black and 19% for white speakers (United States, 2020)', 'the rate for each group of your users'],
      ['How many speakers?', 'mistakes of one person belong together', 'number of people, and an interval'],
      ['Which room?', 'noise and distance', 'the real place, the real distance'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.4, 5.9, 3.83], fs: 17, rowH: [0.46, 0.85, 0.72, 0.72, 0.6, 0.6] },
  );
  D.txt(s, 'A rate without speakers, room and language is a number without a unit.', { x: 0.6, y: 5.75, w: 12.13, h: 0.4, fontSize: 18, bold: true });
  src(s, `Source: ${cites('koenecke2020')}`, 0.6, 6.45);

  // ──────────────── G7
  s = D.deep(
    'E2.G7',
    'Title only',
    'Decibels, eight microphones, and the echo',
    null,
    `HEARING AT A DISTANCE
This item calculates the 1.8 metres of the main slide and shows what several microphones can win.

THE FORMULA: r is the distance, 60 dB the level of a normal voice at 1 m (our assumption). Twice the distance: 20 log10(2) = 6.02 dB less.
VOICE EQUALS NOISE at 55 dB: 60 − 20 log10(r) = 55, r = 10^(5/20) = 1.78 m.

SEVERAL MICROPHONES: the program shifts the signals in time so that the voice from one direction fits together (beamforming). The voice adds up in step, noise that is different in each microphone does not. If the noise in all microphones is equally strong and independent, M microphones win 10 log10(M) dB: 9.03 dB for eight. Then r = 10^((5 + 9.03)/20) = 5.03 m.

WHY REALITY IS WORSE
- The noise in a room is similar in microphones that are close together, above all for low tones.
- In a room the echo does not fall with 1/r². From some distance on ("critical distance", often one or two metres in a normal room) the echo is louder than the direct voice. Driving closer makes the direct voice stronger against both, the noise and the echo.
- More microphones can win more than eight: 16 win 12 dB in the simple model, as much as coming from 4 m to 1 m. But a cart has little room, and they share its noise.
- Recognition needs more than "voice = noise". Many systems want 10 dB more or better.
- The motors and fans of the robot sit beside the microphones.

SO THE ROBOT SHOULD COME CLOSER, stop its fan while it listens, and offer a second channel.`,
  );
  formula(s, 'E2_eq_snr', '**r:** distance in metres. 60 dB: a normal voice at 1 metre (our assumption).', 0.6, 1.4, 12.13, 1.0, { fs: 24, split: 5.8, size: 17.5 });
  big(s, 0.6, 2.65, 3.85, '1.8 m', 'one microphone: voice as loud as the noise of 55 dB', X.A, 1.5);
  big(s, 4.74, 2.65, 3.85, '+9 dB', 'from eight microphones, if their noise is independent', X.T, 1.5);
  big(s, 8.88, 2.65, 3.85, '5.0 m', 'eight microphones in this simple model', X.OK, 1.5);
  D.txt(s, ['**Beamforming:** the program shifts the eight signals so that the voice from one direction adds up, and the noise does not.', 'In a real room the gain is smaller. The microphones hear similar noise, and the walls send an **echo** that does not get weaker with distance in the same way. From a certain distance the echo is louder than the voice itself.', 'Coming from 4 metres to 1 metre wins **12 dB**, more than the eight microphones.'], { x: 0.6, y: 4.4, w: 12.13, h: 1.95, fontSize: 18, paraSpaceAfter: 8 });
  src(s, 'Own calculation, without echo', 0.6, 6.45);

  // ──────────────── G8
  s = D.deep(
    'E2.G8',
    'Text left',
    'Learn from 19 questions when to ask',
    [
      'This item turns “I am 80% sure” into a rule with a guarantee.',
      'Collect n = 19 requests for which the right answer is known. For each one write down the **score**: 1 minus the probability that the program gave to the right answer. A large score is a bad surprise.',
      'In 90% of the cases the right answer should be among those that we keep, so ε = 0.1. Take the 18th smallest score: (19 + 1) × 0.9 = 18. Here it is **0.67**.',
      'For a new request keep every answer whose score is not above 0.67.',
    ],
    `CONFORMAL PREDICTION
The probability of a language model is often too high or too low. Conformal prediction does not trust it. It only uses it to SORT, and it measures on known examples how far down the list one has to go.

STEPS
1. n examples from the real use, with right answers.
2. Scores: 1 − p(right answer).
3. q̂ = the ⌈(n+1)(1−ε)⌉-th smallest score. Here ⌈20 × 0.9⌉ = 18.
4. New request: set = all answers with 1 − p ≤ q̂.
5. One answer in the set: act. Several: ask, and offer exactly these. None: no answer is probable enough, ask openly.

THE SCORES in the chart are invented: ${N.conformal.scores.join(', ')}. They are rounded; we assume that the exact scores are all different.

KNOWNO (Ren and colleagues 2023) uses this for a robot with a language model as planner: the possible next steps are the answers of a multiple-choice question.

SMALLEST n: for ε = 0.1 at least 9, because ⌈(n+1) × 0.9⌉ must not be larger than n. With fewer examples the border is infinite, and the robot must keep every answer.\n\nTHE RULE FOR THE SCORE must be fixed before you look at the examples.`,
  );
  formula(s, 'E2_eq_conf', null, 5.7, 1.35, 7.03, 0.75, { fs: 17 });
  bars(s, N.conformal.scores.map((_, i) => String(i + 1)), [['score', N.conformal.scores, X.S]], 5.7, 2.2, 7.03, 3.45, { title: 'The 19 scores, sorted', values: false, max: 1, unit: 0.25, fmt: '0.00', cfs: 13, gap: 35, xt: 'Rank', alt: 'Nineteen bars from 0.08 to 0.77; the 18th has the height 0.67' });
  D.card(s, 5.7, 5.72, 7.03, 0.72);
  D.txt(s, 'Border: the 18th score, 0.67. Keep answers with a probability of **at least 33%**.', { x: 5.95, y: 5.72, w: 6.55, h: 0.72, fontSize: 17, valign: 'middle' });
  src(s, `Method: ${cites('angelopoulos2023')}. Invented scores`, 5.7, 6.5, 7.03);

  s = D.deep(
    'E2.G8',
    'Title only',
    'What the guarantee says, and what it does not say',
    null,
    `THE GUARANTEE
If the 19 examples and the new request come from the same source in random order (exchangeable), the right answer is in the set with at least 1 − ε, and at most 1/(n+1) more (this upper limit needs scores without ties). Here: between 90% and 95%.

IT IS AN AVERAGE over many possible sets of examples. ONE set of 19 examples has its own fixed rate, and we do not know it. For the average the random order is enough. How far the single sets lie apart needs more: the examples and the new request are INDEPENDENT draws from the same source, the scores have no ties, and the program and the rule for the score were fixed before. Then the rates of many such sets follow a beta distribution, Beta(18, 2): nine of ten lie between 77% and 98%. With 200 examples between 86% and 93%. Nineteen requests of one person on one morning are not independent, and the rates can lie much further apart. So collect more than 19.

IT DOES NOT SAY that the robot is right in 90% of the cases in which it acts. The 90% count all requests, also those in which it asks. How often it is right when only one answer is left must be counted separately.

IT DOES NOT SAY that the set is right in 90% of the cases for each KIND of request. It can be 99% for books and 60% for a rare wish. Whoever speaks with an accent that is not in the examples may get a worse rate. Calibrate for groups if you know them.

IT BREAKS when the use changes: a new library, a new season, a new version of the model. Calibrate again.

THE THIRD ROW, an empty set, is useful: nothing fits well enough. Ask an open question.

CHECK THE ROWS: 1 − 0.80 = 0.20 ≤ 0.67 yes, 1 − 0.15 = 0.85 no. 1 − 0.55 = 0.45 and 1 − 0.35 = 0.65 yes, 1 − 0.10 no. 1 − 0.30 = 0.70 no.`,
  );
  D.table(
    s,
    [
      ['Probabilities of the program', 'Answers with p ≥ 0.33', 'What the robot does'],
      ['A 80%, B 15%, C 5%', 'A', 'acts'],
      ['A 55%, B 35%, C 10%', 'A and B', '“A or B?”'],
      ['A 30%, B 28%, C 22%, D 20%', 'none', 'an open question: “What is it for?”'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.6, 3.4, 4.13], fs: 18, rowH: [0.48, 0.55, 0.55, 0.55] },
  );
  formula(s, 'E2_eq_confcov', 'Here: between 90% and 95%, if examples and new requests come from the **same source** and no two scores are equal.', 0.6, 3.7, 12.13, 1.05, { fs: 21, split: 7.4, size: 17 });
  D.txt(s, ['- It is an average. With 19 **independent** examples the rate of one collection lies mostly between 77% and 98%, with 200 between 86% and 93%.', '- It counts all requests together. For rare wishes, or when the robot acts alone, the rate can be lower.', '- A new library needs new examples.'], { x: 0.6, y: 4.95, w: 12.13, h: 1.4, fontSize: 17.5, paraSpaceAfter: 5 });
  src(s, `Sources: ${cites('ren2023', 'angelopoulos2023')}. Shares: own calculation`, 0.6, 6.45);

  // ──────────────── G9
  s = D.deep(
    'E2.G9',
    'Text left',
    'Which door? Bayes with a stick',
    [
      'This item calculates how a robot reads a wish.',
      'Three doors lie 35° to the left, 5° to the right and 60° to the right. The stick points 20° to the left.',
      'Assumption: people point roughly to their goal. The closer the angle, the more probable. The number **k** says how exact the person is; here 6.',
      'One look: door A 59%, door B 41%. After five equal looks: 86% and 14%.',
    ],
    `THE CALCULATION
Weight of a door = e^(6 cos(angle between stick and door)).
A: angle 15°, e^(6 × 0.966) = 328.8. B: angle 25°, e^(6 × 0.906) = 229.9. C: angle 80°, e^(6 × 0.174) = 2.8.
Divide by the sum 561.6: 58.5%, 40.9%, 0.5%. Start: all doors equally probable.

A SECOND LOOK multiplies again: 67% and 33%. Third: 75% and 25%. Fifth: 86% and 14%.

CAREFUL: five looks in one second are not five independent looks. The hand has not moved in between, so the program becomes sure too fast. Use a slower rate or a smaller k.

CHOOSING k: large k for a steady hand, small k for a tremor. It can be learned for each person: measure how the stick points when the goal is known. A k that is too large makes the robot sure of the wrong door.

THE GENERAL FORM uses the cost of the way instead of an angle: P(action | goal) is proportional to e^(−extra cost). It is the observer of E2.G2.

ADD A GOAL "something else" with a constant weight. In our formula the weight of a door goes from e^6 = 403 (exact direction) to e^(−6) = 0.002 (opposite direction). A constant weight of 100 is what a door gets at an angle of 40 degrees. So if no door lies within 40 degrees of the stick, "something else" is the most probable goal. The number belongs to this formula. Measure how people point before you choose it.`,
  );
  formula(s, 'E2_eq_goal', null, 5.7, 1.35, 7.03, 0.85, { fs: 19 });
  bars(s, ['1 look', '2 looks', '3 looks', '5 looks'], [['door A (35° left)', ['1', '2', '3', '5'].map((k) => Math.round(N.doors['after ' + k].A * 100)), X.S], ['door B (5° right)', ['1', '2', '3', '5'].map((k) => Math.round(N.doors['after ' + k].B * 100)), X.A]], 5.7, 2.3, 7.03, 4.1, { title: 'How probable is each door? (%)', max: 100, unit: 25, alt: 'Door A rises from 59 to 67, 75 and 86 percent, door B falls from 41 to 33, 25 and 14 percent' });
  src(s, 'Own example. Door C stays below 1%', 5.7, 6.5, 7.03);

  s = D.deep(
    'E2.G9',
    'Title only',
    'Help before the goal is known',
    null,
    `TWO WAYS TO HELP
PREDICT, THEN HELP: wait until one goal is probable enough, then add help towards it. Dragan and Srinivasa (2013, "A policy-blending formalism for shared control") describe it as mixing (blending) with an arbitration: how the share of the robot grows with its confidence. Weakness: with two similar goals the robot waits for a long time and helps only at the end.

HELP FOR ALL GOALS AT ONCE: choose the action whose expected remaining cost is smallest over ALL goals, each with its probability. Q_g(x, a) is the cost that remains for goal g if we do a now. Javdani and colleagues (2015, 2018) call it hindsight optimisation: it calculates as if the goal became known right after this step.

THE EXAMPLE: two cups, 12 degrees to the left and to the right of straight ahead, both 50%. One unit of movement towards either of them contains cos(12°) = 0.98 forward and ±sin(12°) = 0.21 to the side. AS A CALCULATION: let u_A and u_B be the two movements, and take the squared distance to them as the cost, Q_A = |a − u_A|² and Q_B = |a − u_B|². The mean of both costs is smallest for the mean of both movements, a = (u_A + u_B)/2. The sideways parts cancel, and 0.98 forward is left. With another cost the best action need not be the mean: if a pillar stands exactly between the cups, the mean is the worst choice.

EXACT SOLUTION: a planning problem with a hidden state (POMDP, partially observable Markov decision process). The exact version would also move in order to LEARN the goal. The approximation does not: it never asks and never tests.

WHAT PEOPLE THINK about it differs: some like more help, some want the control (E2.4). So measure both.`,
  );
  D.card(s, 0.6, 1.4, 5.95, 2.7);
  D.txt(s, ['**First guess, then help**', 'The robot waits until one goal is probable enough. Two cups close together: it is at 50% for a long time and does **nothing**.'], { x: 0.88, y: 1.55, w: 5.4, h: 2.4, fontSize: 19, paraSpaceAfter: 8 });
  D.card(s, 6.78, 1.4, 5.95, 2.7);
  D.txt(s, ['**Help for all goals at once**', 'Both cups lie ahead, one 12° to the left, one 12° to the right. Of 10 cm straight ahead, 9.8 cm count for **each** cup. It can help **at once**.'], { x: 7.06, y: 1.55, w: 5.4, h: 2.4, fontSize: 19, paraSpaceAfter: 8 });
  formula(s, 'E2_eq_hind', '**g:** a goal, P(g): its probability. **a:** an action.\n**Q:** the cost that still lies ahead for goal g after action a', 0.6, 4.3, 12.13, 1.2, { fs: 24, split: 5.4, size: 17 });
  D.txt(s, 'The robot takes the action that is cheapest on average over all goals. The sideways decision stays with the person until it is clear.', { x: 0.6, y: 5.65, w: 12.13, h: 0.7, fontSize: 18 });
  src(s, `Sources: ${cites('dragan2013blend')}, “A policy-blending formalism”; ${cites('javdani2018')}. Own example`, 0.6, 6.45);

  s = D.deep(
    'E2.G9',
    'Title only',
    'Five mistakes in programs that share control',
    null,
    `FIVE MISTAKES
1. ECHO: the evidence must come from the input of the person. The movement of the arm already contains the help of the robot. In formulas: use u_person in the likelihood, not u.

2. NO "SOMETHING ELSE": probabilities always add up to 1 over the list. If the true goal is missing, the listed goals share the 100% among them. If one of them fits a little better than the others, it can climb close to 100% with every look, although it fits badly. Look at the size of the likelihood as well as at the ratio. The weight for "something else" must fit the scale of the other likelihoods (see E2.G9, first slide).

3. COUNTING THE SAME LOOK MANY TIMES: see the slide before. 50 samples per second of a hand that rests are one look.

4. A SUDDEN SWITCH: when the most probable goal changes, the help jumps to the other side. A limit for the share alpha is not enough: with a constant share of 0.7 the help can still jump from full left to full right. Limit how fast the help itself may change, or mix the help over all goals.

5. THE PERSON ADAPTS: people learn what the helper does and steer differently, for example with less effort or against a push that they expect. So a model that was learned without help is wrong with help. It is the same effect as in E2.G4.

TEST with recorded inputs first, then with a person in a simulation. A real arm comes last, and with nobody within its reach: the person sits outside with the stick, and a separate, tested protective stop watches the area (E3). An emergency stop comes in addition and replaces nothing; a low speed alone protects nobody. An arm that carries or touches the person who steers is no project for a course.

THE THEORY of stability with a person in the loop is in the literature on passivity (E2.G11).`,
  );
  D.table(
    s,
    [
      ['Mistake', 'What you see', 'Repair'],
      ['The robot listens to its own movement', 'it becomes sure without reason', 'use only the stick as evidence'],
      ['The list has no “something else”', 'it can get 99% sure of a wrong goal', 'one more goal, with a weight that fits'],
      ['One long look counted fifty times', 'sure after a tenth of a second', 'fewer looks, or a smaller k'],
      ['The goal changes suddenly', 'the arm jerks to the other side', 'let the help itself change slowly, with its direction'],
      ['The person gets used to the help', 'the model fits no longer', 'measure again with the help switched on'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.3, 3.7, 4.13], fs: 17.5, rowH: [0.48, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.card(s, 0.6, 5.5, 12.13, 0.85);
  D.txt(s, 'Test first with recorded signals, then in a simulation. A real arm comes last, with **nobody within its reach** (E3).', { x: 0.88, y: 5.5, w: 11.6, h: 0.85, fontSize: 18, valign: 'middle' });

  // ──────────────── G10
  s = D.deep(
    'E2.G10',
    'Text left',
    'Five carts are not five working carts',
    [
      'This item adds chance to the simple formula.',
      'Time alone (80 s) and time with help (20 s) vary by chance. A cart that calls while the person is busy waits in a queue.',
      'With 5 carts the person is busy 80% of the time, and on average 3.2 carts are working. With 8 carts: 97% and 3.9.',
      'The calculation is the queue of the operator from **C6.G10**, here with few robots that all stop calling while they wait.',
    ],
    `A QUEUE WITH FEW CUSTOMERS (machine repair model)
N carts, one helper, exponential times with means 80 s and 20 s, ratio ρ = 20/80 = 0.25. The probability that n carts need help is proportional to N!/(N−n)! × ρ^n.

FOR N = 5: weights 1, 1.25, 1.25, 0.94, 0.47, 0.12, sum 5.02. The helper is idle with probability 1/5.02 = 20%, busy 80%. Working carts on average = busy share × 80/20 = 0.80 × 4 = 3.2. At one moment all five can work: this is the 20% of the time in which the helper is idle.

THE LIMIT for large N: busy 100%, 4 working carts. More carts only make the queue longer.

LITTLE'S LAW (Little 1961) gives the waiting time from the length of the queue. C6.G10 uses it for a hotel with rare calls.

WHAT THE MODEL LEAVES OUT
- The helper needs time to understand a new scene.
- Calls come together: when the lift stops, all carts call. Then the independent times of the model are wrong, and the queue is much longer.
- A person at 97% has no break. A usual planning value in service work is far lower, and people need reserves for the unusual case.

Olsen and Goodrich (2003) call the time alone NEGLECT TIME and the number of robots FAN-OUT.`,
  );
  bars(s, ['1', '2', '3', '4', '5', '6', '8', '10', '12'], [['busy', [1, 2, 3, 4, 5, 6, 8, 10, 12].map((q) => Math.round(N.helper[q].busy)), X.A]], 5.7, 1.3, 7.03, 4.15, { title: 'How busy is the helper? (% of the time)', max: 120, unit: 40, xt: 'Carts for one helper', alt: 'Bar chart: 20, 38, 55, 69, 80, 88, 97, 99 and 100 percent for 1 to 12 carts' });
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  D.txt(s, 'Longer time alone helps the most: 800 s instead of 80 s raises the limit from 4 to **40** working carts.', { x: 5.95, y: 5.6, w: 6.55, h: 0.8, fontSize: 17, valign: 'middle' });
  src(s, `Own calculation. ${cites('olsen2003', 'little1961')}`, 5.7, 6.5, 7.03);

  // ──────────────── G11
  s = D.deep(
    'E2.G11',
    'Text left',
    'A wall that you can feel',
    [
      'This item shows why forces from a computer can start to swing.',
      'A motor pushes against the hand as soon as the stick enters a forbidden area. The force grows with the depth, like a spring: F = K · x.',
      'The computer calculates this force again and again. Between two calculations it stays the same, although the hand moves.',
      '1,000 times per second the wall feels firm. 100 times per second the same wall **kicks**: the swing grows.',
    ],
    `HAPTICS is the technique of making things felt by forces and vibrations.

WHERE THE ENERGY COMES FROM: when the hand goes in, the force is a little too small, because it belongs to a position a moment ago. When the hand comes out, the force is a little too large. In each swing the wall gives back more energy than it got.

THE CONDITION (Colgate and Schenkel 1997): b > K T/2 + |B|. b is the damping that the device has physically (N s/m), K the stiffness of the wall (N/m), T the time between two calculations (s), B a damping that is programmed. It is a condition for PASSIVITY: the device never gives out more energy than it got. If it holds, the wall never starts to swing by itself, whatever hand holds it (as long as the hand does not push energy in on purpose). If it does not hold, the wall may still be calm in some hands.
PASSIVE IS NOT THE SAME AS SAFE. A strong spring is passive too, and it can hurt. How large forces and speeds may be is a separate question (E3). So nobody tries with the own hand whether a wall kicks: calculate first, then simulate, then let the device push against a block and not against a finger.

NUMBERS with b = 1 N s/m and B = 0: T = 1 ms gives K < 2,000 N/m. T = 10 ms gives K < 200 N/m. The wall of the animation has 800 N/m: allowed in the first case, too stiff in the second. At the end of the 0.9 seconds the swing is 3 mm in the first run and 102 mm in the second.

SO HAPTIC DEVICES usually calculate about 1,000 times per second.`,
  );
  await pic(s, G + 'E2_slide37_topic4_wall.gif', 'A finger pushes against a virtual wall. With 1,000 calculations per second the movement calms down, with 100 it swings more and more', { h: 4.0, cap: 'Own simulation, wall of 800 newtons per metre.' });
  formula(s, 'E2_eq_pass', '**b:** damping of the device. **T:** time between two calculations. **B:** programmed damping', 5.7, 5.65, 7.03, 0.85, { fs: 17, split: 2.3, size: 14 });
  src(s, `Condition: ${cites('colgate1997')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E2.G11',
    'Title only',
    'What such walls are good for, and why delay is worse',
    null,
    `VIRTUAL FIXTURES
Rosenberg (1993) called them virtual fixtures: like a ruler for a pen, but made of forces. Two kinds: a border that the tool must not cross, and a guide that holds it on a line. The person always feels the help, and that answers the question from E2.4 how a machine can show that it helps.

THE RANGE OF A DEVICE goes from "nothing is there" (light, no friction) to "a hard wall". Colgate and Brown (1994) call the distance between the two the Z-width. More physical damping b in the device makes harder walls possible and free movement heavier. Programmed damping B does not do the same: |B| stands on the other side of the condition. With b = 1 N s/m and T = 1 ms the border is 2,000 N/m without it, and only 800 N/m with B = 0.6 N s/m. A fast loop helps both ends of the range.

FORCES THROUGH A SLOW LINE: the hand is here, the wall is there. The force comes back late, so it pushes when the hand has turned already. It is the same mistake as with the late calculation, only much larger: but it is another system and needs another formula. Our calculation: a handle of 0.12 kg with the damping 1 N s/m stays connected to a spring that pushes AND pulls, and the force of the spring comes back D seconds late. The border is K = b w / sin(w D) with tan(w D) = b / (m w), and w is the smallest solution, with w D between 0 and π/2. For D = 0.3 s this gives K = 4.2 N/m, for D = 0.05 s 21 N/m. A stiffer spring swings up. At 4.2 N/m a push of 1 N moves it by 24 cm.
A WALL ONLY PUSHES. The same border holds for small movements at a wall as long as something presses the handle into it all the time, for example a constant push. A handle that nobody presses bounces off and flies away, above the border and below it: we simulated both. A real hand adds its own mass, spring and damping, so it has another border.
Anderson and Spong (1989) found a way to send mixtures of force and speed (wave-like quantities) that cannot create energy for a constant delay. The wall then feels softer.

SO IN PRACTICE: show contact by light or sound, let the robot on the other side give way by itself, and send goals. E7 shows it for surgery.`,
  );
  D.table(
    s,
    [
      ['Use', 'Example', 'What the person feels'],
      ['a border', 'the tool must not enter a certain area', 'a wall'],
      ['a guide', 'draw a straight line', 'a soft pull towards the line'],
      ['a message', '“the robot is correcting you”', 'a vibration'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [2.6, 5.4, 4.13], fs: 18, rowH: [0.48, 0.58, 0.58, 0.58] },
  );
  D.txt(s, 'They are called **virtual fixtures**: a ruler made of forces.', { x: 0.6, y: 3.85, w: 12.13, h: 0.72, fontSize: 18.5 });
  D.card(s, 0.6, 4.75, 12.13, 1.55, { fill: 'FCE9E4' });
  D.txt(s, ['**Through a slow line it becomes much harder.** Press our small handle against a wall whose force comes 0.3 s late: above about 4 N/m it swings up. This is very soft.', 'So the far robot gives way by itself, and the person gets a light or a sound instead of the full force.'], { x: 0.88, y: 4.75, w: 11.6, h: 1.55, fontSize: 18, valign: 'middle', paraSpaceAfter: 5 });
  src(s, `Sources: ${cites('rosenberg1993', 'colgate1994', 'anderson1989')}. Delay: own calculation`, 0.6, 6.45);

  // ──────────────── G12
  s = D.deep(
    'E2.G12',
    'Title only',
    'Orders without favourites',
    null,
    `BALANCED ORDERS
This item helps to plan the order and the number of people.

CARRY-OVER: the second experience is judged with the first one still in the head. Learning, tiredness, boredom and comparison all work in this way.

WILLIAMS (1949) gave a recipe for an even number n of versions. First row: 1, 2, n, 3, n−1, 4, … For n = 4: 1, 2, 4, 3. Every next row: add 1 to each number, and after n start again with 1. Result: each version once in each place, and each follows each other one exactly once. For an odd n one needs two such squares, so 2n rows.

CHECK THE TABLE with the class: which letter follows A? In the four rows: B, D, C, and A stands last once. Good.

WHAT IT CANNOT REPAIR: if late-after-early feels worse than early-after-late feels better, the two orders do not cancel (asymmetric carry-over). Look at the first experiences of all people alone: that is a small between study inside your within study. If the first experiences say something else than all together, write it.

REPETITIONS: each person can meet each version several times. That makes the answer of each person more exact. It does not replace people: 5 people with 20 rides each are 5 people.`,
  );
  {
    const L = [['1', '2', '4', '3'], ['2', '3', '1', '4'], ['3', '4', '2', '1'], ['4', '1', '3', '2']],
      col = { 1: X.S, 2: X.A, 3: X.T, 4: DAMB };
    L.forEach((r, i) => {
      D.txt(s, `row ${i + 1}`, { x: 0.6, y: 1.45 + i * 0.78, w: 0.95, h: 0.64, fontSize: 17, bold: true, valign: 'middle' });
      r.forEach((c, j) => box(s, c, null, 1.65 + j * 0.95, 1.45 + i * 0.78, 0.82, 0.64, col[c], { fs: 21 }));
    });
  }
  D.txt(s, ['**Recipe for an even number n of versions**', '1. First row: 1, 2, n, 3, n − 1, 4, … For n = 4: 1, 2, 4, 3.', '2. Every next row: add 1 to each number. After n comes 1 again.', 'Then each version stands once in every place, and each one follows every other one exactly once. For an odd n use two such tables.'], { x: 6.0, y: 1.42, w: 6.73, h: 2.95, fontSize: 18, paraSpaceAfter: 8 });
  D.txt(s, '**What the table cannot repair**', { x: 0.6, y: 4.75, w: 12.13, h: 0.4, fontSize: 19 });
  D.txt(s, ['- The effect of the first version on the second need not be the same in both directions. Look at the first ride of each person alone.', '- Five people with 20 rides each are still **five people**. More rides make each answer more exact, and they add nobody.'], { x: 0.6, y: 5.2, w: 12.13, h: 1.15, fontSize: 18, paraSpaceAfter: 5 });
  src(s, `Source: ${cites('williams1949')}`, 0.6, 6.45);

  s = D.deep(
    'E2.G12',
    'Title only',
    'How many people, in numbers',
    null,
    `NUMBER OF PEOPLE
d is the difference of the means divided by the spread between people. d_z is the mean difference divided by the spread of the DIFFERENCES. The within plan uses d_z.

HOW THEY BELONG TOGETHER, if both versions have the same spread between people: d_z = d / sqrt(2(1 − r)). r is the correlation between the two answers of one person. For d = 0.5: r = 0 gives 0.35, r = 0.5 gives 0.50, r = 0.8 gives 0.79. So the more a person's two answers go together, the more the within plan wins. The table assumes the same number for d and d_z, which is the case r = 0.5.

THE NUMBERS come from the noncentral t distribution (two-sided, 5%, chance of 80%), calculated in our script. Programs such as G*Power give the same.

HOW TO GET d BEFORE THE STUDY? From the smallest difference that would matter to somebody. Not from a pilot study with five people: its d is too inexact, and people tend to believe the large ones. And not from the wish.

A MORE HELPFUL QUESTION for small studies: "How exact will my result be?" With n people the interval has about ± 2 s/√n. With 12 people and a spread of 1 point: ± 0.6 points. Is that good enough for the decision? Then 12 people are enough.

TO GET FOUR PEOPLE MORE EXACT BY HALF you need four times as many people, because of the square root.`,
  );
  D.table(
    s,
    [
      ['Difference', 'Everybody tries both', 'Two groups, each'],
      ['large (0.8 spreads)', '15 people', '26 people, 52 together'],
      ['medium (0.5)', '34', '64, 128 together'],
      ['small (0.2)', '199', '394, 788 together'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [4.0, 4.0, 4.13], fs: 18.5, rowH: [0.5, 0.55, 0.55, 0.55] },
  );
  D.txt(s, 'Number of people for a chance of 80% to find the difference (two-sided t test, 5%). “Spread” is the standard deviation: of the differences in the first column, of the people in the second.', { x: 0.6, y: 3.65, w: 12.13, h: 0.65, fontSize: 16.5, color: X.G });
  D.txt(s, ['**Where does the size come from?** Ask: “Which difference would matter to a visitor?” Do not take it from a test with five people.', '**Another question for small studies:** how exact will the result be? With 12 people and a spread of 1 point the interval is about ±0.6 points.', 'Half the interval needs **four times** as many people.'], { x: 0.6, y: 4.5, w: 12.13, h: 1.8, fontSize: 18, paraSpaceAfter: 8 });
  src(s, `Own calculation. Names of the sizes: ${cites('cohen1992')}`, 0.6, 6.45);

  // ──────────────── G13
  s = D.deep(
    'E2.G13',
    'Title only',
    'How large, and how sure?',
    null,
    `SIZE AND INTERVAL
This item adds what a p-value leaves out.

d̄ (d with a bar): mean of the twelve differences, ${T.mean} points. s_d: their standard deviation, ${T.sd.toFixed(2)}. n = 12. t: a value from a table, 2.20 for n − 1 = 11 and 95%.
Half width: 2.20 × 1.00/√12 = 0.63. Interval: ${T.interval[0]} to ${T.interval[1]}.

HOW TO READ IT: if we repeated the study many times, about 95% of such intervals would contain the true mean. All values inside fit our data. The arrow may be worth 0.3 points or 1.5 points: a wide range, and that is the news of a small study.

THE SIZE WITHOUT A UNIT: d_z = 0.92, "large" in the words of Cohen. In a paper give both: the points, because a reader can imagine them, and d_z, because it can be compared.

ATTENTION, small studies that were published because they were "significant" show sizes that are too large on average. The next study is usually smaller. Plan with less.

THE t INTERVAL assumes that the mean behaves like a bell curve. With 12 answers from 1 to 7 that is acceptable, not perfect. The permutation test on the main slide does not need it.`,
  );
  formula(s, 'E2_eq_tint', '**d̄:** mean of the differences. **s:** their spread. **n:** number of people. **t:** 2.20, from a table for 12 people and 95%', 0.6, 1.4, 12.13, 1.2, { fs: 22, split: 6.3, size: 16.5 });
  {
    const x0 = 1.6, x1 = 11.7, px = (v) => x0 + ((x1 - x0) * (v + 0.5)) / 2.5, y = 3.75;
    D.line(s, x0, y, x1, y, { w: 2.5, color: X.INK });
    [-0.5, 0, 0.5, 1, 1.5, 2].forEach((v) => {
      D.line(s, px(v), y - 0.08, px(v), y + 0.08, { w: 2, color: X.INK });
      D.txt(s, String(v).replace('-', '−'), { x: px(v) - 0.4, y: y + 0.12, w: 0.8, h: 0.32, fontSize: 16, align: 'center' });
    });
    D.line(s, px(0), 2.85, px(0), y, { w: 2.5, color: X.G, dash: 'dash' });
    D.txt(s, 'no difference', { x: px(0) - 1.6, y: 2.8, w: 1.5, h: 0.32, fontSize: 15, color: X.G, align: 'right' });
    D.line(s, px(T.interval[0]), 3.3, px(T.interval[1]), 3.3, { w: 9, color: X.S });
    D.dot(s, px(T.mean) - 0.14, 3.16, 0.28, X.T);
    D.txt(s, `**${T.mean}** points, 95% interval **${T.interval[0]} to ${T.interval[1]}**`, { x: px(0.5) - 0.6, y: 2.75, w: 5.6, h: 0.35, fontSize: 17, color: X.INK });
    D.txt(s, 'Points in favour of the early arrow', { x: x0, y: 4.24, w: x1 - x0, h: 0.32, fontSize: 15, color: X.G, align: 'center' });
  }
  D.txt(s, ['The arrow may be worth 0.3 points or 1.5 points. **Both fit the data.** The interval says it, the p-value does not.', 'The size without a unit is d = mean / spread = 0.92/1.00 = **0.92**. Give both in a report: the points for the reader, d for the comparison with other studies.', 'Small studies that were published because they were “significant” show effects that are too large on average.'], { x: 0.6, y: 4.7, w: 12.13, h: 1.7, fontSize: 17.5, paraSpaceAfter: 6 });
  src(s, 'Own calculation with invented answers', 0.6, 6.5);

  s = D.deep(
    'E2.G13',
    'Title only',
    'Which test?',
    null,
    `CHOOSING A TEST
START WITH TWO QUESTIONS: did each person try all versions (within) or not (between)? Is the answer a number with even steps, a rank, or yes/no?

EVERY TEST HAS A CONDITION.
- Permutation test with signs: without an effect, plus and minus are equally probable for each person (a coin decided the order, or the differences are symmetric around 0).
- Permutation test with mixed names: lots decided who goes into which group, and without an effect the two groups would answer alike, also in their spread. If only the spreads differ, use Welch's t test.
- Paired t test: the mean of the differences behaves like a bell curve.
- Sign test: it only counts how many went up and how many went down. Without an effect both are equally probable.
- Wilcoxon: it also sorts the sizes of the differences. So a step from 1 to 2 must be comparable with a step from 5 to 6, and without an effect the differences must lie symmetrically around 0.

THE TESTS ASK DIFFERENT QUESTIONS. Sign test: do more people go up than down? t test: is the mean different from 0? Take eleven people with +1 and one with −6. The sign test gives p = 0.006, the t test p = 0.49. Neither of them is wrong. So choose the test by your question, and not because one is said to "find more".

OUR TWELVE PEOPLE: sign test p = 0.039 (three equal pairs left out), permutation test 0.023, paired t test 0.009. Three correct calculations with different conditions.

ANSWERS FROM 1 TO 7 are ranks in the strict sense: the step from 1 to 2 need not be as large as from 5 to 6. For a single sentence the sign test is the careful choice; many use the Wilcoxon test. The mean of several sentences (such as SUS) is usually treated as a number.

THREE OR MORE VERSIONS: first one test for all together, then pairs with a correction, for example after Holm: sort the p-values, compare the smallest with 5%/m, the next one with 5%/(m−1), and so on; stop at the first that fails.

FIVE RIDES PER PERSON: do not put 60 rides of 12 people into a test for 60 people. Take the mean of each person first, or use a mixed model.

DECIDE BEFORE THE STUDY which test you will use. A person who tries four tests and reports the nicest has made four tests (Simmons and colleagues 2011: "undisclosed flexibility").

WORKED EXAMPLE FOR HOLM: p = 0.004, 0.020, 0.040, m = 3. 0.004 < 0.0167 yes; 0.020 < 0.025 yes; 0.040 < 0.05 yes. With Bonferroni (always 5%/3) only the first would pass.`,
  );
  D.table(
    s,
    [
      ['Your study', 'A test that fits', 'Remark'],
      ['two versions, everybody tries both', 'permutation test with signs; paired t test', 'draw the differences first: symmetric?'],
      ['one sentence from 1 to 7', 'sign test; Wilcoxon signed-rank test', 'Wilcoxon: symmetric around 0 without an effect'],
      ['two groups', 'permutation test with mixed names; Welch’s t test', 'Welch, if the spreads are different'],
      ['three or more versions', 'one test for all, then pairs with a correction (Holm)', 'else false alarms pile up'],
      ['several rides per person', 'mean of each person first, or a mixed model', '60 rides are not 60 people'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.7, 5.0, 3.43], fs: 17, rowH: [0.46, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.card(s, 0.6, 5.5, 12.13, 0.85);
  D.txt(s, 'Write down the test **before** the study. Whoever tries four tests and shows the nicest result has made four tests.', { x: 0.88, y: 5.5, w: 11.6, h: 0.85, fontSize: 18, valign: 'middle' });
  src(s, `Freedom in the analysis: ${cites('simmons2011')}`, 0.6, 6.45);

  s = D.deep(
    'E2.G13',
    'Title only',
    'When to stop, and how to show “no important difference”',
    null,
    `STOPPING
Our simulation: 20,000 studies without any effect. Look after each person from the 5th to the 30th and stop at the first p below 5%: 23% false alarms. One look at the end: 5%. If you must look earlier, plan it: two looks with a smaller limit each (group sequential plans, for example 2.9% each for two looks after Pocock).

EQUIVALENCE
A large p-value is no proof of "no difference". Turn the question round. Before the study choose the smallest difference that would matter, here ±0.5 points. Then test whether the true difference is smaller: two one-sided tests, called TOST (Lakens 2017). The same thing with an interval: calculate the 90% interval. If it lies completely between −0.5 and +0.5, you may write "any difference is smaller than 0.5 points".

WHY 90% AND NOT 95%? Two one-sided tests at 5% each belong to the 90% interval.

OUR TWELVE PEOPLE: 90% interval ${T['interval 90'][0]} to ${T['interval 90'][1]}. It is not inside ±0.5, so we have not shown that the difference is unimportant. We have not shown that it is larger than 0.5 either, because 0.40 is still possible. "Not shown" is not "shown that not".

FOUR POSSIBLE RESULTS of a study: a difference and it matters; a difference that is too small to matter; no important difference; not clear, more people needed. The last one is a respectable result.

THREE DIFFERENT QUESTIONS
- Is A better than B? The usual test.
- Are A and B equal up to a small difference? Equivalence test, two borders.
- Is the cheaper sensor not much worse? Only one border counts, because better is allowed: a non-inferiority test, one-sided.`,
  );
  bars(s, ['one look at the end', 'a look after every person'], [['false alarms', [5, Math.round(N.peeking)], X.A]], 0.6, 1.35, 5.5, 3.1, { title: 'False alarms in studies without an effect (%)', max: 30, unit: 10, alt: 'Bar chart: 5 percent with one look, 23 percent with a look after every person from 5 to 30' });
  D.txt(s, ['**Fix the number of people before.** If you test after every person and stop when it looks good, 5% false alarms become 23%.', 'If you have to look earlier, plan it, and use a stricter limit for each look.'], { x: 6.4, y: 1.5, w: 6.33, h: 2.8, fontSize: 18.5, paraSpaceAfter: 10 });
  D.card(s, 0.6, 4.6, 12.13, 1.75);
  D.txt(s, ['**“No important difference” can be shown, with another test.**', 'Before the study choose the smallest difference that matters, for example 0.5 points. If the 90% interval lies completely between −0.5 and +0.5, you may write it. This is an **equivalence test**. Our interval of 0.40 to 1.43 does not lie there.'], { x: 0.88, y: 4.6, w: 11.6, h: 1.75, fontSize: 18, valign: 'middle', paraSpaceAfter: 6 });
  src(s, `Equivalence tests: ${cites('lakens2017')}. False alarms: own simulation, 20,000 studies`, 0.6, 6.45);

  // ──────────────── G14
  s = D.deep(
    'E2.G14',
    'Title only',
    'Four questions about any study with people',
    null,
    `VALIDITY
This item gives four questions for reading a paper, and for writing your own.

1. INTERNAL VALIDITY: was it the thing that we changed? If the early arrow was always shown in the morning, it may have been the morning. Tools: one change only, order by lot, the same words for everybody.

2. CONSTRUCT VALIDITY: does the number measure what its name says? "Trust" is measured by a questionnaire, by following a robot, by the time until somebody intervenes. These can disagree. Robinette (E2.1) measured which way people chose.

3. EXTERNAL VALIDITY: is it true elsewhere? Henrich and colleagues (2010) showed how much of psychology rests on people from Western, educated, industrialised, rich, democratic countries (WEIRD), and how unusual these people are in many tests. Seaborn and colleagues (2023) reviewed studies with robots and found a similar picture, with little reporting about who took part. A study in Adana adds something that is missing. Write who took part, and do not guess.

4. STATISTICAL VALIDITY: enough people, one main question, all results reported.

WIZARD OF OZ: a hidden person plays the robot. Useful to test an idea before it is built (Riek 2012). Report it clearly, give the hidden person fixed rules, and tell the participants afterwards. People judged the wizard, so the study says nothing about your program. The hidden person protects nobody either: the safety function on the robot must work without this person (E3).

NOVELTY fades: repeat after a week.`,
  );
  D.table(
    s,
    [
      ['Question', 'Example with our arrow', 'What helps'],
      ['Was it really the arrow?', 'early arrow in the morning, late in the evening', 'one change, order by lot'],
      ['Does the number measure what it says?', '“I knew where it was going” is not trust', 'name exactly what was asked'],
      ['Is it true for others?', 'twelve students, one day', 'say who took part, ask who is missing'],
      ['Could it be chance?', '12 people, 20 questions', 'one question, enough people'],
    ],
    { x: 0.6, y: 1.4, w: 12.13, colW: [3.6, 4.5, 4.03], fs: 17, rowH: [0.46, 0.7, 0.75, 0.7, 0.6] },
  );
  D.txt(s, ['**A hidden operator** steers the robot in many studies (“Wizard of Oz”). Good for trying an idea early, if the report says so.', '**Who took part?** Most people in studies come from a few rich countries.'], { x: 0.6, y: 4.8, w: 12.13, h: 1.5, fontSize: 17.5, paraSpaceAfter: 7 });
  src(s, `Sources: ${cites('riek2012', 'henrich2010', 'seaborn2023')}`, 0.6, 6.45);

  s = D.deep(
    'E2.G14',
    'Title only',
    'Data about people: collect little, store it well, delete it',
    null,
    `DATA PROTECTION IN A STUDENT STUDY
An overview for planning. It is no legal advice. BEFORE you record anybody who can be recognised, ask the data protection office of your university: on which legal ground, what must people be told, who may see the data, when is it deleted? The yes of the ethics committee, the consent to take part and the permission to process data are three separate things.
A SIGN informs people. It does not give the right to record them. A laser that follows people through a building can also show who it was.

PERSONAL DATA is everything that can be connected with a person, also indirectly: a voice, a gait, a path through a building at a certain time. Law 6698 (KVKK) in Türkiye and the GDPR in the European Union are similar in structure.

SPECIAL DATA: health and disability, religion, ethnic origin, biometric data and more have stronger protection. "Uses a wheelchair" in your table is health data. If you do not need it, do not write it. If you need it (because the study is about it), plan it with the ethics committee and the data protection office.

PSEUDONYM OR ANONYMOUS? A table with "P7" and a separate list "P7 = name" is still personal data. Anonymous means that nobody can find the person any more, not even you. With twelve known participants of one course, age and height can be enough to find somebody.

QUESTIONNAIRES THAT OTHERS TESTED: Godspeed (Bartneck and colleagues 2009) asks how human, alive, likeable, clever and safe a robot seems, NASA-TLX (Hart and Staveland 1988) how demanding a task was. They save work and make studies comparable. A translation is a new instrument: look for a tested Turkish version.

PEOPLE WHO WALK THROUGH THE PICTURE did not agree. So measure in a room or at a time without them. A sign is a duty in many cases, and it is no permission. A laser instead of a camera collects less, but as soon as its data can be connected with a person, they need a legal ground like every other personal data.`,
  );
  rows(
    s,
    [
      ['Before', 'Do I need it? Prefer a laser to a camera, an age group to a date of birth.', X.S],
      ['During', 'Numbers instead of names (“P7”). The list with names is locked in another place.', X.T],
      ['After', 'Delete recordings and names on the promised day. Publish nothing that leads back to a person.', X.A],
      ['Special care', 'Health and disability are specially protected data. “Uses a wheelchair” belongs to them.', 'B03A2E'],
      ['Others in the picture', 'Visitors who walk past did not agree, and a sign alone does not change this. Measure in a room without them.', DAMB],
    ],
    0.6, 1.4, 12.13, 0.76, 0.12, 2.9, { f1: 19, f2: 17.5 },
  );
  D.txt(s, '“P7” is still personal data as long as the list exists. Among twelve people, age can show who it was.', { x: 0.6, y: 5.85, w: 12.13, h: 0.4, fontSize: 17.5 });
  src(s, `Laws: ${cites('kvkk6698', 'eu2016-679')}. An overview, no legal advice`, 0.6, 6.47);
};
