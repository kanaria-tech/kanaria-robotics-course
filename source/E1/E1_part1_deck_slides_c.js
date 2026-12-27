// third part of deck E1_1: Go deeper, E1.G1 to E1.G10. Part 2 of the lecture continues with E1.G11.
module.exports = async (H, J, L) => {
  const { D, X, A, src, fig, formula, cites, lines, bar, key, HX } = H;
  let s;
  D.deepOpener(
    [
      ['E1.G1', 'Consensus on graphs', 'Laplacian, eigenvalues, the best step, large nets, old news'],
      ['E1.G2', 'One-way links, and links that come and go', 'Who has how much weight, push-sum, losses, changing nets'],
      ['E1.G3', 'Agreement with liars', 'What trimming guarantees, how many neighbours, Byzantine faults'],
      ['E1.G4', 'Range, connectivity and air time', 'Two scaling laws, and how well they fit our fields'],
      ['E1.G5', 'Electing a leader', 'Raft in four steps, false alarms, split votes'],
      ['E1.G6', 'Formations, long rows, light shows', 'Frames that fold, one transfer function, a proof about gaps'],
      ['E1.G7', 'From a meeting to a common map', 'The chain of frames, code for the largest group, graphs of many robots'],
      ['E1.G8', 'When a whole team is too sure', 'Correlation, covariance intersection with code, a net of ten'],
      ['E1.G9', 'Learning in teams', 'Dec-POMDP, common critic, value decomposition, credit'],
      ['E1.G10', 'Working with strangers', 'How to measure it, training with many partners'],
    ],
    `GO DEEPER
Ten items for readers who want the formulas, the limits and the literature. They need vectors, matrices and eigenvalues (A0), and for E1.G8 the covariance of C3.3.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

Part 2 of the lecture continues with E1.G11.`,
  );

  // ──────────────── G1
  s = D.deep(
    'E1.G1',
    'Text left',
    'The net as a matrix',
    [
      'Predict from two eigenvalues whether a team agrees, and how fast.',
      'Put all values into one vector x. The net becomes the **Laplacian** L: the number of neighbours of each robot on the diagonal, −1 for every link.',
      'Every row of L has the sum 0. So equal values do not change any more.',
      'For links in both directions every column has the sum 0, too. So the **average** never changes.',
    ],
    `THE LAPLACIAN
L = D - A. D: diagonal matrix with the number of neighbours. A: adjacency matrix with a 1 for each link. The matrix on the slide is the ring of four robots of "One round by hand".

One round of the rule for all robots at once: x_new = (I - eps L) x.

EIGENVALUES of L for a symmetric net: 0 = lambda_1 <= lambda_2 <= ... <= lambda_n. The first eigenvector is (1, 1, ..., 1). lambda_2 is larger than 0 exactly if the net is in one piece. It is called algebraic connectivity.

Proof that the average stays: multiply the round from the left with (1, ..., 1). Because (1, ..., 1) L = 0, the sum of x_new is the sum of x.

LINK TO MACHINE LEARNING: the same matrix is used in graph convolution and in spectral clustering.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.75);
  D.eq(s, 'E1_part1_eq_lap', 5.85, 1.4, { fs: 20, w: 6.73, h: 2.65 });
  D.card(s, 5.7, 4.25, 7.03, 0.95);
  D.eq(s, 'E1_part1_eq_round', 5.85, 4.25, { fs: 22, w: 6.73, h: 0.95 });
  D.txt(s, 'Ring of four robots. D: number of neighbours. A: 1 for each link. ε: step size, I: identity matrix, k: number of the round.', { x: 5.7, y: 5.35, w: 7.03, h: 0.75, fontSize: 16, color: X.G });
  src(s, cites('olfatisaber2004', 'olfatisaber2007'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G1',
    'Text left',
    'The best step, from two eigenvalues',
    [
      'In every round the length of the error vector shrinks at least by the factor **ρ**. If ρ is 1 or more, the values may never agree.',
      'λ₂ is the second smallest eigenvalue. It is small when the net has a **bottleneck**, and 0 when the net is in pieces. λₙ is the largest one. The step must stay below 2 / λₙ.',
      'The best step makes both parts of ρ equal. It needs knowledge of the whole net.',
      'The safe step needs only the largest number of neighbours.',
    ],
    `SPEED
The error is the part of x that is orthogonal to (1, ..., 1). It is multiplied by (1 - eps lambda_i) in the direction of each eigenvector. The slowest direction decides: rho.

THE TABLE belongs to the ten thermometers of the lecture (error below 0.1 degrees). "Safe" is eps = 1 / (largest number of neighbours + 1): 1/3, 1/3, 1/5, 1/10.

The step must be smaller than 2 / lambda_n: row 0.512, ring 0.500, four neighbours 0.320, all to all 0.200 (rounded down). At the limit itself one part of the error swings for ever. The simple rule of the lecture, eps < 1 / (largest number of neighbours), is always inside, because lambda_n <= 2 x (largest number of neighbours).

Example ring: rho = 1 - 0.333 x 0.382 = 0.873. The rule with rho holds for the length of the error vector (the root of the sum of the ten squared errors). At the start this is root(150) = 12.2 degrees. After 29 rounds it is at most 0.873^29 x 12.2 = 0.24. The largest single error is then 0.09.

MORE NUMBERS FOR THE TABLE: lambda_n is 3.90, 4.00, 6.24 and 10 for the four nets. The best step is 0.50, 0.46, 0.25 and 0.10.

Better than a fixed step for all links: weights that differ from link to link, found by optimisation (Xiao and Boyd, 2004).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, 'E1_part1_eq_rho', 5.85, 1.35, { fs: 20, w: 4.5, h: 0.95 });
  D.eq(s, 'E1_part1_eq_best', 10.4, 1.35, { fs: 18, w: 2.2, h: 0.95 });
  D.table(
    s,
    [
      ['Net of ten', 'λ₂', 'Rounds, best step', 'Rounds, safe step'],
      ['Row', '0.098', '74', '111'],
      ['Ring', '0.382', '22', '29'],
      ['Four neighbours', '1.764', '7', '9'],
      ['All to all', '10', '1', '1'],
    ],
    { x: 5.7, y: 2.5, w: 7.03, colW: [2.43, 1.2, 1.7, 1.7], fs: 17, rowH: [0.72, 0.55, 0.55, 0.55, 0.55] },
  );
  key(s, 'One more link turns the row into a ring, and λ₂ becomes almost four times larger.', 5.7, 5.55, 7.03, 0.9);
  src(s, `Own calculation. Theory: ${cites('xiao2004')}`, 5.7, 6.6, 7.03);

  s = D.deep(
    'E1.G1',
    'Text left',
    'Large rings are slow, short cuts help',
    [
      'In a ring λ₂ is about 40 / n². So the number of rounds grows almost with the **square** of the team.',
      'Rings of 10, 20, 40 and 80 robots need 23, 79, 279 and 952 rounds.',
      'In a ring of 40, four random long links reduce the rounds from 274 to 162, eight links to 103.',
      'If robots have different numbers of neighbours, they can use **Metropolis weights**. Each pair needs only its own two numbers.',
    ],
    `SIZE
Ring: lambda_2 = 2 (1 - cos(2 pi / n)), for large n about 4 pi^2 / n^2 = 39.5 / n^2. The number of rounds is about ln(error at the start / 0.1) / (eps lambda_2).

The chart: average of random starting values between 12 and 26 degrees. The values for 80 robots grow a little less than with the square, because the average of many random values begins with smaller long waves.

SHORT CUTS: 1,000 random choices for each number of long links: 274, 214, 162 and 103 rounds with 0, 2, 4 and 8 links. (The first number differs a little from the chart, 279, because other random values were used.)

METROPOLIS WEIGHTS: robot i gives the value of neighbour j the weight w_ij, and the rest of 1 to its own value. d_i and d_j are the numbers of neighbours. The weights are symmetric, so the average is kept (Xiao, Boyd, Lall, 2005).`,
  );
  bar(s, ['10', '20', '40', '80'], [['Rounds', [10, 20, 40, 80].map((k) => Math.round(J.cons.size[k])), 's']], 5.7, 1.35, 7.03, 3.7, { title: 'Rounds until a ring agrees', hi: 1130, fmt: '#,##0', xt: 'Robots in the ring', alt: 'Bar chart: rounds until a ring agrees. 23 rounds with 10 robots, 79 with 20, 279 with 40, 952 with 80' });
  formula(s, 'E1_part1_eq_metro', ['w: weight that i gives to the value of j', 'd: number of neighbours'], 5.7, 5.2, 7.03, 1.2, { fs: 21, split: 3.6, size: 16 });
  src(s, `Own calculation. Weights: ${cites('xiao2005')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G1',
    'Text left',
    'Old news: use your own newest value',
    [
      'A message is one or more rounds old. What does that change?',
      'If a robot compares its own **new** value with the old value of a neighbour, the limit of the step stays 0.5. The team only becomes slower.',
      'If both values are **equally old**, the limit falls quickly: from 0.5 to 0.25 with one round of delay.',
      'The step must be **smaller** than the limit. At the limit the values swing for ever, above it the swing grows.',
    ],
    `DELAY
The ring of ten robots, lambda_n = 4. The first column of numbers is a LIMIT, and no step that works: the step must be smaller. We calculated the limits from the roots of the characteristic polynomial and rounded them down: 0.500, 0.250, 0.15450, 0.11126, 0.08682.

TEST IT: with d = 1, both values old, and exactly 0.25 the differences swing for ever and do not become smaller. With 0.249 the values agree, with 0.26 the swing grows. In the same way 0.5 fails without any delay. The step 1/3 of the lecture is above 0.25: with one round of delay and two old values the swing grows.

BOTH VALUES d rounds old: eps < 2 sin(pi / (2 (2d + 1))) / lambda_n. For d = 1: 2 sin 30 degrees / 4 = 0.25. In continuous time the rule is: delay x lambda_n < pi / 2 (Olfati-Saber and Murray, 2004).

ONLY THE NEIGHBOUR'S VALUE OLD: here the limit stays at 0.5 for every delay. The last column shows the rounds for the ten thermometers with the average of three. Before the first message arrives, every robot uses the first value of its neighbours. Then the common value is still exactly 19.0 in this ring. In a net with different numbers of neighbours or different delays the common value moves a little.

WHEN IS THE SECOND CASE USED? When both sides of a link must use the same two values, for example because the sum has to stay exact in every net.

It is the same effect as delay in a controller (A6).`,
  );
  D.table(
    s,
    [
      ['Rounds of delay', 'Both old: ε must be smaller than', 'Only the neighbour’s old, ε = 1/3: rounds'],
      ['0', '0.500', '29'],
      ['1', '[[a|0.250]]', '46'],
      ['2', '0.154', '65'],
      ['3', '0.111', '85'],
      ['4', '0.086', '110'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.75, 2.85, 2.43], fs: 18, rowH: [0.75, 0.55, 0.55, 0.55, 0.55, 0.55] },
  );
  key(s, 'Compare old news with your **own newest** value. Then late messages cost time, and the values still agree.', 5.7, 5.1, 7.03, 0.8);
  src(s, `Own calculation. Theory: ${cites('olfatisaber2004')}`, 5.7, 6.55, 7.03);

  // ──────────────── G2
  s = D.deep(
    'E1.G2',
    'Text left',
    'One-way links: who has how much weight?',
    [
      'Find the value on which a team agrees when some robots hear others but are not heard.',
      'Left picture: robot 3 is heard by two others, so it counts twice. The team agrees on **26** and not on the average 25.',
      'The weights q belong to the eigenvalue 0 of L, taken from the **left**.',
      'If **one** robot listens to no other, and its news reaches all, it has all the weight. All others go to its value.',
    ],
    `DIRECTED GRAPHS
An arrow points from the speaker to the listener. In the picture (values 10, 20, 30, 40 for robots 1 to 4): 1 hears 4; 2 hears 1 and 3; 3 hears 2; 4 hears 3.

Weights q = (0.2, 0.2, 0.4, 0.2): 2 + 4 + 12 + 8 = 26.

WHEN DO THEY AGREE AT ALL? If at least one robot can be heard by all others, directly or over others (the graph contains a spanning tree). WHEN ON THE AVERAGE? If every robot gives as much weight as it gets (balanced graph). Links in both directions with equal weights are the simplest case, but not the only one.

HOW ONE-WAY LINKS HAPPEN: a strong and a weak radio, a noisy place, a broken receiver.

The broken thermometer of the lecture is the extreme case: it speaks and does not listen, so all weight is on it.

The right picture belongs to the slide after next.`,
  );
  await fig(s, A + 'E1_part1_G2_nets.png', 'Left: four robots with one-way links and the weights 0.2, 0.2, 0.4, 0.2. Right: ten robots with pairs that change in every round');
  formula(s, 'E1_part1_eq_left', null, 5.7, 4.7, 7.03, 1.0, { fs: 19 });
  D.txt(s, 'q: weights, L: Laplacian of the one-way net, x(0): values at the start, x(∞): value at the end', { x: 5.7, y: 5.8, w: 7.03, h: 0.65, fontSize: 16, color: X.G });
  src(s, cites('ren2005'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G2',
    'Text left',
    'Push-sum: the average over one-way links',
    [
      'Each robot carries two numbers: its value s and a weight w that starts at 1.',
      'In each round it cuts **both** into equal parts, keeps one, and sends the others to all who hear it.',
      'Nothing is lost or invented. The sum of all s and the sum of all w stay the same.',
      'The estimate is **s / w**. A robot that receives too much also receives too much weight, and the division corrects it.',
    ],
    `PUSH-SUM (Kempe, Dobra, Gehrke, 2003)
The four robots with one-way links: after 1 round 25.0, 18.8, 24.0, 36.0. After 3 rounds 30.5, 24.1, 21.4, 26.0. After 11 rounds all are within 0.1 of 25.

P in the formula: column i of P holds the parts into which robot i cuts its numbers. Every column has the sum 1.

THE CONDITION: along the arrows there must be a way from every robot to every other one (the net is strongly connected). If the net changes, this must be true again and again for the links of some rounds together.

WHAT EACH ROBOT MUST KNOW: how many others hear it. Over a radio this is not automatic: the listeners have to confirm once.

LOST MESSAGES break the method, because a lost part is missing in the sum. Extensions send running totals instead of parts. Then the next message that arrives brings the missing part.

USE: averaging of network weights in decentralised training, and the average load in a cluster of computers.`,
  );
  formula(s, 'E1_part1_eq_push', null, 5.7, 1.35, 7.03, 0.95, { fs: 20 });
  D.code(
    s,
    `s_new, w_new = [0] * n, [0] * n      # n robots
for i, listeners in hears.items():
    part = 1 / (len(listeners) + 1)   # one stays
    for j in [i] + listeners:
        s_new[j] += part * s[i]
        w_new[j] += part * w[i]
s, w = s_new, w_new
estimate = [a / b for a, b in zip(s, w)]`,
    5.7, 2.45, 7.03, 2.65, 15,
  );
  key(s, 'With the four robots above, all estimates are within 0.1 of the true average **25** after 11 rounds.', 5.7, 5.3, 7.03, 0.95);
  src(s, `Method: ${cites('kempe2003')}. Own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G2',
    'Text left',
    'Links that come and go',
    [
      'If a message is lost in one direction only, one side gives and the other does not take. The common value **moves**.',
      'The table shows the ten thermometers in the ring. They always agreed, but not exactly on 19.0.',
      'The net does not have to be in one piece at any moment. It is enough if the links of some rounds **together** connect the team, again and again.',
      'Two pairings in turn, never in one piece: one value after 19 rounds.',
    ],
    `LOSSES
2,000 repetitions for each row. Rule: average of three; if a message is missing, the robot gives the weight 1/3 of this message to its own value. Every direction of every link is lost independently. "Rounds" until the largest difference in the team is below 0.1 degrees (this is stricter than on the main slides, so 34 instead of 29 without losses).

CHANGING NETS: the right picture two slides before. Five separate pairs in every round, and in the next round five others. Each pair takes the average of its two values. After 19 rounds the error is below 0.1.
With only one random pair in each round it takes 209 meetings on average (nine of ten runs between 175 and 248).

THEORY: Jadbabaie, Lin and Morse (2003) for flocks with changing neighbours; Moreau (2005) and Ren and Beard (2005) for one-way links. The condition is on the union of the graphs over a limited time, and it has to hold again and again.

This is why a flock works although the neighbours change all the time.`,
  );
  D.table(
    s,
    [
      ['Lost, each direction', 'Common value, 95% of the runs', 'Rounds'],
      ['none', '19.0', '34'],
      ['30%', '18.2 to 19.8', '50'],
      ['50%', '17.9 to 20.1', '71'],
      ['80%', '17.5 to 20.4', '183'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.35, 3.38, 1.3], fs: 18, rowH: [0.55, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Losses cost **time**, and they cost **exactness**. If the average must be exact, both sides need to know that a message has arrived.', 5.7, 4.6, 7.03, 1.4);
  src(s, `Own calculation. Theory: ${cites('jadbabaie2003', 'moreau2005', 'ren2005')}`, 5.7, 6.55, 7.03);

  // ──────────────── G3
  s = D.deep(
    'E1.G3',
    'Text left',
    'What does trimming guarantee?',
    [
      'Know how many wrong robots a net can bear before you trust its common value.',
      'Each robot keeps its own value. Of the values above it, the f highest are thrown away, of the values below it the f lowest. Then it averages the rest.',
      'If at most f robots in the whole net are wrong, a wrong value is thrown away or lies **between** healthy ones. So the healthy values never leave their own range.',
      'To **agree** they also need enough links between any two groups (**robustness**). If a wrong robot tells everybody something different, they need more.',
    ],
    `TRIMMING (LeBlanc and others, 2013)
This is the rule of the paper (W-MSR). The lecture uses a simpler one: throw away the highest and the lowest of ALL values, also when this is its own value. Both rules keep the healthy values in their range. But only for the rule of the paper is it proved when the team agrees.

WHERE THE SIMPLE RULE FAILS: two groups of three robots, everybody hears the whole other group and no one of its own. One group has the value 0, the other 1. With the simple rule each robot sorts 0, 1, 1, 1, drops one 0 and one 1, and takes the value 1. The other group goes to 0. They change places for ever. With the rule of the paper all six agree on 0.5.

WHY MORE THAN CONNECTED? Take two groups that have each agreed on another value. If every robot hears at most f robots of the other group, it throws these away as "too high", and the two groups never meet. So in one of the two groups somebody has to hear more than f others.

EXACT CONDITION in the paper, for a net that does not change and at most f wrong robots in the whole net. There are two cases.
SAME WORDS TO ALL (theorem 1, the paper calls such robots malicious): a wrong robot may say anything, but all its neighbours hear the same value, as over a radio. Then the net must be (f+1, f+1)-robust. We tested it for rings of ten by trying all pairs of groups: with four neighbours the condition holds for one wrong robot, with six neighbours for two. With two neighbours it does not hold even for one.
DIFFERENT WORDS (theorem 4, Byzantine robots): a wrong robot tells each neighbour another value. Then the net of the healthy robots alone must be (f+1)-robust, wherever the wrong ones are. In our rings: four neighbours are enough for one such robot, six neighbours not for two, eight neighbours are enough for two.
EXAMPLE with six neighbours and f = 2: robots 1 and 6 lie. Robots 2 to 5 have the value 0, robots 7 to 10 the value 1. The two liars tell each healthy robot exactly the value that it already has. Then every healthy robot throws away the few values of the other side, and 0 and 1 stay for ever.
In a net that changes, the condition must hold again and again (the paper has a separate result).

RESULT OF 3,000 RANDOM TEAMS with one wrong robot and four neighbours, with the rule on this slide: always agreed, always inside the range of the healthy, on average 0.9 degrees from their true average, at most 3.3. With the simple rule of the lecture and the same 3,000 teams: 1.1 and 3.6. The ten thermometers of the lecture end at 19.3 instead of 19.2.

The program on the slide is a tested Python function. heard is a list with the values of the neighbours.`,
  );
  D.code(
    s,
    `def new_value(mine, heard, f=1):
    up = sorted(v for v in heard if v > mine)
    down = sorted(v for v in heard if v < mine)
    same = [v for v in heard if v == mine]
    rest = up[:max(0, len(up) - f)] + down[f:]
    keep = [mine] + same + rest
    return sum(keep) / len(keep)

new_value(19, [20, 21, 20, 100])   # 20.0`,
    5.7, 1.35, 7.03, 2.75, 15,
  );
  D.table(
    s,
    [
      ['Ring of ten, wrong robots allowed', 'Same words to all', 'Different words'],
      ['2 neighbours', '0', '0'],
      ['4 neighbours', '1', '1'],
      ['6 neighbours', '2', '**1**'],
    ],
    { x: 5.7, y: 4.25, w: 7.03, colW: [3.23, 1.9, 1.9], fs: 17, rowH: [0.72, 0.46, 0.46, 0.46] },
  );
  src(s, `Net that does not change: ${cites('leblanc2013')}. Rings: own program`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G3',
    'Text left',
    'Two wrong robots, and robots that lie',
    [
      'The rule with f = 1, but **two** robots always say 60 °C. With four neighbours the team can be pulled to 60.',
      'It depends on the place. If the two stand opposite each other, the others end near 21.5.',
      'With six neighbours and **two** values thrown away the healthy ones stay in their range and agree.',
      'Harder: a robot that tells each neighbour something **different**. For exact agreement with f such robots a team needs at least 3f + 1 members.',
    ],
    `TWO WRONG ROBOTS
The ten thermometers, healthy values between 12 and 25 or, in the random teams, between 12 and 26 at the start. The table shows the highest healthy value at the end, the worst of 500 cases (all distances between the two wrong robots, 100 random teams each).

The rule is the one of the slide before. The two wrong robots one to four places apart: 60. Five places apart, that is opposite each other: the healthy ones ended at 21.5 on average (300 random teams).

BYZANTINE FAULTS: the name comes from a paper of Lamport, Shostak and Pease (1982) about generals who send messages, some of them traitors. Without signatures, at least 3f + 1 members are needed for f traitors who may tell everybody something different. For one traitor: four. The reason in one line: with three members, a loyal one hears two different stories and cannot find out which of the two others lies.

BY RADIO the problem is smaller: one call reaches all listeners with the same words. Signatures help, too, because a robot can prove what it has heard.

IN ROBOTICS most wrong values come from broken sensors and wrong software and not from attacks. But the calculation is the same.`,
  );
  D.table(
    s,
    [
      ['Neighbours', 'Thrown away on each side', 'Worst value of a healthy robot'],
      ['4', '1', '[[a|60 °C]]'],
      ['6', '1', '[[a|60 °C]]'],
      ['6', '2', '25 °C'],
      ['8', '2', '25 °C'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.6, 2.6, 2.83], fs: 18, rowH: [0.8, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'Two robots always say 60 °C. The healthy ones began between 12 and 26 °C. Each additional wrong robot needs more neighbours.', 5.7, 4.75, 7.03, 1.25);
  src(s, `Own calculation, 500 teams for each row. Lying robots: ${cites('lamport1982')}`, 5.7, 6.55, 7.03);

  // ──────────────── G4
  s = D.deep(
    'E1.G4',
    'Text left',
    'How far must the radio reach?',
    [
      'Estimate the range for n robots at random places before you buy the radios.',
      'The formula of Gupta and Kumar: for large n the net is in one piece with the probability on the right side. c is a safety margin.',
      'Real fields have edges. There half of the neighbours are missing, so the true range is larger.',
      'Four times as many robots in the same field need about 40% less range.',
    ],
    `CONNECTIVITY
F: area of the field in square metres, n: number of robots, r: range, c: margin. Each robot has on average ln n + c neighbours in its circle.

HALF OF THE FIELDS IN ONE PIECE: exp(-exp(-c)) = 0.5 gives c = 0.367. For n = 20 and F = 100: r = root(100 x (3.00 + 0.37) / (3.14 x 20)) = 2.31 m.

FOR 99%: c = 4.60.

THE TABLE: "without edges" means that a robot at the right edge hears the robots at the left edge, as in some computer games. Then the formula is close, and the difference shrinks: 8%, 6%, 4%, 3% for 20, 60, 200, 600 robots. With real edges 3.24 instead of 2.31 m for 20 robots.

RULE FOR PROJECTS: take the formula with c = 4.6, and add 50% for edges, walls and weak batteries. Then measure.

FOUR TIMES AS MANY: 0.5 x root of (ln 4n / ln n): 0.61 for n = 20, 0.57 for n = 200.`,
  );
  formula(s, 'E1_part1_eq_conn', null, 5.7, 1.35, 7.03, 1.25, { fs: 18 });
  D.table(
    s,
    [
      ['Robots', 'Formula', 'Without edges', 'Real field'],
      ['20', '2.31 m', '2.50 m', '**3.24 m**'],
      ['60', '1.54 m', '1.63 m', '**2.01 m**'],
      ['200', '0.95 m', '0.99 m', '**1.15 m**'],
      ['600', '0.60 m', '0.62 m', '**0.71 m**'],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [1.3, 1.75, 2.13, 1.85], fs: 18, rowH: [0.52, 0.52, 0.52, 0.52, 0.52] },
  );
  D.txt(s, 'Range r at which half of the fields (10 × 10 m) are in one piece. F: area, n: robots, c: margin, here 0.37. For 99% take c = 4.6.', { x: 5.7, y: 5.45, w: 7.03, h: 0.8, fontSize: 16 });
  src(s, `Formula: ${cites('gupta1999')}. Own simulation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G4',
    'Text left',
    'How much can a large team say?',
    [
      'If every robot wants to talk to one **random** other robot, messages need many hops. Each hop takes air from others.',
      'Then the number of messages per robot falls with the size of the team, also with the best range.',
      'If robots talk only to **neighbours**, the number stays almost constant. The next slide shows it for our quiet radio.',
      'A small range is good for the air, but it must keep the net in one piece.',
    ],
    `CAPACITY (Gupta and Kumar, 2000)
WHY ROOT OF n? With range r a message over the whole field needs about 1/r hops. In the same field about 1/r^2 calls fit at the same time. So n robots get together 1/r^2 divided by 1/r = 1/r messages. Each one gets 1/(n r). With the smallest range that keeps the net in one piece, r = root(ln n / n), this is 1 / root(n ln n).

EXAMPLE: from 100 to 10,000 robots: root(100 x 4.6) = 21, root(10,000 x 9.2) = 303. Each robot can send 14 times less.

CONSEQUENCE FOR DESIGN: rules that need only neighbours (flock, consensus, formation, collision avoidance) grow with the team. Rules that need news from everywhere (one common picture for all) do not.`,
  );
  formula(s, 'E1_part1_eq_cap', ['n: number of robots', 'random partners, best range'], 5.7, 1.35, 7.03, 1.2, { fs: 20, split: 4.4, size: 16 });
  lines(
    s, [100, 200, 500, 1000, 2000, 5000, 10000],
    [
      ['Random partners', [100, 200, 500, 1000, 2000, 5000, 10000].map((n) => +((100 * Math.sqrt(100 * Math.log(100))) / Math.sqrt(n * Math.log(n))).toFixed(1)), 'a'],
      ['Only neighbours', [100, 200, 500, 1000, 2000, 5000, 10000].map(() => 100), 's'],
    ],
    5.7, 2.7, 7.03, 3.75,
    { title: 'Messages per robot, compared with a team of 100', xt: 'Number of robots', xu: 2000, xf: '#,##0', x0: 0, x1: 10000, lo: 0, hi: 125, unit: 25, fmt: '0"%"', ls: 4 },
  );
  src(s, `Scaling law: ${cites('gupta2000')}. The lines show the law, not a measurement`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G4',
    'Text left',
    'Our loud and quiet radios in larger teams',
    [
      'The field and the team become larger, with the same space for each robot. After how many time slots has **every** robot had a turn?',
      'All **loud**: each new robot adds one slot.',
      'All **quiet**: a team 16 times larger needs only 14 slots instead of 10.',
      'But only three or four robots hear a quiet call. News for the whole team must be passed on.',
    ],
    `OUR SIMULATION
5.5 square metres for each robot, range 3 m, two speakers at least 6 m apart. 200 random fields for the first two rows and 12 for the last one, 120 slots each.
26 robots: 3.8 speak at once, every robot has spoken after 9.8 slots (8 to 12), 2.8 listeners.
104 robots: 12 at once, 12.6 slots (11 to 15), 3.4 listeners.
416 robots: 43 at once, 14.2 slots (13 to 15), 3.8 listeners.

DO NOT MIX TWO NUMBERS: 26 robots divided by 3.8 calls per slot is 6.8. This is the average over all calls. It does not mean that every robot has spoken after 7 slots. Robots at the edge of the field have fewer robots around them and speak more often. Robots in the middle wait longer.

WHY DOES THE WAITING TIME STILL GROW A LITTLE? In a small field many robots stand at the edge, where one half of the circle is empty. And in a large team there is nearly always one robot in a crowded place.

COUNT DELIVERIES: loud, in 26 slots every robot has been heard by all 25 others. Quiet, in 26 slots a robot has spoken about four times on average, but only to about three neighbours. For news that all must know, loud is better in a small team. For news that only neighbours need (where am I, how fast), quiet is better, and it stays good in a large team.

The slots are given by a program that sees everything. Real radios listen first and wait a random time, and lose a part of the slots.`,
  );
  D.table(
    s,
    [
      ['Robots', 'All have spoken, loud', 'All have spoken, quiet', 'Hear a quiet call'],
      ['**26**', '26 slots', '10 slots', '3'],
      ['**104**', '104 slots', '13 slots', '3'],
      ['**416**', '[[a|416 slots]]', '**14 slots**', '4'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.2, 1.95, 1.95, 1.93], fs: 18, rowH: [0.75, 0.75, 0.75, 0.75] },
  );
  key(s, 'If only neighbours need the news, a **quiet** radio lets the team grow. In a loud team every new robot takes air from all.', 5.7, 4.65, 7.03, 1.4, { fs: 19 });
  src(s, 'Own simulation, 5.5 m² for each robot, quiet range 3 m, average of 200 fields (416 robots: 12)', 5.7, 6.55, 7.03);

  // ──────────────── G5
  s = D.deep(
    'E1.G5',
    'Title only',
    'Raft: an election in four steps',
    null,
    `RAFT (Ongaro and Ousterhout, 2014)
Many cluster programs use this protocol or a relative of it. What you gain: a rule for elections that is safe also when messages get lost and nets are cut.

TERM: a number that grows with every election. It works like the date on a newspaper: whoever hears a higher term knows that its own knowledge is old. An old boss that comes back hears the higher term and becomes a normal member. Until then it may still send orders. So every order carries the term, and a member ignores orders with an older term than its own. A cut-off boss that no longer reaches more than half of the members should also stop by itself: Raft programs use this to avoid answers from an old boss.

ONE VOTE PER TERM: so at most one candidate can have more than half of the votes in one term.

THE BULLY RULE of the main slide is easier, but it has two weak points: with a cut net it gives two bosses, and it always prefers the highest number, even if this robot has a weak radio. In Raft whoever asks first usually wins, if its list is new enough.

THE LIST: Raft does more than elect. The boss writes every decision into a list, together with the term, and sends it to all. A decision of its own term is valid when more than half of the members have stored it. The older entries before it are then valid, too.

WHY THE LIST MATTERS FOR THE VOTE: the majority alone protects only against two bosses in the same term. The second rule in step 3 protects the decisions: a member gives no vote to a candidate whose list is older than its own. "Newer" means: the last entry has a higher term. With the same term the longer list is newer. Every valid decision is stored by more than half, and every new boss needs votes from more than half. So at least one voter knows the decision, and it votes only for somebody who knows it, too.
EXAMPLE WITHOUT THIS RULE: three members A, B, C. Boss A stores the decision "strip 7 is mown", and B stores it, too. That is a majority, so it is valid. C did not hear it. Now A falls silent, and C asks for votes. If B said yes, C would become boss with a list in which strip 7 is still free. With the rule B says no, and B can become the boss itself.

SAFETY: Raft decides who may give orders. It does not stop a robot, and it protects no person. A robot that hears no valid boss any more has to go to a safe state by itself.

FOR ROBOTS: the members of the vote must be known in advance. A team in which robots come and go needs an additional rule. And a majority of voters is needed all the time: with ten robots, six must be in reach.`,
  );
  [
    ['Heartbeat', 'The boss sends a sign of life again and again, with the number of its **term**.'],
    ['Silence', 'Each member has a random waiting time. Who hears nothing for that long becomes a **candidate**.'],
    ['Votes', 'The candidate raises the term by 1 and asks for votes. Each member has **one vote** per term. It says no if its own list of decisions is newer.'],
    ['Majority', 'With more than half of all votes it is the new boss. Whoever hears a higher term gives up. **Older orders** are ignored.'],
  ].forEach((r, i) => {
    const x = 0.6 + i * 3.09;
    D.card(s, x, 1.85, 2.86, 3.3);
    D.dot(s, x + 0.2, 2.05, 0.6, X.T, String(i + 1), { fs: 20 });
    D.txt(s, r[0], { x: x + 0.95, y: 2.05, w: 1.85, h: 0.6, fontSize: 19, bold: true, valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.2, y: 2.85, w: 2.5, h: 2.2, fontSize: 17 });
  });
  D.txt(s, 'Elect a boss also when messages are lost and the net is cut.', { x: 0.6, y: 1.2, w: 12.13, h: 0.45, fontSize: 18 });
  key(s, 'Never two bosses **elected in the same term**: two majorities share a member. And a new boss knows every valid decision.', 0.6, 5.35, 12.13, 0.95, { fs: 19 });
  src(s, cites('ongaro2014'), 0.6, 6.6);

  s = D.deep(
    'E1.G5',
    'Text left',
    'How long should a robot wait?',
    [
      'Waiting too short gives false alarms: a few signs of life in a row are lost by chance.',
      'With five signs per second, a waiting time of 1 second and 30% loss, a false alarm within an hour is almost sure.',
      'The table shows the waiting time with less than **1%** false alarms per hour.',
      'If two robots become candidates at almost the same moment, the votes can be split. **Random** waiting times make this rarer.',
    ],
    `FALSE ALARMS
Five signs of life per second, one listener, one hour = 18,000 signs. The alarm comes when k signs in a row are lost: k = 5 for one second, 15 for three seconds. The probability is calculated with a small Markov chain.

One second: 10% loss 15%, 30% loss practically 100%. Three seconds: 10% practically 0, 30% 0.02%, 50% 24%, 80% practically 100%.

So the three seconds of the lecture are right for up to about 30% loss. In our mowing simulation the same three seconds are used. With 80% loss it also happened that a robot was believed to be broken although it was working. That is why some strips were mown twice there.

SPLIT VOTES: five members, a message needs 20 milliseconds. Each one draws its waiting time from an interval of length W. A second one becomes a candidate if its time ends within 20 ms after the first. The probability is 1 - (1 - 0.02 / W)^5: for W = 0.1 s 67%, 0.3 s 29%, 1 s 10%. This is an upper limit for split votes: one of the two can still get a majority. After a split vote the election is repeated with a new term.

WHAT IT COSTS: a longer waiting time means fewer false alarms and a longer time without a boss.`,
  );
  D.table(
    s,
    [
      ['Lost messages', 'Signs in a row', 'Waiting time'],
      ['10%', '7', '1.4 s'],
      ['30%', '12', '2.4 s'],
      ['50%', '20', '4.0 s'],
      ['80%', '58', '**11.6 s**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 2.3, 2.33], fs: 18, rowH: [0.5, 0.45, 0.45, 0.45, 0.45] },
  );
  bar(s, ['0.1 s', '0.3 s', '1 s'], [['Second candidate', [0.67, 0.29, 0.1], 'a']], 5.7, 3.85, 7.03, 2.6, { title: 'A second candidate starts before the first call arrives', hi: 0.86, fmt: '0%', xt: 'Waiting times are spread over', gap: 90, alt: 'Bar chart: with five members a second candidate starts before the first call arrives in 67 percent of the elections if the waiting times are spread over 0.1 seconds, in 29 percent with 0.3 seconds, in 10 percent with 1 second' });
  src(s, 'Own calculation: five signs of life per second, 20 ms for a message', 5.7, 6.55, 7.03);

  // ──────────────── G6
  s = D.deep(
    'E1.G6',
    'Text left',
    'Which measurements hold a formation?',
    [
      'Choose sensors for a formation by what each robot has to measure.',
      'With **offsets** all robots need a common north, for example from a compass. Few links are enough.',
      'With **distances** alone no common north is needed. But a frame with four links can bend (left). In the plane n robots need at least **2n − 3** links in the right places.',
      'With satellite positions no link is needed. This is the drone show.',
    ],
    `THREE KINDS OF CONTROL (Oh, Park, Ahn, 2015)
POSITION: every robot knows its place in a common frame and drives to its own target. No links needed. If one robot is pushed away, the others do not react.

DISPLACEMENT: every robot measures the vector to its neighbours in axes with the same direction. The control is consensus with offsets, as on the main slide. A connected net is enough.

DISTANCE: only lengths are measured. The formation may turn as a whole. It must be rigid: no part can move without changing a length. In the plane 2n - 3 links are the minimum (each robot has two coordinates, minus three for moving and turning the whole). For ten robots 17. With the minimum number there can still be mirrored shapes, so more links are used in practice.

THE PICTURE: left, four robots with four links. The orange shape has the same four lengths. Middle, a fifth link, a diagonal, stops the bending: 2 x 4 - 3 = 5. But one robot may still stand on the other side of the diagonal, with the same five lengths. Right, six links: only one shape is left (and its mirror image as a whole).

The control of distances is nonlinear. It works near the wanted shape, and not from every start.`,
  );
  await fig(s, A + 'E1_part1_G6_fold.png', 'Three drawings of four robots: with four links the frame can bend, with five links two mirrored shapes are possible, with six links only one shape is left');
  D.table(
    s,
    [
      ['Each robot measures', 'Common north?', 'Links needed'],
      ['Its own position', 'yes', 'none'],
      ['The offset to neighbours', 'yes', 'n − 1'],
      ['The distance to neighbours', 'no', '2n − 3'],
    ],
    { x: 5.7, y: 4.1, w: 7.03, colW: [3.2, 1.95, 1.88], fs: 17, rowH: [0.5, 0.55, 0.55, 0.55] },
  );
  src(s, `Overview: ${cites('oh2015')}. The last column is the minimum`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G6',
    'Text left',
    'Why the wave grows: one transfer function',
    [
      'G tells how strongly a robot passes on a slow or fast swing of the robot in front. Above 1 the swing **grows** from robot to robot.',
      'With our delay of 0.5 s the largest value is **1.37**, for a swing with a period of 8 seconds. After seven robots the swing is about 9 times larger.',
      'Without any delay it is still 1.18. Who keeps a fixed distance and looks only to the front always makes some swings larger.',
      'With news from the first robot the whole factor stays below 1.6.',
    ],
    `STRING STABILITY
Each robot: acceleration = kx (gap - 2 m) + kv (speed difference), measured tau seconds ago. kx = 0.3, kv = 1.0, tau = 0.5 s. X_i is the position of robot i as a deviation from the steady drive. s is the Laplace variable, on the curve s = j omega.

Peaks of |G|: delay 0 s: 1.18; 0.25 s: 1.24; 0.5 s: 1.374 at 0.77 rad/s, a period of 8.2 s. After seven robots 1.374^7 = 9.2.

WHY ALWAYS ABOVE 1? For two integrators in the loop (force to position) the logarithm of |G| must be positive somewhere. Seiler, Pant and Hedrick (2004) show this for every linear controller that looks only at the robot in front and keeps a fixed distance.

WAYS OUT
1 News from the first robot, as in the lecture. In our row the factor from the first robot to robot 2, 3, ... 8 stays between 1.37 and 1.57.
2 A distance that grows with the speed ("two seconds behind the car in front").
3 Speed or acceleration of the robot in front by radio.

Small swings hide the problem. In the animation the robots stop completely, because the speed cannot become negative.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.2);
  D.eq(s, 'E1_part1_eq_tf', 5.8, 1.35, { fs: 17, w: 6.83, h: 1.2 });
  {
    const S = J.string,
      idx = S.w.map((_, i) => i).filter((i) => i % 5 === 0 && S.w[i] <= 3.05);
    lines(
      s, idx.map((i) => +S.w[i].toFixed(2)),
      [
        ['|G|, looks only at the one in front', idx.map((i) => +S.front[i].toFixed(3)), 'a'],
        ['1: passed on without change', idx.map(() => 1), 'g'],
      ],
      5.7, 2.7, 7.03, 3.35,
      { title: 'How much of a swing is passed on (delay 0.5 s)', xt: 'Frequency (rad/s)', xu: 0.5, xf: '0.0', x0: 0, x1: 3, lo: 0, hi: 1.5, unit: 0.5, fmt: '0.0', ls: 4 },
    );
  }
  D.txt(s, 'kₓ = 0.3, kᵥ = 1.0: gains for gap and speed. τ: delay', { x: 5.7, y: 6.1, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, `Own calculation. Theory: ${cites('seiler2004')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G6',
    'Text left',
    'Why the best assignment avoids collisions',
    [
      'Prove that drones with the smallest sum of **squared** ways never meet, if all fly straight and have always done the same part t of their way.',
      '**Step 1.** Exchange the goals of drones i and j. The sum must not become smaller. This gives the first line.',
      '**Step 2.** a is the difference of the two starts, b of the two goals. At time t the gap is (1 − t) a + t b. With a·b ≥ 0 it never falls below 1/√2 = 0.707 of the smaller one.',
    ],
    `THE PROOF
STEP 1: |g_i - s_i|^2 + |g_j - s_j|^2 <= |g_j - s_i|^2 + |g_i - s_j|^2. Multiply out, all squares cancel, and (s_i - s_j) . (g_i - g_j) >= 0 is left.

STEP 2: a = s_i - s_j, b = g_i - g_j. The middle term 2t(1-t) a.b is not negative. So |gap|^2 >= ((1-t)^2 + t^2) x min(|a|^2, |b|^2), and (1-t)^2 + t^2 is at least 1/2, at t = 1/2. Root of 1/2 = 0.707.

FOR OUR SHOW: smallest gaps in the standing pictures 1.96 and 1.82 m, so at least 1.82 x 0.707 = 1.29 m on the way. The calculation gives 1.82 m.

WITH PLAIN DISTANCES the proof does not work, and in our example the gap falls to 7 cm. The paths of the best assignment may still cross in the picture. The drones are at the crossing at different times.

THE CONDITION "the same part of the way": at the time t = 0.3 every drone must have done 30% of its own way. Starting and arriving together is not enough, if one speeds up earlier than another.

SAFETY: the proof is about points on straight lines. It protects no person: nobody stands under the drones.

LIMITS: real drones do not fly exactly straight, wind pushes them, and they need a safety distance because of the air stream of the others. This is why shows are planned with larger gaps.

This is the method CAPT (Turpin, Michael, Kumar, 2014). How to find the best assignment is in part 2.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, 'E1_part1_eq_swap', 5.85, 1.35, { fs: 21, w: 6.73, h: 1.0 });
  D.card(s, 5.7, 2.5, 7.03, 1.1);
  D.eq(s, 'E1_part1_eq_gap', 5.8, 2.5, { fs: 15, w: 6.83, h: 1.1 });
  D.table(
    s,
    [
      ['320 drones, orange to butterfly', 'Average way', 'Longest way', 'Smallest gap'],
      ['By chance, average of 300', '46 m', '106 m', '[[a|under 1 cm]]'],
      ['Smallest sum of ways', '15 m', '62 m', '[[a|7 cm]]'],
      ['Smallest sum of **squares**', '16 m', '31 m', '**1.8 m**'],
    ],
    { x: 5.7, y: 3.8, w: 7.03, colW: [2.73, 1.35, 1.35, 1.6], fs: 16, rowH: [0.72, 0.52, 0.52, 0.52] },
  );
  D.txt(s, 's: start, g: goal', { x: 5.7, y: 6.12, w: 7.03, h: 0.35, fontSize: 15, color: X.G });
  src(s, `Method: ${cites('turpin2014')}. Own calculation`, 5.7, 6.55, 7.03);

  // ──────────────── G7
  s = D.deep(
    'E1.G7',
    'Text left',
    'One meeting as a chain of frames',
    [
      'Calculate where the zero of B lies in the map of A, and how exact it is.',
      'Three transforms in a row: the place of A in its own map, what A **sees**, and the way back from B to its zero.',
      'The error has two parts. The position error is the same everywhere. The angle error grows with the distance **d**.',
      'At 30 m the second part is 15 times larger.',
    ],
    `THE CHAIN (A2.1 explains transforms)
Read the first formula from right to left: a point in map B, seen from robot B, seen from robot A, seen in map A.

T with A above and B below takes a point from the map of B into the map of A.

THE ERROR: sigma_p = 5 cm in x and in y, so root(2) x 5 = 7 cm. sigma_theta = 2 degrees = 0.035 rad, times 30 m = 1.05 m. Together root(0.07^2 + 1.05^2) = 1.05 m. 20,000 random repetitions give 1.05 m.

TWO MEETINGS 10 m apart, combined by least squares over positions and angles: 0.18 m. By hand: the two positions fix the direction to 0.05 x root(2) / 10 = 0.0071 rad. The two measured angles of 2 degrees add a little: together 0.0068 rad = 0.39 degrees. The room is 25 m from the middle between the meetings. So the error is root(0.05^2 + (25 x 0.0068)^2) = 0.177 m.

IN 3D the meeting gives six numbers. If both robots measure gravity with their inertial sensor, roll and pitch are known, and four numbers are left.

The errors of the paths of A and B inside their own maps are not in this formula. They need the pose graph on the slide after next.`,
  );
  formula(s, 'E1_part1_eq_frame', ['T: transform between two frames', 'A, B: zeros of the two maps', 'a, b: the two robots now'], 5.7, 1.35, 7.03, 1.45, { fs: 20, split: 3.7, size: 16 });
  formula(s, 'E1_part1_eq_room', ['σₚ: position error of the meeting', 'σθ: angle error in radians', 'd: distance of the place'], 5.7, 2.95, 7.03, 1.45, { fs: 17, split: 3.7, size: 16 });
  D.table(
    s,
    [
      ['Place 30 m away', 'Typical error'],
      ['One meeting (5 cm, 2°)', '1.05 m'],
      ['Two meetings, 10 m apart', '**0.18 m**'],
    ],
    { x: 5.7, y: 4.65, w: 7.03, colW: [4.4, 2.63], fs: 18, rowH: [0.5, 0.55, 0.55] },
  );
  src(s, 'Own calculation, 20,000 repetitions', 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G7',
    'Text left',
    'Program: the largest group that agrees',
    [
      'Each match is a pair of places: (x, y) in map A and (x, y) in map B.',
      'Two matches agree if the distance between their places is the same in both maps, up to 30 cm.',
      'The program tries all groups, the largest first. With 5 matches these are 31 groups, with 20 more than a million.',
      'Real programs therefore look for the largest **clique** in a graph, exactly or with a good approximation.',
    ],
    `PAIRWISE CONSISTENCY
With the five matches of the lecture the program returns 1, 2 and 3.

THE LIMIT of 30 cm is chosen for this example. In a real system it depends on the uncertainty of each match: the difference is divided by its expected error (Mahalanobis distance) and compared with a threshold of the chi-square distribution (Mangelson and others, 2018).

FULL MATCHES WITH ANGLE: if each match also measures the turn between the two robots, the test compares whole transforms: go from A to B with match 1, along the way of B, back with match 2, and along the way of A. The result must be close to "no movement".

WHY NOT RANSAC? RANSAC (C3) draws small random groups and counts how many others agree with the model. Here a small number of matches is compared pair by pair, before any model exists. Both reject outliers, and can be combined.

LIMIT OF THE METHOD: wrong matches that agree with each other. Then only more knowledge helps: other sensors, or matches from other places.`,
  );
  D.code(
    s,
    `from itertools import combinations
from math import dist

def agree(p, q, limit=0.3):
    return abs(dist(p[0], q[0])
               - dist(p[1], q[1])) < limit

def largest_group(matches):
    for size in range(len(matches), 0, -1):
        for group in combinations(matches, size):
            pairs = combinations(group, 2)
            if all(agree(p, q) for p, q in pairs):
                return group`,
    5.7, 1.35, 7.03, 4.7, 15.5,
  );
  src(s, `Idea: ${cites('mangelson2018')}. Tested with the five matches of the lecture`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G7',
    'Text left',
    'One graph over many robots',
    [
      'See what has to be sent to calculate one map in many robots.',
      'The common map is a pose graph (C4.2) with one more kind of spring: measurements **between** robots.',
      'With a centre, one computer minimises the whole sum.',
      'Without a centre, each robot changes only its own poses. It needs the poses at the other end of the orange springs, again and again. This takes time.',
    ],
    `DISTRIBUTED OPTIMISATION
e_ij(T) is the difference between the measured and the calculated transform from pose i to pose j, divided by its expected error. The first sum: what each robot r has measured alone. The second sum: measurements between robots.

FOUR SYSTEMS TO READ ABOUT
Choudhary and others (2017): distributed Gauss-Seidel. The robots take turns, each one solves its part with the others fixed.
Tian and others (2021): blocks of the problem are optimised in parallel, with a certificate that the result is the best possible one. Part of Kimera-Multi.
Kimera-Multi (2023): the field tests of the main slide. The table shows the average time of one calculation in the test with eight robots and 7.8 km.
Swarm-SLAM (Lajoie and Beltrame, 2024): for lasers and cameras. It chooses a small set of matches between robots that improves the map most, with the connectivity lambda_2 of E1.G1 as a measure.

WHY LAMBDA 2 AGAIN? A pose graph with a bottleneck is badly determined, in the same way as a net with a bottleneck agrees slowly.

LINKS: least squares on graphs is in C4.G4.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, 'E1_part1_eq_pgo', 5.8, 1.35, { fs: 18, w: 6.83, h: 1.35 });
  D.table(
    s,
    [
      ['', 'One computer', 'Each robot its part'],
      ['Sent once', 'All measurements to the centre', 'Fingerprints and matches'],
      ['Sent again and again', 'The finished map', 'Poses at the borders'],
      ['Average time, 8 robots', '**1.65 s**', '174 s'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [1.95, 2.55, 2.53], fs: 16, rowH: [0.55, 0.75, 0.75, 0.6] },
  );
  D.txt(s, 'T: poses of all robots, e: measured minus calculated, r: robot', { x: 5.7, y: 6.0, w: 7.03, h: 0.45, fontSize: 14, color: X.G });
  src(s, cites('choudhary2017', 'tian2021', 'tian2023', 'lajoie2024'), 5.7, 6.55, 7.03);

  // ──────────────── G8
  s = D.deep(
    'E1.G8',
    'Text left',
    'How much are ten measurements worth?',
    [
      'Calculate how many **independent** measurements your team has.',
      'The errors of two robots are correlated: ρ is 0 if they have nothing in common, and 1 if they are equal.',
      'The first part of the formula shrinks with n. The second part stays, however many robots measure.',
      'With ρ = 0.5 even a very large team is worth fewer than **two** independent measurements. For every ρ above 0 the limit is 1 / ρ.',
    ],
    `CORRELATION
sigma^2: variance of the error of one robot. z with a bar: the average of n measurements.

OUR EXAMPLE on the main slide: own error 1 m, common error 1 m. sigma^2 = 1 + 1 = 2. rho = common variance / whole variance = 1/2. For n = 10: 2 x (0.1 + 0.9 x 0.5) = 1.1, root = 1.05 m.

WORTH: n_eff = n / (1 + (n - 1) rho). For n = 10: 10 / 5.5 = 1.8. For n = 100: 1.98. The limit is 1 / rho = 2. For rho = 0 there is no limit.

NEGATIVE CORRELATION is possible, too: the errors partly cancel, and the team is worth MORE than n. Example: 100 robots with rho = -0.005. n_eff = 100 / (1 - 99 x 0.005) = 198. But if all pairs have the same rho, it cannot be smaller than -1 / (n - 1), here -0.0101, because a variance cannot be negative. So in a large team only a very small negative correlation between all pairs is possible.

SMALL CORRELATIONS MATTER: with rho = 0.1 and 100 robots n_eff = 100 / 10.9 = 9.2.

HOW TO FIND THE COMMON PART: compare the errors of the robots at places where the truth is known. If they often have the same sign, there is a common cause.

WHAT HELPS: different sensors, different maps, different directions, different training data. This is the same reason why the trees of a random forest are trained on different data.`,
  );
  formula(s, 'E1_part1_eq_corr', ['n: number of robots', 'σ²: variance of one', 'ρ: correlation'], 5.7, 1.35, 7.03, 1.35, { fs: 18, split: 4.5, size: 16 });
  {
    const n = [1, 2, 5, 10, 20, 50, 100],
      eff = (r) => n.map((v) => +(v / (1 + (v - 1) * r)).toFixed(2));
    D.table(
      s,
      [
        ['Robots', 'ρ = 0', 'ρ = 0.1', 'ρ = 0.5'],
        ...[1, 3, 4, 6].map((i) => [String(n[i]), String(n[i]), eff(0.1)[i].toFixed(1), i === 6 ? '**' + eff(0.5)[i].toFixed(1) + '**' : eff(0.5)[i].toFixed(1)]),
      ],
      { x: 5.7, y: 2.95, w: 7.03, colW: [1.6, 1.8, 1.8, 1.83], fs: 18, rowH: [0.52, 0.52, 0.52, 0.52, 0.52] },
    );
  }
  key(s, 'So many independent measurements would be worth the same.', 5.7, 5.75, 7.03, 0.65);
  src(s, 'Own calculation', 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G8',
    'Text left',
    'Covariance intersection for two robots',
    [
      'Combine two estimates **without** knowing how their errors belong together, and never claim too much.',
      'P is the covariance matrix: a table that says how wrong each number can be, and how the errors hang together (C3.3).',
      'The information of both is added as in the Kalman filter, but with the weights ω and 1 − ω. So nothing counts twice.',
      'If the errors are independent, the result is more careful than necessary.',
    ],
    `COVARIANCE INTERSECTION (Julier and Uhlmann, 1997). C3.G16 introduces the rule. Here we use it for a team.

THE EXAMPLE: robot A is sure in y, robot B is sure in x. P_A = diag(4, 0.5), P_B = [[0.7, 0.4], [0.4, 3.0]], in square metres. Sums of the variances (traces): 4.5 and 3.7.

AS IF INDEPENDENT: P^-1 = P_A^-1 + P_B^-1. Trace 0.99. We tried 20,000 possible correlations between A and B: in 89% of them the true uncertainty was larger than claimed in at least one direction.

COVARIANCE INTERSECTION with omega = 0.456: trace 1.97. In none of the 20,000 cases was the true uncertainty larger than claimed.

THE NAME: the green ellipse contains the intersection of the ellipses of A and B, for every omega. No known correlation can make the true result leave it.

"Never claims too much" is called consistent: P minus the true covariance has no negative eigenvalue. It is proved under the condition that P_A and P_B themselves are consistent.`,
  );
  await fig(s, A + 'E1_part1_G8_ellipses.png', 'Drawing: uncertainty ellipses of robot A and robot B, the larger ellipse of covariance intersection through their crossing points, and the too small ellipse of the calculation as if independent');
  D.card(s, 5.7, 5.05, 7.03, 1.35);
  D.eq(s, 'E1_part1_eq_ci', 5.8, 5.05, { fs: 16, w: 6.83, h: 1.35 });
  src(s, `Method: ${cites('julier1997')}. Own example`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G8',
    'Text left',
    'How to choose the weight, with a program',
    [
      'ω is a free number between 0 and 1. For **every** value the result is safe.',
      'Usual choice: the ω with the smallest trace of P. In our example it is 0.46, and the trace is 1.97.',
      'The smallest determinant gives 0.50. For several robots there are also quick approximations.',
      'If one robot is better in all directions, ω becomes 1 or 0, and the worse one is ignored.',
    ],
    `CHOICE OF OMEGA
Trace: sum of the variances. Determinant: its root is proportional to the area of the ellipse. If the two matrices are different, both have a single minimum, so a simple search in one dimension is enough. If they are equal, every omega gives the same P, so there is no best value, and the search stops somewhere (here near 1). But the estimate x still depends on omega, because the two estimates xa and xb are different. Then take omega = 0.5. The function minimize_scalar of SciPy does it.

Hurley (2002) shows that the rule with the determinant belongs to a general rule for probability distributions, the geometric average p_A^omega x p_B^(1 - omega), normalised. So the idea also works for grid maps and other distributions.

WHEN PARTS ARE KNOWN TO BE INDEPENDENT: split each covariance into a known independent part and the rest, and use the careful rule only for the rest (split covariance intersection). This wastes less.

IN MANY-ROBOT SYSTEMS it is often better to keep a list of who has met whom, and then calculate exactly (Bahr and others, 2009), or to exchange measurements with labels instead of estimates.

TEST, with NumPy arrays: xa = [0, 0], Pa = [[4, 0], [0, 0.5]], xb = [1, 1], Pb = [[0.7, 0.4], [0.4, 3.0]]. The function returns x = [0.78, 0.15], a P with the trace 1.97, and w = 0.456.`,
  );
  D.code(
    s,
    `import numpy as np
from numpy.linalg import inv
from scipy.optimize import minimize_scalar

def fuse(xa, Pa, xb, Pb):
    def P(w):
        return inv(w * inv(Pa) + (1 - w) * inv(Pb))
    w = minimize_scalar(lambda w: np.trace(P(w)),
                        bounds=(0, 1),
                        method="bounded").x
    x = P(w) @ (w * inv(Pa) @ xa
                + (1 - w) * inv(Pb) @ xb)
    return x, P(w), w`,
    5.7, 1.35, 7.03, 4.85, 15,
  );
  src(s, cites('julier1997', 'hurley2002', 'bahr2009'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G8',
    'Text left',
    'Ten robots that pass estimates around',
    [
      'Each robot in a ring measures once, with an error of 1 metre. Then it combines its estimate with those of its two neighbours, round after round.',
      '**As if independent:** after ten rounds the team claims 4 **millimetres**. It is wrong by 34 centimetres.',
      '**Covariance intersection** claims 1 metre: safe, but far too careful.',
      '**Labels:** after five rounds each robot has all ten measurements, and claims what is true.',
    ],
    `THREE WAYS TO PASS NEWS AROUND
Real error after 2, 5 and 10 rounds with averaging: 0.48, 0.39 and 0.34 m. The best possible value with ten measurements is 1 / root(10) = 0.32 m.

AS IF INDEPENDENT the claimed error is divided by root(3) in every round: 0.33, 0.064, 0.004 m. After 20 rounds the team is sure to a hundredth of a millimetre. No measurement was added after the start.

COVARIANCE INTERSECTION with equal weights (1/3 each) gives the plain average of the three estimates with the claim 1 m, in every round. Because all claims are equal, every choice of the weights gives the same claim of 1 m. But the estimate, and with it the real error, depends on the weights: 0.34 m belongs to equal weights. With all the weight on its own value a robot would learn nothing, and its error would stay 1 m. The rule cannot know that the ten first measurements were independent.

LABELS: each robot passes on the list of measurements with number and owner. In a ring of ten the farthest robot is five steps away. This needs memory and longer messages.

BETWEEN THE TWO there are methods that average information vectors and information matrices with consensus and correct the number of robots (Battistelli and Chisci, 2014, describe a family of them).

This is the calculation behind the slide "The echo of my own voice".`,
  );
  D.table(
    s,
    [
      ['After ten rounds', 'Claims', 'Real error'],
      ['As if independent', '[[a|0.004 m]]', '0.34 m'],
      ['Covariance intersection', '1.00 m', '0.34 m'],
      ['With labels', '**0.32 m**', '**0.32 m**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.1, 1.95, 1.98], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68] },
  );
  key(s, 'The estimates of the first two are the same. Only the **claim** differs. A robot that trusts the first claim would ignore every new measurement.', 5.7, 4.2, 7.03, 1.5, { fs: 19 });
  src(s, `Own calculation. More methods: ${cites('battistelli2014')}`, 5.7, 6.55, 7.03);

  // ──────────────── G9
  s = D.deep(
    'E1.G9',
    'Text left',
    'What kind of problem is team learning?',
    [
      'Recognise the standard problem, and why it is hard.',
      '**Dec-POMDP**: a decision process (D2.1) where each robot sees only its own observation, and all share one reward.',
      'Finding the best policies is far harder than for one robot: NEXP-complete, already for **two**.',
      'So practical methods look for good policies, not for the best.',
    ],
    `DEC-POMDP: decentralised partially observable Markov decision process.
S: states of the world. A_i: actions of robot i. T: probability of the next state for a state and a joint action. R: common reward. O_i: what robot i observes. gamma: discount, here 0.97.

COMPLEXITY: Bernstein and others (2002). One robot that sees everything: solvable in polynomial time. Two robots with a common goal but different observations: NEXP-complete. In plain words: it is proved that no method can solve all such problems in polynomial time.

INDEPENDENT LEARNERS: each robot uses Q-learning (D2.1) as if it were alone (Tan, 1993). The proof of convergence (Watkins and Dayan, 1992) needs a world that does not change, so it does not hold here. In our corridor it works all the same: 200 of 200 trainings.

SIMPLIFIED: in our corridor both robots see everything. So it is the special case without hidden information.

OTHER GOALS: if the robots have different rewards, the problem is a stochastic game. Then "best" is replaced by an equilibrium: no robot can improve alone.

The book of Albrecht and others explains all this with exercises.`,
  );
  D.table(
    s,
    [
      ['Part', 'In our corridor'],
      ['States S', 'Places of A and B'],
      ['Actions A₁, A₂', '4 for each robot, so 16 together'],
      ['Transition T', 'Both move at once. Two in one cell: a bump'],
      ['Reward R', '+10 both arrived, −3 bump, otherwise −1'],
      ['Observations O₁, O₂', 'Both see both places'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 4.63], fs: 17, rowH: [0.55, 0.64, 0.64, 0.64, 0.64, 0.64] },
  );
  key(s, 'Each robot sees all places, but not the next move of the other.', 5.7, 5.5, 7.03, 0.95);
  src(s, cites('bernstein2002', 'tan1993', 'watkins1992', 'albrecht2024'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G9',
    'Text left',
    'A common critic for the training',
    [
      'The **policy** π of robot i (weights θ) uses only its own observation o. The **advantage** A says how much better the joint action was than usual. It may use the whole state s, as it is needed only in training.',
      'If the critic knows the actions of all, the moves of the others are no surprise any more. But their policies still change.',
      'With **shared parameters** all robots use one network, with their own number as an input.',
    ],
    `CENTRALISED CRITIC
Policy gradient as in D2.6, one for each robot. theta_i: the numbers inside the policy of robot i. J_i: expected sum of rewards. The expected value runs over the experience.

MADDPG (Lowe and others, 2017): uses the gradient for policies without chance (deterministic), not exactly the formula of the slide. Off-policy, one critic for each robot that sees all observations and actions. Works also with different goals.

MAPPO (Yu and others, 2022): PPO with a critic that sees the global state. The authors report that it matches or beats more complicated methods in several cooperative test games. The simple version without a common critic (IPPO) is often close.

PARAMETER SHARING: all experience trains the same weights. It needs robots of the same kind, or an input that tells the kind. If roles must differ, the number of the robot as an input makes it possible.

WHAT THE CRITIC SEES matters: too much information (all raw observations of all robots) makes learning slow.

For the reality gap the same rules hold as for one robot (D2.2): randomise delays and losses of messages, too.`,
  );
  formula(s, 'E1_part1_eq_pg', null, 5.7, 1.35, 7.03, 1.15, { fs: 18 });
  D.table(
    s,
    [
      ['Method', 'In training', 'In use'],
      ['Independent learners', 'Own observation only', 'Own observation'],
      ['**MADDPG**, 2017', 'Critic with all observations and actions', 'Own observation'],
      ['**MAPPO**, 2022', 'PPO, critic with the global state', 'Own observation'],
      ['One joint policy', 'Everything', '[[a|Everything, needs radio]]'],
    ],
    { x: 5.7, y: 2.7, w: 7.03, colW: [2.2, 2.75, 2.08], fs: 16, rowH: [0.5, 0.55, 0.75, 0.75, 0.75] },
  );
  src(s, cites('lowe2017', 'yu2022'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G9',
    'Text left',
    'Putting the team value together',
    [
      'Each robot learns its own value Q. The value of the team is their **sum** (VDN), or a function that rises with each of them (QMIX).',
      'Then the best action of each robot alone is also the best for the team. So the team need not try 1,048,576 combinations.',
      'The limit: some teams do not fit into this form. The table shows one. Pushing alone is bad, pushing **together** is best.',
    ],
    `VALUE DECOMPOSITION
VDN: Sunehag and others (2017). QMIX: Rashid and others (2018), a small network with positive weights mixes the single values. The weights depend on the global state, which is known in training.

THE CONDITION: dQ_team / dQ_i >= 0. Then argmax over the joint action = the argmax of every robot for itself.

WHY THE TABLE DOES NOT FIT: for robot A, "push" is better than "wait" if B pushes (10 against -5) and worse if B waits (-5 against 0). In a monotonic function the order of A's actions cannot depend on what B does. So QMIX cannot represent this table. If B pushes in fewer than a quarter of the rounds, pushing gives A less than waiting on average: 10 p - 5 (1 - p) is smaller than -5 p for p below 1/4. Then both learn to wait.

THE SAME PROBLEM in independent learning: during exploration the partner acts by chance, so careful actions look better than they are. This is called relative overgeneralisation.

WHAT HELPS: a critic that sees both actions, more expressive decompositions, or messages before acting.`,
  );
  formula(s, 'E1_part1_eq_vdn', null, 5.7, 1.35, 7.03, 1.3, { fs: 18 });
  D.table(
    s,
    [
      ['Two robots, one heavy box', 'B waits', 'B pushes'],
      ['**A waits**', '0', '−5'],
      ['**A pushes**', '−5', '**+10**'],
    ],
    { x: 5.7, y: 2.9, w: 7.03, colW: [3.4, 1.8, 1.83], fs: 19, rowH: [0.58, 0.68, 0.68] },
  );
  key(s, 'If B pushes in fewer than a quarter of the rounds, pushing looks bad for A. If both learn this, they miss the best result.', 5.7, 5.1, 7.03, 1.05, { fs: 18 });
  src(s, `${cites('sunehag2017', 'rashid2018')}. Table: own example`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G9',
    'Text left',
    'Credit: two ways to share ten boxes',
    [
      'In the lecture C earned 0, because D would have delivered the same two boxes. But C has worked, too.',
      'The **Shapley value** φ asks: how much does a robot add, on average over all orders in which the team can be put together?',
      'Now C gets 1, and the shares add up to 10.',
      'It needs the result of every possible team S. With 4 robots these are 16, with 20 more than a million.',
    ],
    `CREDIT
OUR MODEL of the ten boxes: 4 can only be delivered by A, 3 only by B, 1 only by D, 2 by C or D. This gives the numbers of the lecture: without A 6, without B 7, without C 10 (D delivers the common two), without D 4 + 3 + 2 = 9.

SHAPLEY VALUE (1953): the two common boxes are shared between C and D, one each. So A 4, B 3, C 1, D 2. Sum 10.

DIFFERENCE REWARD: result of the team minus the result without me (Wolpert and Tumer, 2001). It has a useful property for learning: what improves my share also improves the team. So it is a good reward although the sum is wrong.

COMA (Foerster and others, 2018) estimates such a difference with the common critic: compare my action with the average over all my possible actions, weighted by my policy, while the others keep theirs. In the formula of the main slide "without me" is replaced by "with another action". No new simulation is needed.

v(S): boxes that the team S delivers. |S|: its size. n: all robots.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.25);
  D.eq(s, 'E1_part1_eq_shap', 5.8, 1.35, { fs: 18, w: 6.83, h: 1.25 });
  D.table(
    s,
    [
      ['Robot', 'Boxes without it', 'Difference', 'Shapley value'],
      ['A', '6', '4', '4'],
      ['B', '7', '3', '3'],
      ['C', '10', '**0**', '**1**'],
      ['D', '9', '1', '2'],
      ['**Sum**', '', '8', '**10**'],
    ],
    { x: 5.7, y: 2.75, w: 7.03, colW: [1.3, 2.1, 1.7, 1.93], fs: 16, rowH: [0.42, 0.4, 0.4, 0.4, 0.4, 0.4] },
  );
  key(s, 'For learning, the difference is enough: what improves my share also improves the team. If a prize must be divided, the sum has to be right.', 5.7, 5.4, 7.03, 1.05, { fs: 17 });
  src(s, cites('shapley1953', 'wolpert2001', 'foerster2018'), 5.7, 6.55, 7.03);

  // ──────────────── G10
  s = D.deep(
    'E1.G10',
    'Text left',
    'Measure it: cross-play',
    [
      'Test a learned team in a way that shows whether it can work with others.',
      '**Self-play** is the result with its own partner. **Cross-play** is the average over all partners from other trainings.',
      'Our corridor: self-play 100%, cross-play 72%.',
      'The picture has one point for each pair. The two teal blocks are the two customs. A line of one colour is a robot that arrives, or fails, with many partners of one custom.',
    ],
    `CROSS-PLAY
m: number of trainings (200). pi_i^A: robot A from training i. pi_j^B: robot B from training j. J: result, here 1 if both arrive in 40 steps. The formula leaves out the diagonal, i = j.

HOW TO READ THE PICTURE: rows are robots A, columns are robots B, sorted by custom. Teal: both arrive. Orange: they block each other. The two teal blocks: the same custom (93%). The two other blocks: different customs (50%).
THE LINES: a robot whose table has a useful entry for the unusual situation arrives with many partners of the other custom, another robot with few. But no robot fails with all strangers: the worst A arrives with 83 of 199, the worst B with 91.

A LOW CROSS-PLAY RESULT WITH HIGH SELF-PLAY means: the team has found a secret custom. In a report about a learned team, always give both numbers.

HOW MANY TRAININGS? With groups of 20 the numbers of the blocks change between 87% and 98%, and between 41% and 62%. With five trainings one can get almost any result. So give the number of trainings, and the spread.

WITH PEOPLE: the final test is a real person. Strouse and others (2021) compared trained partners with human players in a cooking game.`,
  );
  await fig(s, A + 'E1_part1_G10_partners.png', 'Matrix of 200 by 200 pairs, sorted by custom: robots with the same custom mostly arrive, robots with different customs block each other in half of the cases');
  formula(s, 'E1_part1_eq_xp', ['m: number of trainings', 'J: part of the pairs that arrive'], 5.7, 5.1, 7.03, 1.25, { fs: 17, split: 4.2, size: 16 });
  src(s, `Own calculation. The idea of the measure: ${cites('hu2020')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G10',
    'Text left',
    'Training for partners that you do not know',
    [
      'Prepare a robot for strangers.',
      '**A group that learns together.** Ten A and ten B change partners. In 43 of 60 runs the group had one custom.',
      '**A trained group as a teacher.** First many partners, then one robot with all of them.',
      '**No arbitrary customs.** Do not count on one of two equal solutions.',
    ],
    `METHODS
GROUP: 60 runs with ten A and ten B, a new partner by chance in every round. At the end 99.98% of the pairs inside the group arrive. But the group is a village with its own custom: for a visitor from another village the problem is the same.

TRAINED GROUP AS A TEACHER: this is the idea of fictitious co-play (Strouse and others, 2021). It also uses unfinished versions of the partners, so that the learner meets beginners. Our bars on the main slide (73%, 75%, 80%, 92%) are a simple version with finished partners only.

SYMMETRY: other-play (Hu and others, 2020). In training the partner sees a mirrored or renamed version of the world. Then a custom such as "I go left" does not pay, because the partner's left is my right. What remains are solutions that both can find without a custom. In our corridor there is none: somebody has to give way. So a rule or a signal is needed.

AD HOC TEAMWORK: Stone and others (2010) formulated the task: one robot joins a team of unknown members, without a common training. It has to find out quickly which kind of partner it has.

THE RULE: B may not drive into the niche, in the training and in the test. 200 trainings, 39,800 pairs of strangers that all know the rule: 97% arrive. This is another test than in the first two rows of the table. If only A knows the rule and meets the 100 strangers of these rows, 68% arrive. It is not 100%, because some robots have hardly practised the rare situations.

WEAK POINTS: twenty partners need twenty trainings before. The group has its own custom, so its 100% says nothing about strangers. And for a rule, somebody has to decide it, and all have to know it.`,
  );
  D.table(
    s,
    [
      ['Trained with', 'Tested with', 'Both arrive'],
      ['One partner', '100 strangers', '73%'],
      ['20 finished partners', 'The same 100', '**92%**'],
      ['The rule “A gives way”', 'The same 100, without the rule', '68%'],
      ['The rule “A gives way”', 'Strangers with the rule', '**97%**'],
      ['Ten and ten together', 'The same group', '100%'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.7, 3.03, 1.3], fs: 16.5, rowH: [0.5, 0.48, 0.48, 0.72, 0.72, 0.48] },
  );
  key(s, 'If both customs are equally good, a **rule** or a **signal** that all know has to decide.', 5.7, 5.05, 7.03, 1.2, { fs: 19 });
  src(s, `${cites('strouse2021', 'hu2020', 'stone2010')}. Numbers: own calculation`, 5.7, 6.55, 7.03);
};
