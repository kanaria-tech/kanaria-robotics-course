// third part of deck E1_2: Go deeper, E1.G11 to E1.G21
// The programs on these slides are tested by E1_part2_check_slide_code.py: it takes the text out of these files and runs it.
module.exports = async (H, { T, M, P, J, Z }) => {
  const { D, X, A, G, src, box, cites, key, bar } = H;
  const n0 = (v) => Math.round(v);
  let s;
  // a small table of numbers with coloured cells
  const grid = (s, head, rows, x, y, w, cw, rh = 0.5, fs = 19) => D.table(s, [head, ...rows], { x, y, w, colW: cw, fs, rowH: [rh * 0.9, ...rows.map(() => rh)], align: 'center' });

  D.deepOpener(
    [
      ['E1.G11', 'The Hungarian method', 'Zeros in a table, a proof with prices, speed'],
      ['E1.G12', 'How far from the best can an auction be?', 'Bad cases, proved limits, an auction that finds the best'],
      ['E1.G13', 'Conflict-based search', 'The tree of rules, the program, and where it gets slow'],
      ['E1.G14', 'Push and make room', 'Priority inheritance with backtracking as a program'],
      ['E1.G15', 'When is there a plan?', 'Halls without a plan, well-formed halls, hard and easy'],
      ['E1.G16', 'Plans that survive delays', 'From times to an order, with program and measurements'],
      ['E1.G17', 'Deadlock', 'Four conditions, and a test that finds the ring'],
      ['E1.G18', 'VDA 5050 field by field', 'Order, update, state, zones and errors'],
      ['E1.G19', 'The formula of the queue', 'Why 90% is too much, and why the half is there'],
      ['E1.G20', 'Can we be sure that an order arrived?', 'Two generals, order numbers, levels of MQTT'],
      ['E1.G21', 'A* with time as a program', 'The search of the booked cells, line by line'],
    ],
    `GO DEEPER
Eleven items for readers who want the proofs, the programs, the limits and the literature. They need averages, simple algebra and Python. Only E1.G19 needs a little probability (A0).

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

All programs on these slides were run. The lines are the tested ones.`,
  );

  // ──────────────── G11
  s = D.deep(
    'E1.G11',
    'Text left',
    'The Hungarian method: make zeros',
    [
      'You learn to find the best assignment by hand, and to prove that it is the best.',
      'Subtract the smallest number of each **row**. Every robot takes exactly one box, so every assignment gets cheaper by the same amount. The winner stays the winner.',
      'Then do the same with each **column**.',
      'If every robot can take a zero, and no two take the same box, you are finished. A total of zero cannot be beaten.',
    ],
    `BY HAND
The table of the three robots and three boxes. Row minima 4, 5, 8. After that the column minima are 0, 1, 2.
Robot 2 has only one zero: box 1. Robot 1 then takes box 2, and robot 3 box 3.
We subtracted 4 + 5 + 8 + 0 + 1 + 2 = 20 in total. So the assignment with only zeros costs 20 in the first table.

THE NAME: Harold Kuhn published the method in 1955. He called it Hungarian because it uses ideas of the Hungarian mathematicians Dénes Kőnig and Jenő Egerváry.

FORBIDDEN PAIRS (a robot without a fork) get a very large number. At the end check that no forbidden pair was chosen. This happens if there is no complete assignment without them.
MORE BOXES THAN ROBOTS: add robots that do not exist, with cost zero for every box. Their boxes wait.`,
  );
  {
    const H0 = ['', 'Box 1', 'Box 2', 'Box 3'], cw = [1.15, 0.72, 0.72, 0.72];
    grid(s, H0, [['Robot 1', '4', '5', '9'], ['Robot 2', '5', '12', '13'], ['Robot 3', '8', '9', '10']], 5.7, 1.75, 3.31, cw, 0.5, 15);
    grid(s, H0, [['Robot 1', '0', '1', '5'], ['Robot 2', '0', '7', '8'], ['Robot 3', '0', '1', '2']], 9.42, 1.75, 3.31, cw, 0.5, 15);
    grid(s, H0, [['Robot 1', '0', '[[k|0]]', '3'], ['Robot 2', '[[k|0]]', '6', '6'], ['Robot 3', '0', '0', '[[k|0]]']], 5.7, 4.3, 3.31, cw, 0.5, 15);
    D.txt(s, '**1** Seconds', { x: 5.7, y: 1.35, w: 3.3, h: 0.36, fontSize: 15 });
    D.txt(s, '**2** Rows minus 4, 5, 8', { x: 9.42, y: 1.35, w: 3.31, h: 0.36, fontSize: 15 });
    D.txt(s, '**3** Columns minus 0, 1, 2', { x: 5.7, y: 3.9, w: 3.31, h: 0.36, fontSize: 15 });
    key(s, 'Subtracted: 4 + 5 + 8 + 0 + 1 + 2 = **20**. This is the best total.', 9.42, 4.3, 3.31, 1.95, { fs: 17 });
  }
  src(s, cites('kuhn1955'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G11',
    'Text left',
    'When the zeros are not enough',
    [
      'Another table: robots 2 and 3 both have their only zero at box 1.',
      '**Cover** all zeros with as few lines as possible, here row 1 and column 1. Two lines for three robots: not finished.',
      'Take the smallest number without a line, here **2**. Subtract it everywhere where there is no line, and add it where two lines cross.',
      'A new zero appears. Repeat until every robot has its own zero.',
    ],
    `THE REPAIR STEP
First table: 4, 5, 9 / 5, 12, 13 / 8, 14, 15. Rows minus 4, 5, 8; columns minus 0, 1, 5. This gives the left table.
The best with zeros: only two robots get one.

WHY IS THE REPAIR ALLOWED? It is the same as: subtract 2 from every row without a line, and add 2 to every column with a line. These are again rows and columns, so the winner stays the same. All numbers stay zero or larger.

RESULT: robot 1 box 2 (5), robot 2 box 1 (5), robot 3 box 3 (15). Together 25.
Check with the amounts that were subtracted: rows 4, 7, 10; columns -2, 1, 5. The sum is 25.

HOW DO YOU FIND THE FEWEST LINES? By Kőnig's theorem their number is equal to the largest number of robots that can get a zero. A program finds both with one search. By hand: try.

EXERCISE: solve 7, 3, 6 / 2, 8, 5 / 4, 9, 1. (Answer: 3 + 2 + 1 = 6, without any repair.)`,
  );
  {
    const H0 = ['', 'Box 1', 'Box 2', 'Box 3'], cw = [1.15, 0.72, 0.72, 0.72];
    grid(s, H0, [['Robot 1', '0', '0', '0'], ['Robot 2', '0', '6', '3'], ['Robot 3', '0', '5', '**2**']], 5.7, 1.75, 3.31, cw, 0.55, 15);
    D.line(s, 6.8, 2.53, 9.0, 2.53, { w: 2.5, color: X.S }); // the two lines that cover all zeros
    D.line(s, 7.0, 2.28, 7.0, 3.84, { w: 2.5, color: X.S });
    grid(s, H0, [['Robot 1', '2', '[[k|0]]', '0'], ['Robot 2', '[[k|0]]', '4', '1'], ['Robot 3', '0', '3', '[[k|0]]']], 9.42, 1.75, 3.31, cw, 0.55, 15);
    D.txt(s, 'Before: two lines are enough', { x: 5.7, y: 1.35, w: 3.5, h: 0.36, fontSize: 15 });
    D.txt(s, 'After the repair with 2', { x: 9.42, y: 1.35, w: 3.31, h: 0.36, fontSize: 15 });
  }
  D.table(
    s,
    [
      ['Where', 'What to do', 'Example'],
      ['no line', 'minus 2', '5 becomes 3'],
      ['one line', 'nothing', '0 stays 0'],
      ['two lines cross', 'plus 2', '0 becomes 2'],
    ],
    { x: 5.7, y: 4.2, w: 7.03, colW: [2.4, 2.2, 2.43], fs: 17, rowH: [0.45, 0.45, 0.45, 0.45] },
  );
  D.txt(s, 'First table: 4, 5, 9 / 5, 12, 13 / 8, 14, 15. Best total: 5 + 5 + 15 = **25**.', { x: 5.7, y: 6.05, w: 7.03, h: 0.4, fontSize: 15 });
  src(s, `Method: ${cites('kuhn1955')}. Own example`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G11',
    'Text left',
    'A proof in one line: prices',
    [
      'Think of the subtracted amounts as **prices**: one for each robot (//u//) and one for each box (//v//).',
      'Rule: robot price plus box price is never more than the time of this pair.',
      'Then the sum of all prices is never more than the total of **any** assignment.',
      'If you find an assignment with exactly this total, nothing can be better. So you can check a result without knowing how it was found.',
    ],
    `DUALITY
This is linear programming: the prices are the solution of the dual problem. The method moves prices until both sides are equal.

THE PROOF: take any assignment. Each robot and each box appears in it exactly once. Add the rule for its three pairs. On the left you get all prices, on the right the total of this assignment.

EXAMPLE of the slide: prices of the robots 4, 5, 8, of the boxes 0, 1, 2. Check two pairs: robot 1 and box 3: 4 + 2 = 6, not more than 9. Robot 2 and box 1: 5 + 0 = 5, equal to 5.
The sum of the prices is 20. The assignment 5 + 5 + 10 = 20. So it is the best.

WHAT A PRICE MEANS: if the time of robot 2 grows by the same amount for every box, the total grows by this amount. The prices are not unique: add 1 to every robot and subtract 1 from every box, and the proof still works. So a single price says nothing about how many robots want a box.

WHY THIS IS USEFUL IN A PROGRAM: a test can check the answer of a library in a few lines, without trying all orders.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.95);
  D.eq(s, 'E1_part2_eq_dual', 5.85, 1.35, { fs: 17, w: 6.73, h: 0.95 });
  grid(
    s,
    ['', 'Box 1: **0**', 'Box 2: **1**', 'Box 3: **2**'],
    [
      ['Robot 1: **4**', '4 ≤ 4', '[[k|5 = 5]]', '6 ≤ 9'],
      ['Robot 2: **5**', '[[k|5 = 5]]', '6 ≤ 12', '7 ≤ 13'],
      ['Robot 3: **8**', '8 ≤ 8', '9 ≤ 9', '[[k|10 = 10]]'],
    ],
    5.7, 2.55, 7.03, [1.9, 1.71, 1.71, 1.71], 0.55, 17,
  );
  D.txt(s, 'Left: price of the robot plus price of the box. Right: seconds.', { x: 5.7, y: 4.85, w: 7.03, h: 0.36, fontSize: 15, color: X.G });
  key(s, 'Prices: 4 + 5 + 8 + 0 + 1 + 2 = 20. Assignment: 5 + 5 + 10 = 20. **Proved.**', 5.7, 5.35, 7.03, 0.9);
  src(s, `Idea: ${cites('kuhn1955')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G11',
    'Text left',
    'How fast, and what is inside SciPy?',
    [
      'For //n// robots the work in the worst case grows with //n//³. For large tables, twice as many robots then need about eight times as long.',
      'SciPy uses a later method of the same family: it adds one robot after the other and finds the cheapest chain of exchanges.',
      'The table of all distances is often the slower part. It needs one search over the whole map for each box.',
      'In a real hall new boxes come all the time. So one solves the problem again every few seconds.',
    ],
    `SPEED
The program behind linear_sum_assignment is a modified Jonker-Volgenant method without initialisation; the documentation names the article by Crouse (2016). It also works when the numbers of robots and boxes differ.

MEASURED on a laptop computer with random tables (median of five): 100 robots 0.0002 s, 1,000 robots 0.04 s, 3,000 robots 0.5 s. From 1,000 to 3,000 the time grows by the factor 12, not by 27. The n³ is the worst case.

THE DISTANCES: one search that starts at the box and goes backwards gives the distances from ALL cells to this box. So 1,000 boxes need 1,000 searches, not a million. The program of the exercise does this and keeps the results.

PATIENCE COMPARED WITH TRYING ALL: 20 robots have 2.4 x 10^18 orders. With a billion tries per second this takes 77 years.

A PRACTICAL PROBLEM: if the table changes a little, the best assignment can change for many robots at once. Then robots turn round in the middle of the way. So one gives the present job a small discount, or fixes a job as soon as the robot has started.`,
  );
  bar(s, ['100', '1,000', '3,000'], [['Seconds', [+J.time100.toFixed(4), +J.time1000.toFixed(2), +J.time3000.toFixed(1)], 't']], 5.7, 1.35, 7.03, 3.9, { title: 'Time for the best assignment (seconds)', xt: 'Robots and boxes', hi: 0.58, gap: 70, alt: 'Bar chart: 0.0002 seconds for 100 robots, 0.04 for 1,000 and 0.5 for 3,000' });
  key(s, 'For the sizes of real halls the calculation is not the problem. The distances are.', 5.7, 5.4, 7.03, 0.9);
  src(s, `Program: ${cites('crouse2016', 'scipy_lsa')}. Own measurement, median of five`, 5.7, 6.55, 7.03);

  // ──────────────── G12
  s = D.deep(
    'E1.G12',
    'Text left',
    'How bad can “smallest first” be?',
    [
      'You learn what is proved about simple rules, and when no promise is possible.',
      'In a **free table** the rule can be as bad as you like: here 101 against 4. Write 1,000 instead of 100, and it is 1,001.',
      'On a **floor** the numbers are distances, and detours limit them. The last robot can always drive over the places of the others.',
      'If every way is as long there as back, this gives a limit for two robots: never more than twice the best.',
    ],
    `THE PROOF FOR TWO ROBOTS
a: the smallest distance, robot 1 to box 1. d: what is left, robot 2 to box 2. The best assignment is the other one: b (robot 1 to box 2) and c (robot 2 to box 1).
Robot 2 could drive to box 1, from there to the place of robot 1, and then to box 2: d is at most c + a + b. The middle part is the way of robot 1 in the other direction. So the proof needs roads that are as long there as back.
a is the smallest number, so 2a is at most b + c.
Together: a + d is at most 2a + b + c, and this is at most 2(b + c).

For more robots this short proof does not work.

IN OUR RANDOM HALLS (2,000 halls each) the rule needed on average 5% more with 3 robots, 12% with 10 and 21% with 50. So the average case is much better than the worst case.

NUMBERS IN A TABLE ARE NOT ALWAYS SUCH DISTANCES: one-way streets, a robot without the right fork, a battery that is too weak, or a waiting time at the lift break the rule of detours. Then the promise is gone.`,
  );
  grid(s, ['', 'Box 1', 'Box 2'], [['Robot 1', '[[a|1]]', '[[k|2]]'], ['Robot 2', '[[k|2]]', '[[a|100]]']], 5.7, 1.35, 7.03, [2.43, 2.3, 2.3], 0.6);
  D.txt(s, 'Smallest first: [[a|1 + 100 = 101]]. Best: [[k|2 + 2 = 4]].', { x: 5.7, y: 3.2, w: 7.03, h: 0.45, fontSize: 18 });
  D.card(s, 5.7, 3.85, 7.03, 1.05);
  D.eq(s, 'E1_part2_eq_two', 5.9, 3.85, { fs: 22, w: 6.63, h: 1.05 });
  D.txt(s, '//a//: smallest distance (robot 1, box 1). //d//: the pair that is left (robot 2, box 2). //b//, //c//: the two distances of the best assignment.', { x: 5.7, y: 5.0, w: 7.03, h: 0.7, fontSize: 15 });
  key(s, 'Two robots, no one-way streets: at most twice the best way.', 5.7, 5.75, 7.03, 0.65);
  src(s, 'Own example and proof', 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G12',
    'Text left',
    'Several boxes: what is proved',
    [
      'Now each robot gets several boxes. In every round one box goes to the lowest bid.',
      'Bid “how much longer does my tour get”: the total is **never more than twice** the best total.',
      'For the latest finish the limit grows with the number of robots //n//.',
      'Limits speak about the worst floor. In 300 random halls the results were much better.',
    ],
    `THE TABLE (Lagoudakis and others, 2005). n robots. The slide shows only the upper limits: never worse than this. The authors also give floors on which the auction really is bad. The authors assume that all distances follow the rule of detours and are the same in both directions. For one-way streets or bids with waiting times the limits do not hold.
Bid "how much longer": for the total the worst case lies between 1.5 and 2; for the latest finish between n and 2n.
Bid "how late": for the total between n and 2n; for the latest finish between (n + 1)/2 and 2n.

WHY IS THE FIRST LIMIT 2? Three steps.
1 Look at one round. Some places are finished (the robots and the boxes that are given out), the others are open. Take the shortest way between a finished and an open place, with the length c. A robot could make a detour there and back. So the lowest bid is at most 2c.
2 Think of the shortest net of ways that connects every box with some robot. In every round one box becomes finished, and one way of the net that led from the finished part to the outside is not needed any more. It is at least as long as c. The net has as many ways as there are boxes. So all c together are at most as long as the net.
3 Every plan connects all boxes with robots. So the best plan is at least as long as the net.
Together: the auction pays at most twice the net, and so at most twice the best plan. We checked steps 1 and 2 with 400 random floors.

OUR NUMBERS (300 halls, exact best by trying all splits): total 1.01 times the best on average, 90% of the halls between 1.00 and 1.08. Latest finish with the right bid: 1.21 times (1.00 to 1.54). With the wrong bid ("how much longer") the latest finish is 1.51 times the best.

HOW TO READ IT: the average tells what you may expect. The limit tells what can never happen.`,
  );
  D.table(
    s,
    [
      ['Bid', 'Limit for the total', 'Limit for the latest finish'],
      ['how much **longer** is my tour?', '[[k|2 times]] the best', '2//n// times'],
      ['how **late** do I finish?', '2//n// times', '2//n// times'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 2.2, 2.43], fs: 16, rowH: [0.55, 0.8, 0.8] },
  );
  D.table(
    s,
    [
      ['Our 300 halls', 'Average', '90% of the halls'],
      ['total, bid “longer”', '1.01 times', '1.00 to 1.08'],
      ['latest finish, bid “late”', '1.21 times', '1.00 to 1.54'],
      ['latest finish, bid “longer”', '[[a|1.51 times]]', '1.00 to 2.18'],
    ],
    { x: 5.7, y: 3.75, w: 7.03, colW: [3.1, 1.75, 2.18], fs: 16, rowH: [0.45, 0.45, 0.45, 0.45] },
  );
  src(s, `Limits: ${cites('lagoudakis2005')}. Halls: own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G12',
    'Text left',
    'An auction that finds the best plan',
    [
      'So far a sold box stays sold. If robots may **outbid** each other, an auction can find the best assignment.',
      'Every box has a price, at first 0. A free robot takes the box with the largest gain: value minus price.',
      'It raises the price by the distance to its second choice, plus a small step //ε//. The old owner becomes free and bids again.',
      'For //n// robots and //n// boxes (//n// ≥ 2), whole numbers and 0 < //ε// < 1/n, the result is the best one.',
    ],
    `BERTSEKAS (1988)
value: how much the pair is worth, for example minus the seconds. gain: value minus the present price.

THE STEP ε is needed: without it two robots can bid for the same box for ever without raising its price. Try a table with two robots, two boxes and only zeros: with ε = 0 the program never ends.

THE LIMIT: the program looks for the LARGEST total value. Its result is at most n times ε smaller than the best value. If all values are whole numbers, two different totals differ by at least 1. So n ε < 1 is enough. If value = minus the seconds, the largest value is the smallest total time.

WE TESTED the program on the slide with 2,000 random tables of 2 to 7 robots and ε = 1/(n + 1): always the best total.

WHY IS THIS INTERESTING FOR ROBOTS? Every robot needs only its own values and the present prices. So the calculation can be spread over the robots. This needs many messages.

THE PROGRAM needs at least two robots, as many boxes as robots, and a finite number for every pair. With one robot there is no second choice, and the line with [-2] stops with an error.`,
  );
  D.code(
    s,
    `def auction(value, eps):
    n = len(value)
    price, owner = [0] * n, [None] * n
    free = list(range(n))
    while free:
        r = free.pop()
        gain = [v - p for v, p in zip(value[r], price)]
        best = gain.index(max(gain))
        second = sorted(gain)[-2]
        price[best] += gain[best] - second + eps
        if owner[best] is not None:
            free.append(owner[best])  # outbid
        owner[best] = r
    return owner             # owner of each box`,
    5.7, 1.35, 7.03, 4.0, 14,
  );
  D.card(s, 5.7, 5.5, 7.03, 0.85);
  D.eq(s, 'E1_part2_eq_eps', 5.9, 5.5, { fs: 21, w: 6.63, h: 0.85 });
  src(s, `Method: ${cites('bertsekas1988')}. Own program, tested with 2,000 random tables`, 5.7, 6.55, 7.03);

  // ──────────────── G13
  s = D.deep(
    'E1.G13',
    'Text left',
    'Conflict-based search: the tree of rules',
    [
      'You learn how a program finds the best plan for all without looking at 10²⁰ situations.',
      '**Below:** each robot searches its way alone, with A* and a list of rules such as “not in cell X at step 2”.',
      '**Above:** the program looks for the first conflict. Either A stays away or B does. So it makes two new lists.',
      'It always opens the list with the smallest total. The first plan without a conflict is the best one.',
    ],
    `THE EXAMPLE
A drives along the main road (6 steps). B crosses it at X (4 steps), C crosses it later at Y (8 steps). Together 18 steps.
First conflict: A and B in X at step 2.
LEFT: A may not be in X at step 2. A waits one step: 19. Now A is also one step later at Y, and C has already gone. No conflict: finished.
RIGHT: B waits one step: 19. But A and C still meet at Y at step 4. This list would need one more rule. It is never opened, because the left one is finished with the same total.

WHY IS THE RESULT THE BEST? In every plan without conflicts, A or B is not in X at step 2. So one of the two branches still contains the best plan. A list of rules never costs more than the best plan that obeys it. Because the smallest total is opened first, the first finished plan cannot be beaten.

TWO KINDS OF RULES: "not in this cell at this step", and "not over this edge at this step" (for two robots that change places).`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 4.95);
    box(s, 'No rules: total 18', 'A and B meet in X at step 2', 7.6, 1.55, 3.2, 0.95, X.DK, { fs: 17, fs2: 15 });
    D.line(s, 8.6, 2.55, 7.6, 3.2, { w: 3, color: X.DK, arrow: true });
    D.line(s, 9.8, 2.55, 10.85, 3.2, { w: 3, color: X.DK, arrow: true });
    D.txt(s, 'rule for A', { x: 6.1, y: 2.65, w: 1.8, h: 0.4, fontSize: 15, color: X.G, align: 'right' });
    D.txt(s, 'rule for B', { x: 10.55, y: 2.65, w: 1.8, h: 0.4, fontSize: 15, color: X.G });
    box(s, 'A waits: total 19', 'no conflict', 5.95, 3.25, 3.1, 0.95, X.OK, { fs: 17, fs2: 15 });
    box(s, 'B waits: total 19', 'A and C meet in Y', 9.4, 3.25, 3.1, 0.95, X.A, { fs: 17, fs2: 15 });
    // the road
    const x0 = 6.4, y0 = 5.35, d = 0.8;
    D.line(s, x0, y0, x0 + 6 * d, y0, { w: 5, color: 'B9C3CB' });
    D.line(s, x0 + 2 * d, 4.55, x0 + 2 * d, 6.15, { w: 5, color: 'B9C3CB' });
    D.line(s, x0 + 4 * d, 4.55, x0 + 4 * d, 6.15, { w: 5, color: 'B9C3CB' });
    D.dot(s, x0 - 0.2, y0 - 0.2, 0.4, X.T, 'A', { fs: 14 });
    D.dot(s, x0 + 2 * d - 0.2, 5.9, 0.4, X.S, 'B', { fs: 14 });
    D.dot(s, x0 + 4 * d - 0.2, 5.9, 0.4, X.P, 'C', { fs: 14 });
    D.txt(s, '**X**', { x: x0 + 2 * d + 0.08, y: 4.9, w: 0.4, h: 0.36, fontSize: 16 });
    D.txt(s, '**Y**', { x: x0 + 4 * d + 0.08, y: 4.9, w: 0.4, h: 0.36, fontSize: 16 });
  }
  src(s, `Method: ${cites('sharon2015')}. Own example`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G13',
    'Text left',
    'The program, and how long it searches',
    [
      'The upper part of the method is short. //shortest// is A* with rules, //total// adds the steps.',
      'We gave it random tasks on the roads of our hall and stopped after 3,000 lists.',
      'With 4 robots it opens 2 lists (the middle value). With 8 robots it opens about 120, and only 122 of 200 tasks are finished.',
      'With 10 robots it is 37 of 200. In narrow aisles every repair makes new conflicts.',
    ],
    `MEASURED: the roads of the exercise hall without the shelf cells, 200 random tasks for each number of robots. Starts and goals lie ON the road, which is the hardest case.
ROBOTS: finished tasks, median of opened lists (only finished tasks)
2: 200, 1. 4: 199, 2. 6: 175, 24. 8: 122, 122.5. 10: 37, 294.
The search for each robot ends at step 120. The table counts only finished tasks, so the easy ones.

HOW MUCH DOES IT SAVE? Compared with one random order of priorities, only for the tasks that both solved: 1.5% with 2 robots (200 tasks), 4% with 4 (197), 7% with 6 (165), 11% with 8 (113), 13% with 10 (29). If we try 20 random orders and keep the best, about 1% is left. A single random order failed in 18% of the attempts with 10 robots, also in these easy tasks.

EQUAL TOTALS: our measuring program opens the older list first. The program of the slide compares the rules in this case. The result has the same total, but the number of opened lists can differ a little.

NEWER VERSIONS choose the conflict more cleverly, solve symmetric conflicts in one step, or accept a plan that is a few per cent longer. They can handle many more robots. The program of the slide is the first idea from 2015.

EDGES: two_rules returns for a change of places "A not from a to b" and "B not from b to a".`,
  );
  D.code(
    s,
    `def cbs(robots):
    ways = [shortest(r, []) for r in robots]
    todo = [(total(ways), [], ways)]
    while todo:
        _, rules, ways = heappop(todo)  # smallest total
        hit = first_conflict(ways)
        if hit is None:
            return ways                 # the best plan
        for rule in two_rules(hit):
            more = rules + [rule]
            new = replan(robots, ways, more)
            if new:
                heappush(todo, (total(new), more, new))`,
    5.7, 1.35, 7.03, 3.35, 14,
  );
  D.table(
    s,
    [
      ['Robots', 'Finished, of 200 tasks', 'Lists opened (middle value)'],
      ...[4, 8, 10].map((n) => [String(n), String(P['cbs ' + n].solved), String(P['cbs ' + n].median)]),
    ],
    { x: 5.7, y: 4.8, w: 7.03, colW: [1.23, 2.8, 3.0], fs: 16, rowH: [0.42, 0.42, 0.42, 0.42] },
  );
  src(s, `Method: ${cites('sharon2015')}. Own measurement, at most 3,000 lists`, 5.7, 6.55, 7.03);

  // ──────────────── G14
  s = D.deep(
    'E1.G14',
    'Text left',
    'Priority inheritance: push and make room',
    [
      'You learn the rule that moves hundreds of robots step by step without a long plan.',
      'In each step the robots choose in the order of their rank. Who has waited longest is first.',
      'If my best cell is occupied, that robot must choose **now**. It inherits my rank.',
      'If it finds no free cell, it answers “no”, and I try my next best cell. This going back is called **backtracking**.',
    ],
    `PIBT: priority inheritance with backtracking (Okumura and others, 2019; longer article 2022).

THE PROGRAM is the complete rule for one step.
taken: cell -> robot that has it for the next step. new: robot -> its next cell. here: robot -> its cell now.
robot_in(c): the robot that stands in cell c now, or None.
"c == here[pusher]" prevents that two robots change places over the same edge.

RANK: the steps since the last goal. When a robot reaches its goal, its rank falls to zero.

THE GUARANTEE: if every two neighbouring cells lie on a ring, the robot with the highest rank always gets its best cell. So it comes closer in every step and reaches its goal. Then its rank falls below the rank of all robots that are still on the way, and one of these is first. So every robot arrives: early, without ever being first, or at the latest when it is first.

HOW SOON? The authors prove a limit: each robot has reached its goal at least once after at most (longest shortest way on the map) x (number of robots) steps. In our hall the longest shortest way between two road cells has 22 steps. With 16 robots the limit is 22 x 16 = 352 steps. Our measurement is far below it (next slide). The limit does not say that all robots stand at their goals at the same moment.

IN A DEAD END the guarantee is lost: the pushed robot can only go back to the pusher.`,
  );
  D.code(
    s,
    `def place(i, pusher=None):
    cells = next_to(here[i]) + [here[i]]
    cells.sort(key=lambda c: steps(c, goal[i]))
    for c in cells:
        if c in taken: continue
        if pusher is not None and c == here[pusher]:
            continue             # no swap
        taken[c], new[i] = i, c
        k = robot_in(c)
        if k is None or k in new or place(k, i):
            return True          # c is mine
    taken[here[i]], new[i] = i, here[i]
    return False                 # I cannot make room

for i in robots_by_rank:
    if i not in new: place(i)`,
    5.7, 1.35, 7.03, 4.25, 14.5,
  );
  key(s, 'On a road made of rings every robot reaches its goal.', 5.7, 5.7, 7.03, 0.7);
  src(s, `Method and guarantee: ${cites('okumura2019', 'okumura2022')}. Own program`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G14',
    'Text left',
    'Push and make room: measured',
    [
      'We put 1 to 40 robots on the 79 road cells of our hall. Whoever reaches its goal gets a new one.',
      'The calculation for 16 robots takes less than 0.02 ms per step on a laptop.',
      'With 32 robots the hall is full: 40 robots reach fewer goals than 32.',
      'Every robot arrives, but it needs longer: with 16 robots on average 1.9 times as long as on an empty road.',
    ],
    `MEASURED: 600 steps, 100 random starts for each number, goals on the road, no loading.
ROBOTS: goals reached, longest time to a goal (mean of the longest one in each run), time with all waiting compared with an empty road, cells driven compared with the shortest way
1: 67, 19 steps, 1.0, 1.0. 8: 407, 34, 1.4, 1.3. 16: 625, 43, 1.9, 1.7. 24: 730, 53, 2.4, 2.1. 32: 766, 63, 3.1, 2.5. 40: 748, 76, 4.0, 2.9.
So with 40 robots a robot drives almost three times the shortest way, because others push it aside, and it stands still for the rest of the time. We count only trips that were finished.

DO NOT COMPARE these numbers with the boxes of the exercise. There a robot drives to a shelf and to a table and works for six steps. Here a goal is one random road cell.

THE STRENGTH: no long plan in advance. The next step is calculated from where the robots are now, so a delay does not make a long plan wrong.
THE LIMIT OF THIS: inside one step a late robot still matters. A may enter the cell of B because B leaves it in the same step. If B is held up at this moment, A must not go. So a real robot needs a check before every step: is the cell free by now?
THE WEAKNESS: the rule sees only one step. Newer methods use it inside a longer search: Arita and Okumura (2026) report less than one second for each step with 10,000 robots, and about 30% more jobs than the simple rule, in simulation.`,
  );
  bar(s, ['1', '8', '16', '24', '32', '40'], [['Goals', [1, 8, 16, 24, 32, 40].map((n) => n0(P['pibt ' + n].reached[0])), 's']], 5.7, 1.35, 7.03, 3.0, { title: 'Goals reached in 600 steps (average of 100 starts)', xt: 'Robots on 79 road cells', hi: 920, gap: 55, alt: 'Bar chart: 67, 407, 625, 730, 766 and 748 goals with 1, 8, 16, 24, 32 and 40 robots' });
  D.table(
    s,
    [
      ['Robots', 'Time, empty road = 1', 'Longest time to a goal'],
      ...[8, 16, 40].map((n) => [String(n), P['pibt ' + n].slower[0].toFixed(1), `${n0(P['pibt ' + n].longest[0])} steps`]),
    ],
    { x: 5.7, y: 4.5, w: 7.03, colW: [1.23, 2.9, 2.9], fs: 16, rowH: [0.45, 0.45, 0.45, 0.45] },
  );
  src(s, `Own simulation. Newer methods: ${cites('arita2026')}`, 5.7, 6.55, 7.03);

  // ──────────────── G15
  s = D.deep(
    'E1.G15',
    'Text left',
    'When is there no plan at all?',
    [
      'You learn to tell a hall without a plan from a method that did not find one.',
      'Two robots in an aisle without a side place can never change their order. **No** plan exists.',
      'With a side place a plan exists. In hall 2 “one after the other” finds it only if B plans first.',
      'In hall 3 it finds **none**, in either order. B would have to wait until A is in the side place. But B plans without knowing this.',
    ],
    `THREE CASES
LEFT TO RIGHT ON THE SLIDE:
1 Narrow aisle, no side place. A wants to go to the right end, B to the left end. No plan.
2 One side place near A. A waits in it, B passes, A goes on: 19 steps together. If A plans first, it drives straight on, and B finds no way. If B plans first, both arrive.
3 The side place is near B, and the goal of A is the road cell below it. A plans first: it stops there for ever, and B cannot pass. B plans first: it drives straight to the left and meets A in the aisle, and A finds no way. The best plan has 19 steps: A goes into the side place, B steps back until A is there, then B passes, and A drops back to its goal. We tried all orders with our program.

SO "NO PLAN FOUND" HAS TWO POSSIBLE REASONS: there is none, or the method does not find it. Conflict-based search finds the plan of hall 3.

NAMES: a method is COMPLETE if it finds a plan whenever there is one. Planning one after the other is not complete. Conflict-based search finds the best plan if there is one, but if there is none it can search for ever.

HARD: to find the plan with the smallest total is NP-hard (Yu and LaValle, 2013). No method is known that is fast in every case. To find ANY plan on such a map is easier: there are fast methods, but their plans can be very long.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 4.95);
    const lane = (y, title, col, pocket, a, b, ga, gb) => {
      D.txt(s, title, { x: 5.95, y, w: 6.5, h: 0.38, fontSize: 16, bold: true, color: col });
      const c = 0.5, x0 = 6.85, yy = y + 1.16;
      for (let i = 0; i < 9; i++) s.addShape('rect', { x: x0 + i * c, y: yy - c / 2, w: c, h: c, fill: { color: 'FFFFFF' }, line: { color: 'B9C3CB', width: 1 }, objectName: 'cell' });
      if (pocket !== null) s.addShape('rect', { x: x0 + pocket * c, y: yy - 1.5 * c, w: c, h: c, fill: { color: 'FFFFFF' }, line: { color: 'B9C3CB', width: 1 }, objectName: 'side place' });
      const ring = (k, color) => s.addShape('ellipse', { x: x0 + k * c + 0.06, y: yy - 0.19, w: 0.38, h: 0.38, line: { color, width: 2.5, dashType: 'sysDash' }, objectName: 'goal' });
      ring(ga, HXc.T); ring(gb, HXc.A);
      D.dot(s, x0 + a * c + 0.07, yy - 0.18, 0.36, X.T, 'A', { fs: 13 });
      D.dot(s, x0 + b * c + 0.07, yy - 0.18, 0.36, X.A, 'B', { fs: 13 });
    };
    const HXc = { T: H.HX.t || '6D4AFF', A: H.HX.a || 'E8590C' };
    lane(1.4, '1  No side place: no plan exists', X.A, null, 1, 7, 8, 0);
    lane(2.9, '2  Side place near A: B must plan first', X.OK, 2, 1, 7, 8, 0);
    lane(4.4, '3  Side place near B: a plan exists, but no order finds it', X.T, 6, 1, 7, 6, 0);
    D.txt(s, 'Dashed: goal of the robot', { x: 5.95, y: 5.9, w: 6.5, h: 0.34, fontSize: 14, color: X.G });
  }
  src(s, `Hardness: ${cites('yu2013')}. Own examples`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G15',
    'Text left',
    'Well-formed halls: a plan for every robot',
    [
      '**Well-formed** means: between any two places (parking, shelf, table) there is a way that touches no other place.',
      'Then this always works: robot 1 drives while all others stay at their places, then robot 2, and so on.',
      'So planning one after the other succeeds, if the starts of the later robots are kept free.',
      'At worst a robot waits until the others have arrived.',
    ],
    `THE PROOF IN THREE SENTENCES (after Čáp and others, 2015)
Take the next robot in the order. After some step T all earlier robots stand at their goals. Its start stays free of others until then, because the earlier ones had to keep away from it. So it can wait at home until T, and then a way to its goal exists that touches no other place.
So the search always finds something, at the latest this slow way. Usually it finds a much faster one.

WHAT THE PROOF NEEDS: (1) every robot has its own start and its own goal, all beside the road; (2) the starts of robots that have not planned yet are kept free; (3) the search looks far enough ahead. Our program stops at step 120. In our 2,000 tasks this was enough. If a search ends at such a limit, the program must say so: "no way found until step 120" is not "no way exists".

THE MEASUREMENT: 500 random tasks for each number, first order of priorities, one attempt.
ON THE ROAD (starts and goals are road cells): 497, 453, 322, 165 tasks solved with 4, 8, 12, 16 robots.
BESIDE THE ROAD: 500, 494, 478, 433.
BESIDE THE ROAD, and the starts of the others are kept free: always 500. This is the theorem.
If starts ON the road are kept free, it gets worse: 448, 194, 13, 0. The waiting robots block the roads.

FOR BUILDERS: a parking place beside the road costs floor. It buys a guarantee.`,
  );
  D.table(
    s,
    [
      ['Robots', 'Places **on** the road', 'Places **beside** the road', 'Beside, and starts kept free'],
      ...[4, 8, 12, 16].map((n) => [String(n), n > 8 ? `[[a|${P['priority road ' + n].starts_free}]]` : String(P['priority road ' + n].starts_free), String(P['priority beside ' + n].starts_free), `[[k|${P['priority beside ' + n].starts_kept}]]`]),
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.03, 1.9, 2.0, 2.1], fs: 17, rowH: [0.8, 0.5, 0.5, 0.5, 0.5] },
  );
  D.txt(s, 'Tasks solved, of 500, in the first attempt.', { x: 5.7, y: 4.25, w: 7.03, h: 0.36, fontSize: 15, color: X.G });
  key(s, 'All places **beside** the road, starts kept free, and enough time to wait: then planning one after the other never fails.', 5.7, 4.75, 7.03, 1.2, { fs: 19 });
  src(s, `Theorem: ${cites('cap2015')}. Own measurement in the hall of the exercise, one random order`, 5.7, 6.55, 7.03);

  // ──────────────── G16
  s = D.deep(
    'E1.G16',
    'Text left',
    'From times to an order',
    [
      'For every cell, write down **who comes after whom**. Then forget the times.',
      'A robot may enter a cell when all robots before it have left.',
      'If every robot waits only for an **earlier** step of the plan, these rules contain no ring.',
    ],
    `WHY NO RING? Every arrow points from an earlier step of the plan to a later one. Going along arrows, the step always grows. So you never come back to the start. This is true if a robot enters a cell at least one step after the other one has left it.

THE EXAMPLE: in the plan A is in X at step 4, in Y at step 5, and it leaves Y at step 6. B comes to X at step 7, C to Y at step 10. Now A is three steps late: X at 7, Y at 8, away at 9. By the clock B meets A in X at step 7. By the order B waits until A has left X (step 8) and enters at step 9.

A PLAN WITHOUT CONFLICTS IS NOT ENOUGH. Four robots stand in four cells that form a ring, and the plan lets all four move at the same moment. No two robots meet. But if each one waits until the cell in front of it is empty, no robot ever moves. Here the arrows connect moves of the SAME step, not of an earlier one.
Two ways out: plan so that a robot enters a cell at least one step after the other has left it. Or let such a group move together, which needs good timing. The next slide measures both versions.

THE NAME in the literature: action dependency graph (Hönig and others, 2019). They tested it with simulated and real robots in a warehouse system.

LINK TO VDA 5050: the fleet manager releases the next node when the robot before has left it. So the base grows with the traffic, not with the clock.

SAFETY is not touched: this is about jams and planned meetings. People are not in the list.`,
  );
  D.table(
    s,
    [
      ['Cell', 'Plan with times', 'Plan with an order'],
      ['**X**', 'A at step 4, B at 7', 'first A, then B'],
      ['**Y**', 'A at step 5, C at 10', 'first A, then C'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [0.9, 3.3, 2.83], fs: 18, rowH: [0.5, 0.55, 0.55] },
  );
  D.table(
    s,
    [
      ['A is 3 steps late', 'By the clock', 'By the order'],
      ['A', 'X at 7, Y at 8', 'X at 7, Y at 8'],
      ['B', '[[a|X at 7: meets A]]', '[[k|waits, X at 9]]'],
      ['C', 'Y at 10', 'Y at 10'],
    ],
    { x: 5.7, y: 3.2, w: 7.03, colW: [1.83, 2.6, 2.6], fs: 17, rowH: [0.5, 0.55, 0.55, 0.55] },
  );
  key(s, 'The delay moves on to B, but no robots meet.', 5.7, 5.5, 7.03, 0.8);
  src(s, `Idea: ${cites('honig2019')}. Own example`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G16',
    'Text left',
    'The program, and what a delay costs',
    [
      'The list for each cell comes from the plan: sort by step, keep only the names.',
      '//done[r]// is the number of cells that robot //r// has already entered on its way.',
      'We held robots up at random, 5 steps each. By the clock, robots meet in most halls. By the order they never met.',
      'The **strict** rule of this program costs about 30 steps, also without delays. If a robot may enter while the other one leaves, the time of the plan is kept.',
    ],
    `THE PROGRAM
plan[r]: list of (cell, step), only when the cell changes. k: the number of the cell that robot r wants to enter next. visits[cell]: all visits in the order of the plan.
The loop goes through the visits before mine. If one of these robots has not yet gone on from this cell, I wait.
done[other] <= m + 1 means: the other one has entered its visit number m at most. It is still there or not yet there.

MEASURED: the plan of ten robots and forty boxes, 200 halls for each line. In each step a free robot is held up with the given chance for 5 steps, on the road or at work. The test ends in the step in which the last box is unloaded (by the clock: when two robots meet).
CHANCE: halls in which robots meet by the clock; steps by the order, together; steps by the order, strict
0: 0; 162; 192. 0.1%: 151 of 200; 166; 196. 0.5%: 200; 180; 209. 1%: 200; 193; 220. 5%: 200; 269; 302.
The plan itself has 162 steps. By the order no robots met in any of the 2 x 1,000 runs, and all halls were finished.
STOPS PER HALL, by the order, together: 0, 1.7, 8.7, 18.0 and 107 on average.

TOGETHER means: a robot may enter a cell in the same step in which the other one leaves it, and a group may move as one. STRICT is the program on the slide.

NOT IN THE MODEL: a robot that stops for ever. Then all robots behind it wait. The fleet manager must notice this and make a new plan.`,
  );
  D.code(
    s,
    `visits = {}
for r, way in plan.items():
    for m, (cell, step) in enumerate(way):
        visits.setdefault(cell, []).append((step, r, m))
for cell in visits:
    visits[cell].sort()     # now only the order counts

def may_enter(r, k):        # k-th cell of robot r
    for _, other, m in visits[plan[r][k][0]]:
        if (other, m) == (r, k):
            return True     # all before me have left
        if other != r and done[other] <= m + 1:
            return False    # not yet through`,
    5.7, 1.35, 7.03, 3.5, 14,
  );
  {
    const K = ['late 0', 'late 0.001', 'late 0.01'];
    D.table(
      s,
      [
        ['Chance', 'Clock: robots meet', 'Order, together', 'Order, strict'],
        ...K.map((k, i) => [['0', '0.1%', '1%'][i], P[k].clock_hits ? `[[a|${P[k].clock_hits} of 200]]` : '0 of 200', `${n0(P[k].order[0])} steps`, `${n0(P[k].strict[0])} steps`]),
      ],
      { x: 5.7, y: 4.95, w: 7.03, colW: [1.13, 2.4, 1.75, 1.75], fs: 15, rowH: [0.38, 0.36, 0.36, 0.36] },
    );
  }
  src(s, `Idea: ${cites('honig2019')}. Own simulation`, 5.7, 6.55, 7.03);

  // ──────────────── G17
  s = D.deep(
    'E1.G17',
    'Text left',
    'Deadlock: four conditions',
    [
      'A deadlock needs **all four** conditions. Remove one, and it cannot happen.',
      'They come from computer science. There programs wait for files, here robots wait for cells.',
    ],
    `COFFMAN AND OTHERS (1971) wrote the four conditions for computer programs.
1 Only one robot fits into a cell. We cannot change this.
2 Hold and wait: a robot keeps its cell while it waits for the next one.
3 Nobody can take the cell away.
4 A ring: A waits for B, B for C, C for A.

ONE-WAY STREETS remove the short rings (two robots face to face), but not the long ones. In our hall the shortest ring of one-way roads has 16 cells. If 16 robots fill it AND each one wants the cell of the next one, no robot can move. With 24 robots this happened in 10 of 1,000 halls, and every time it was exactly such a ring. A full ring alone is no deadlock. In another hall with 24 robots all 16 cells were full, too, but one robot turned off to its table and one into another road. In the next step seven of them could move, and the hall never stopped. With fewer than 16 robots it is impossible. (The way to a table has two directions. There the rule "stay out of the cell in front of a table that is in use" prevents the ring.)
BOOKINGS remove hold-and-wait: a robot starts only when it has booked its complete way.
PUSHING removes number 3.
AN ORDER removes number 4, but only if it is one common order for the whole hall. If every crossing makes its own order, A can wait for B at one crossing and B for A at the next one. The booked plan gives such a common order if every robot enters a cell at least one step after the one before has left it. If robots move into each other's cells in the same step, the order can contain a ring (E1.G16). Then this group must move together, or the plan must be changed.

DEADLOCK OR ONLY SLOW? A queue in front of a table moves on. A ring does not. The next slide tests for the ring.

LIVELOCK: robots move but nobody arrives, for example two robots that step aside to the same side again and again.`,
  );
  D.table(
    s,
    [
      ['Condition', 'In the hall', 'What removes it'],
      ['**1** One user at a time', 'one robot in one cell', 'nothing'],
      ['**2** Hold and wait', 'I keep my cell and wait', '[[k|book the whole way first]]'],
      ['**3** No taking away', 'I cannot be moved', '[[k|push and make room]]'],
      ['**4** A ring', 'A waits for B, B for C, C for A', '[[k|one common order for the hall]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 2.45, 2.38], fs: 17, rowH: [0.5, 0.75, 0.75, 0.75, 0.75] },
  );
  key(s, 'One-way signs leave only long rings, here of 16 cells or more. With 24 robots 10 of 1,000 halls stopped.', 5.7, 5.2, 7.03, 1.1, { fs: 18 });
  src(s, `Conditions: ${cites('coffman1971')}. Hall: own simulation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G17',
    'Text left',
    'A test that finds the ring',
    [
      'Write down for every waiting robot which robot stands in the cell that it wants.',
      'Follow the arrows: from A to the one for whom A waits, and so on.',
      'If you meet a robot for the second time, there is a **ring**. If you reach a robot that can drive, there is none.',
      'The program returns the first ring that it finds. There can be more. A robot behind a ring waits until the ring is solved.',
    ],
    `THE PROGRAM
waits_for: a dictionary, for example {'A': 'B', 'B': 'C', 'C': 'A', 'D': 'A'}. Robots that can drive are not in it.
The result is the ring ['A', 'B', 'C']. D is not in the ring, although D waits, too. If the ring is solved, D can go on.
Without a ring the result is None.
MORE THAN ONE RING: solve the first one and call the program again. In the exercise as delivered (8 robots, step 30) there are three rings of two robots: 2 and 4, 3 and 5, 6 and 7. Robot 1 waits behind 2, and robot 8 behind 3.

EVERY ROBOT WAITS FOR AT MOST ONE OTHER here, because it wants exactly one cell. So a simple walk along the arrows is enough. If somebody waits for several things at once, one needs a search for cycles in a graph.

IN OUR HALL WITHOUT RULES: all 200 starts ended in a deadlock, the middle value at step 32, after about 4 boxes.

WHAT TO DO WITH A RING: in a simulation, send one robot of the ring one cell back, if the cell behind it is free. Choose the one with the least important box. Then plan again. In a real hall a free cell in the plan is not enough: a trained person first looks whether somebody stands there.`,
  );
  D.code(
    s,
    `def ring(waits_for):
    for start in waits_for:
        seen, r = [], start
        while r in waits_for and r not in seen:
            seen.append(r)
            r = waits_for[r]
        if r in seen:
            return seen[seen.index(r):]
    return None

ring({"A": "B", "B": "C", "C": "A", "D": "A"})
# ['A', 'B', 'C']`,
    5.7, 1.35, 7.03, 3.35, 16,
  );
  {
    D.card(s, 5.7, 4.85, 7.03, 1.5);
    const Q = [[7.4, 5.2], [9.1, 5.2], [8.25, 6.0], [5.98, 5.2]];
    const ar = (a, b) => {
      const dx = b[0] - a[0], dy = b[1] - a[1], q = Math.hypot(dx, dy);
      D.line(s, a[0] + (dx / q) * 0.27, a[1] + (dy / q) * 0.27, b[0] - (dx / q) * 0.27, b[1] - (dy / q) * 0.27, { arrow: true, w: 3, color: X.DK });
    };
    ar(Q[0], Q[1]); ar(Q[1], Q[2]); ar(Q[2], Q[0]); ar(Q[3], Q[0]);
    [['A', X.A], ['B', X.A], ['C', X.A], ['D', X.G]].forEach((q, i) => D.dot(s, Q[i][0] - 0.22, Q[i][1] - 0.22, 0.44, q[1], q[0], { fs: 15 }));
    D.txt(s, 'A, B and C wait in a ring. D waits behind them.', { x: 9.7, y: 4.85, w: 2.9, h: 1.5, fontSize: 16, valign: 'middle' });
  }
  src(s, 'Own program', 5.7, 6.55, 7.03);

  // ──────────────── G18
  s = D.deep(
    'E1.G18',
    'Text left',
    'VDA 5050: a complete order',
    [
      'You learn to read the two most important messages, the rules for updates, and the zones.',
      'This is the complete order of the main slide. Every field that you see **must** be there.',
      '//headerId// counts the messages of one topic. The time is always world time (UTC).',
      'A position on the map, a speed limit, the size of a free corridor and values for an action are optional.',
    ],
    `CHECKED with the schema file order.schema of version 3.0.1 (2 December 2026).

headerId: goes up by one with each message of this topic. timestamp: ISO 8601, UTC, with milliseconds.
manufacturer and serialNumber: name of the robot; the same words are part of the topic address.
orderId: at most one order is active in a robot. orderUpdateId: 0 for a new order.
sequenceId: common counting of nodes and edges. It tells two visits to the same node apart.
released: true for the base, false for the horizon.
actionId: unique, so that the robot can report about this action.
blockingType: NONE, SOFT, SINGLE or HARD. It tells whether the robot may drive and do other actions at the same time.

OPTIONAL and useful: nodePosition (x, y, theta, mapId, allowed deviation), maximumSpeed on an edge, corridor (how far the robot may leave the line to pass something), trajectory, actionParameters.

FIELD NAMES CHANGE between versions. Example: the parameter of pick was "lhd" and is now "loadHandlingDevice". Always read the document of your version.`,
  );
  D.code(
    s,
    `{"headerId": 41, "version": "3.0.1",
 "timestamp": "2026-12-27T08:30:00.000Z",
 "manufacturer": "ExampleBots", "serialNumber": "R07",
 "orderId": "kettle-17", "orderUpdateId": 0,
 "nodes": [
  {"nodeId": "aisle-4", "sequenceId": 0,
   "released": true, "actions": []},
  {"nodeId": "shelf-12", "sequenceId": 2,
   "released": true, "actions": [
    {"actionType": "pick", "actionId": "p1",
     "blockingType": "HARD"}]},
  {"nodeId": "table-3", "sequenceId": 4,
   "released": false, "actions": [
    {"actionType": "drop", "actionId": "d1",
     "blockingType": "HARD"}]}],
 "edges": [
  {"edgeId": "e1", "sequenceId": 1,
   "released": true, "actions": []},
  {"edgeId": "e2", "sequenceId": 3,
   "released": false, "actions": []}]}`,
    5.7, 1.35, 7.03, 5.05, 14,
  );
  src(s, `Own example in the format of ${cites('vda5050')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G18',
    'Text left',
    'What the robot does with a new message',
    [
      'An **update** has the same order number and a higher update number.',
      'A **cancel** is finished when the robot stands still and its actions have ended. Without a matching order it fails.',
      'The refusals are warnings: a robot with an order goes on with its work.',
    ],
    `RULES FOR ORDERS (version 3.0.1)
A new orderId is accepted only when the robot is ready for a new order. Otherwise it is refused.
Same orderId, higher orderUpdateId, first node equal to the last node of the base, order not cancelled: accepted.
An update for an order that was cancelled: refused, error ORDER_UPDATE_FOLLOWING_CANCEL. The robot still shows the old numbers in its state, but the order is over.
Same orderId, lower orderUpdateId: refused, error OUTDATED_ORDER_UPDATE.
Same orderId, same orderUpdateId, same content: ignored. Different content: error SAME_ORDER_UPDATE_ID.
These errors have the level WARNING: the robot goes on with its work. Other refusals are more urgent. An order that is too long for the memory of the robot is refused with INSUFFICIENT_MEMORY, level URGENT.

CANCEL is an instant action (cancelOrder). It reports RUNNING while the robot still moves, or while an action runs that cannot be broken off, for example a lift with a box. When all this has ended, it reports FINISHED. If the robot has no active order, or if the cancel names another order, the action reports FAILED, and the error is NO_ORDER_TO_CANCEL, level WARNING. Actions of the order that had not started yet report FAILED, too.
A cancel is not an emergency stop. It is a message for the traffic, and a robot on a fixed line may drive on to the next node. People are protected by the safety functions of the robot (E3).

THE BASE CANNOT BE CHANGED by an update. If a road that is already released is blocked by a fallen pallet, the fleet manager has to cancel and send a new order, or the robot stops by itself and reports.

TRY IT: take the order of the last slide. Write the update that releases table 3. Answer: orderUpdateId 1; nodes shelf-12 (2) and table-3 (4), both released; edge e2 (3), released. Shelf-12 is sent again WITH its action p1, unchanged. Table-3 has its action d1.`,
  );
  D.table(
    s,
    [
      ['What arrives', 'What the robot does'],
      ['an update that begins at the end of the base', '[[k|adds it and drives on]]'],
      ['the same message again', '[[k|ignores it]]'],
      ['a lower number, or the same one with other content', '[[a|refuses it]]'],
      ['an update of a cancelled order', '[[a|refuses it]]'],
      ['cancelOrder for its order', 'stops as soon as possible, then reports FINISHED'],
      ['nothing, the radio is silent', 'drives to the last released node'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [3.3, 3.73], fs: 16, rowH: [0.48, 0.72, 0.5, 0.72, 0.72, 0.72, 0.72] },
  );
  src(s, `Rules, in our words: ${cites('vda5050')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G18',
    'Text left',
    'The answer of the robot: the state',
    [
      'In normal operation the robot sends its state when something changes, and at least every 30 seconds.',
      'It names the last node, all nodes and edges that are still to come, and the state of each action.',
      '//newBaseRequest// means: “My base is nearly at its end. Please release more, or I will brake.”',
      '//safetyState// is a **report**: an emergency stop is active, or something is in the protective field. It does not prove that the robot stands still.',
    ],
    `CHECKED with the schema file state.schema of version 3.0.1. The head of the message (headerId, timestamp, version, manufacturer, serialNumber) is left out on the slide, but it must be there.

NO STATE FOR MORE THAN 30 SECONDS: look at the topic connection. CONNECTION_BROKEN: the contact is lost. HIBERNATING: the robot saves power on purpose. It stands still, stays connected and sends no state until it is woken up. ONLINE: something is wrong with the robot or with its program.

READ THE EXAMPLE: the robot has arrived at shelf 12 and lifts the box (p1 is RUNNING). It still has edge e2 and table 3 in its horizon and asks for a longer base. The battery is at 64%.

actionStatus: WAITING, INITIALIZING, RUNNING, PAUSED, RETRIABLE, FINISHED, FAILED.
operatingMode: STARTUP, AUTOMATIC, SEMIAUTOMATIC, INTERVENED, MANUAL, SERVICE, TEACH_IN. Only in some of them the fleet manager is in charge.
errors: a list with type and level: WARNING, URGENT, CRITICAL, FATAL.
safetyState: activeEmergencyStop (MANUAL, REMOTE or NONE: how it must be acknowledged) and fieldViolation (true if something is in the protective field). It is in every state message, also when nothing has happened. The signal, the start of the braking and the standstill are three different things. The robot brakes by itself. If a machine or a person has to rely on the standstill, a safe signal for the standstill is needed (E3), not this message.

HOW THE FLEET MANAGER KNOWS THAT AN ORDER ARRIVED: orderId and orderUpdateId in the state are the new ones. If not, it sends the order again.`,
  );
  D.code(
    s,
    `{ ...,
 "orderId": "kettle-17", "orderUpdateId": 0,
 "lastNodeId": "shelf-12", "lastNodeSequenceId": 2,
 "nodeStates": [{"nodeId": "table-3", "sequenceId": 4,
                 "released": false}],
 "edgeStates": [{"edgeId": "e2", "sequenceId": 3,
                 "released": false}],
 "driving": false, "newBaseRequest": true,
 "actionStates": [
  {"actionId": "p1", "actionType": "pick",
   "actionStatus": "RUNNING"},
  {"actionId": "d1", "actionType": "drop",
   "actionStatus": "WAITING"}],
 "instantActionStates": [], "errors": [],
 "operatingMode": "AUTOMATIC",
 "powerSupply": {"stateOfCharge": 64,
                 "charging": false},
 "safetyState": {"activeEmergencyStop": "NONE",
                 "fieldViolation": false}}`,
    5.7, 1.35, 7.03, 5.05, 14,
  );
  src(s, `Own example in the format of ${cites('vda5050')}`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G18',
    'Text left',
    'Zones: rules that lie on the map',
    [
      'Robots that find their own way need no line. They need to know what is allowed **where**.',
      'Since version 3 the fleet manager can send a set of zones.',
      'For a release zone the robot asks first. The permission can have an end time.',
      'If it ends while the robot is inside, the robot stops, unless the zone says something else.',
    ],
    `ZONES IN VERSION 3 (ten types)
The table shows six. The others: LINE_GUIDED (only fixed lines), COORDINATED_REPLANNING (a new way only with permission), ACTION (do something when entering or leaving), BIDIRECTED (two opposite directions).

ASKING FOR A RELEASE: the robot puts the request into its state. The fleet manager answers on the topic "responses": GRANTED, QUEUED, REVOKED or REJECTED. leaseExpiry is the time at which the permission ends.
When it ends or is taken back while the robot is inside, the zone decides: STOP (this is the rule if nothing is said), CONTINUE or EVACUATE. Version 3.0.1 added names for the errors, for example ZONE_RELEASE_LOST.

THIS IS A PERMISSION THAT ENDS BY ITSELF (C6). Without an end time a lost message could keep a crossing closed for ever.

SPEED LIMIT IS NOT A SAFETY FUNCTION here: the message comes over the radio, and normal software reads it. If a speed limit protects people, the robot needs a safe way to keep it (E3).`,
  );
  D.table(
    s,
    [
      ['Zone', 'What it means', 'Example'],
      ['**BLOCKED**', 'do not enter', 'a wet floor'],
      ['**RELEASE**', 'ask first', 'a crossing, a lift'],
      ['**SPEED_LIMIT**', 'not faster than …', 'in front of a door'],
      ['**DIRECTED**', 'drive in this direction', 'a one-way street'],
      ['**PRIORITY**', 'better here', 'the wide main road'],
      ['**PENALTY**', 'better not here', 'the canteen'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.95, 2.75, 2.33], fs: 17, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, 'A permission with an end time cannot be forgotten.', 5.7, 5.75, 7.03, 0.65);
  src(s, `Zones: ${cites('vda5050', 'vda2026press')}. Own examples`, 5.7, 6.55, 7.03);

  // ──────────────── G19
  s = D.deep(
    'E1.G19',
    'Text left',
    'The formula of the queue',
    [
      'You learn to calculate the average wait at a lift, a charger or a crossing.',
      '//λ//: robots per second. //S//: seconds for one ride. Their product //ρ// is the share of the time in which the lift is busy.',
      'A new robot waits for the rest of the ride that is running, and for all rides before its own.',
      'The queue that it meets is as long as the average queue. So the wait //W// is on both sides.',
    ],
    `THE DERIVATION
Robots come at random (a Poisson process). Then a new robot sees the average state of the lift.
With probability ρ the lift is running. The rest of this ride takes S/2 on average, because we arrive at a random moment.
In front of us wait λW robots on average (Little's law, C6.G10). Each one needs S.
W = ρS/2 + λWS = ρS/2 + ρW. Bring ρW to the left side: W(1 - ρ) = ρS/2.

EXAMPLE: 36 rides per hour, λ = 0.01 per second, S = 90 s: ρ = 0.9. W = 0.9 x 90 / (2 x 0.1) = 405 s.
Average number of waiting robots: λW = 0.01 x 405 = 4.05.

WHAT WE ASSUME: robots come independently of each other and equally often at all times; one lift; first come, first served; every ride takes the same time; ρ is smaller than 1; W counts the time before the ride.

THE NAME: M/D/1. M: random arrivals ("memoryless"), D: fixed (deterministic) time of service, 1: one lift. This way of writing goes back to David Kendall.

THE LIMIT: ρ must be smaller than 1. The formula gives the average after a long time. A real day starts with an empty queue, so the average of a day is a little smaller, and it jumps much from day to day.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 0.75);
  D.eq(s, 'E1_part2_eq_rho', 5.9, 1.35, { fs: 22, w: 6.63, h: 0.75 });
  D.card(s, 5.7, 2.25, 7.03, 1.3);
  D.eq(s, 'E1_part2_eq_pk', 5.85, 2.25, { fs: 18, w: 6.73, h: 1.3 });
  D.table(
    s,
    [
      ['Rides per hour', 'Busy, //ρ//', 'Wait //W//, formula', 'Our simulation'],
      ['20', '50%', '45 s', '45 s'],
      ['30', '75%', '135 s', '135 s'],
      ['36', '90%', '405 s', '397 s'],
      ['38', '95%', '855 s', '839 s'],
    ],
    { x: 5.7, y: 3.7, w: 7.03, colW: [1.73, 1.4, 2.1, 1.8], fs: 17, rowH: [0.46, 0.43, 0.43, 0.43, 0.43] },
  );
  D.txt(s, 'Random arrivals, one lift, every ride //S// = 90 s. Simulation: 40 runs of 200 hours.', { x: 5.7, y: 6.0, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  src(s, `Queues: ${cites('kendall1951')}. Little's law: ${cites('little1961')}. Own calculation`, 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G19',
    'Text left',
    'Chance makes the queue',
    [
      'Two things make a queue: robots that come at random, and rides that take different times.',
      'If the ride time varies, a factor is added. //σ// is the standard deviation of the ride time.',
      'For very irregular times (//σ// = //S//) the wait is **twice** as long as with equal times.',
      'With one robot every 100 s and rides of exactly 90 s no robot waits, although the lift is 90% busy.',
    ],
    `THE GENERAL FORMULA (Pollaczek and Khinchine). For equal ride times σ = 0 and we get the formula of the last slide.
Example: rides of 60 s or 120 s, each with probability 1/2: S = 90 s, σ = 30 s, σ²/S² = 0.11. The wait grows by 11%: 450 s instead of 405 s.
With exponential times (σ = S) the factor is 2, if the robots come from outside at a constant rate. C6.G10 and E2.G10 look at a different case: a fixed number of robots shares one helper, and a robot that waits cannot call again. There this formula does not hold.

THE PROGRAM simulates the lift in eight lines. t: time at which the next robot comes. free: time at which the lift is free again. expovariate gives random times between two robots with the average of 100 s.
In 300 runs of 100,000 rides, 90% of the results were between 373 and 435 seconds. The formula says 405.

TRY: replace the random time by exactly 100. Then the result is 0. If the rides then take 60 or 120 s by chance, robots wait again. After a ride of 120 s the next robot waits 20 s longer than the one before it, after a ride of 60 s it waits 40 s less, but never less than 0. Two long rides in a row: 0, 20 and 40 s. On average it is about 32 s.

WHAT IT MEANS FOR A FLEET: before you buy a second lift, take the chance out: book the lift, spread the jobs over the hour, keep the doors quick.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.15);
  D.eq(s, 'E1_part2_eq_pkvar', 5.9, 1.35, { fs: 22, w: 6.63, h: 1.15 });
  D.code(
    s,
    `import random

t = free = waited = 0
for _ in range(100_000):
    t += random.expovariate(36 / 3600)  # next one
    start = max(t, free)
    waited += start - t
    free = start + 90
print(waited / 100_000)              # about 400 s`,
    5.7, 2.65, 7.03, 2.75, 15.5,
  );
  key(s, 'Try a timetable before you buy a second lift.', 5.7, 5.55, 7.03, 0.75);
  src(s, `Formula: ${cites('kendall1951')}. Own program`, 5.7, 6.55, 7.03);

  // ──────────────── G20
  s = D.deep(
    'E1.G20',
    'Text left',
    'Two generals: why we can never be sure',
    [
      'You learn why no exchange of messages removes the last doubt, and what we do instead.',
      'Two generals want to attack at the same hour. Their messengers can be caught.',
      'A sends “at six”. B answers “yes”. But B does not know whether the “yes” arrived. So A must confirm the “yes”, and so on.',
      'Whatever message is the last one: its sender does not know whether it arrived.',
    ],
    `THE PROOF IN THREE SENTENCES
Suppose there is an exchange after which both always do the same. Look at its last message. Its sender cannot see whether it arrived, so the sender attacks in both cases. Then the other side must attack, too, also if the message did not arrive. So this message was not needed, and we can leave it out. Repeat this until no message is left: then both would attack without any message, which is not what we wanted.

WHAT IS STILL POSSIBLE: a single answer proves that ONE message arrived. A knows after "yes, at six" that B has read it. What cannot be reached is that both are sure that both will act.
Akkoyunlu, Ekanadham and Huber described this problem in 1975, with two gangsters instead of generals.

WHAT IT MEANS FOR ROBOTS: "send the order exactly once and be sure" cannot be built on a line that loses messages. Possible are:
AT MOST ONCE: send and forget. Some orders are lost.
AT LEAST ONCE: repeat until an answer comes. Some orders arrive twice.
And a receiver that recognises repetitions. Then the RESULT is as if the order had arrived once.

ONE DOUBT STAYS: if no answer comes at all, the sender does not know what the robot has done. It must ask for the state, or send a person.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.75);
    const xm = 6.9, xr = 11.5;
    D.dot(s, xm - 0.3, 1.5, 0.6, X.T, 'A', { fs: 18 });
    D.dot(s, xr - 0.3, 1.5, 0.6, X.A, 'B', { fs: 18 });
    D.line(s, xm, 2.15, xm, 4.95, { color: 'B9C3CB', w: 3 });
    D.line(s, xr, 2.15, xr, 4.95, { color: 'B9C3CB', w: 3 });
    [['“At six.”', 1], ['“Yes, at six.”', 0], ['“I have your yes.”', 1], ['“Good that you have it.”', 0]].forEach((m, i) => {
      const y = 2.55 + i * 0.68;
      if (m[1]) D.line(s, xm + 0.05, y, xr - 0.05, y + 0.1, { arrow: true, w: 3, color: X.T });
      else D.line(s, xr - 0.05, y, xm + 0.05, y + 0.1, { arrow: true, w: 3, color: X.A });
      D.txt(s, m[0], { x: xm + 0.4, y: y - 0.37, w: 3.8, h: 0.36, fontSize: 15, align: 'center' });
    });
  }
  key(s, 'Build orders that may arrive twice. Then the doubt does no harm.', 5.7, 5.3, 7.03, 0.95, { fs: 19 });
  src(s, cites('akkoyunlu1975'), 5.7, 6.55, 7.03);

  s = D.deep(
    'E1.G20',
    'Text left',
    'Order numbers in six lines',
    [
      'The robot keeps a list of the orders that it has done, with the answers.',
      'A repeated order is not driven again. The robot sends the old answer once more.',
      'MQTT offers three levels of delivery. None of them knows whether the robot has **driven**.',
      'This is a small demonstration: after a restart the list is empty. A real robot must store it and compare it with the world.',
    ],
    `THE PROGRAM
execute(order) moves the robot and returns the answer. done: a dictionary, order number -> answer.
Without the list, 19 of 1,000 orders were done more than once when 2% of the messages get lost. With the list it is none, in the same simulation.

THE GAP: the list stands in the memory of one running program. After a restart it is empty. Also a list on the disk has a gap: the robot has driven, and before it can write the number into the list, the battery fails. After the start it does not know what it has done. Write first, then drive? Then an order can be lost. The way out: after a start, look at the world (where am I? do I carry a box?), do not trust the list alone.

WHAT VDA 5050 COMPARES: one number is not enough. orderId names the order, and orderUpdateId counts its updates. The update number only grows inside ONE order; a new order starts again with 0. The same two numbers with other content are an error. So the robot keeps both names, the content of the last message and the state of its actions.

AN OLD ORDER THAT COMES LATE: "be at table 3" is harmless when it arrives twice in a row. If another order was done in between, the late copy would send the robot back. The number shows that it is old.

MQTT LEVELS (C1): 0 at most once, 1 at least once, 2 exactly once. VDA 5050 uses level 0 for orders and states and checks in the state whether the order is there. This is a check from end to end, and it covers more than the line.`,
  );
  D.code(
    s,
    `done = {}             # number: answer

def receive(order):
    if order.number not in done:
        done[order.number] = execute(order)
    return done[order.number]  # the old answer`,
    5.7, 1.35, 7.03, 2.05, 16,
  );
  D.table(
    s,
    [
      ['MQTT level', 'Promise', 'What can still happen'],
      ['**0**', 'at most once', 'the order is lost'],
      ['**1**', 'at least once', 'the order comes twice'],
      ['**2**', 'exactly once between program and broker', 'the robot stops before it drives'],
    ],
    { x: 5.7, y: 3.55, w: 7.03, colW: [1.45, 2.75, 2.83], fs: 17, rowH: [0.45, 0.45, 0.45, 0.7] },
  );
  key(s, 'Check at the end: does the state of the robot show the order?', 5.7, 5.75, 7.03, 0.65);
  src(s, `Levels: ${cites('mqtt311')}. Own program and simulation`, 5.7, 6.55, 7.03);

  // ──────────────── G21
  s = D.deep(
    'E1.G21',
    'Text left',
    'A* with time as a program',
    [
      'You learn to read the search that books the cells of one robot.',
      '//booked// holds pairs (cell, step). //moves// holds all planned moves (from, to, step).',
      'The first test keeps a cell for one robot. The second one finds two robots that want to change places.',
      '//stays_free// asks whether the goal is free for ever from this step on, because the robot stays there.',
      'The program returns None if it finds no way before LIMIT.',
    ],
    `THE PROGRAM
next_to(cell) + [cell]: the neighbours, and the cell itself, which is waiting.
steps(n, goal): the true distance without other robots. One search from the goal backwards gives it for all cells.
heap: the open states, the one with the smallest f = g + h first. Here g is the step t.
seen: states that were already opened. A state is (cell, step), so the same cell can be opened again at a later step.

WHY A LIMIT? Time never ends, so there are always new states. In a blocked hall the search would run for ever. "None" means "no way before LIMIT", not "no way exists".

THE NEXT ROBOT must also respect the robot that is parked at its goal. In our test the cells of a parked robot are booked up to the limit. The program of the exercise keeps a list of parked robots.

TESTED against the program of our measurements with 400 random halls and up to 16 robots: always a way of the same length, or no way in both.

COMPLETE PROGRAM: class Booking in tools.py of the exercise.`,
  );
  D.code(
    s,
    `def plan(start, goal):
    heap = [(steps(start, goal), 0, start, [start])]
    seen = set()
    while heap:
        f, t, cell, way = heappop(heap)
        if cell == goal and stays_free(goal, t):
            return way
        if (cell, t) in seen or t >= LIMIT:
            continue
        seen.add((cell, t))
        for n in next_to(cell) + [cell]:   # or wait
            if (n, t + 1) in booked: continue
            if (n, cell, t) in moves: continue
            f = t + 1 + steps(n, goal)
            heappush(heap, (f, t + 1, n, way + [n]))
    return None`,
    5.7, 1.35, 7.03, 4.45, 14.5,
  );
  key(s, 'The robot books its way. The next robot plans around it.', 5.7, 5.88, 7.03, 0.6);
  src(s, `Method: ${cites('hart1968', 'silver2005')}. Own program`, 5.7, 6.55, 7.03);
};
