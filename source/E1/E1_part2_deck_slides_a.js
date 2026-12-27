// first part of deck E1_2: opening, E1.3, E1.4
// Running example: ten robots, forty boxes, one hall with aisles as wide as one robot (the hall of the exercise).
// One step = one cell of 0.5 m = one second. T: E1_part2_ten_robots.json, M: E1_part2_warehouse_many_starts.json,
// P: E1_part2_paths.json, J: E1_part2_numbers.json, Z: E1_part2_signs.json (1,000 lists)
// "full": every road has one direction. "gap" and M.oneway: the signs of the exercise, with the gap between row 6 and row 7.
module.exports = async (H, { T, M, P, J }) => {
  const { D, X, A, G, src, opener, big, rows, fig, cites, lines, bar, key } = H;
  const n0 = (v) => Math.round(v);
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    'Many robots in one hall',
    ['Introduction to Robotics, lecture E1, part 2', 'Who fetches which box, who waits, and who speaks with the lift', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture: a small warehouse at night with sixteen robots. Behind each robot you see the light of its last fifteen steps. It is the hall of today's exercise, and the lines come from its program.

Ask: "Look at the crossing in the middle. Why do they not crash?" Two kinds of answers usually come: "they see each other and brake", and "somebody has planned it". Both exist. Today we find out what each of them can do.

WHERE WE ARE
In part 1 the robots often worked without a boss. Today one computer knows the hall, the orders and all robots: the fleet manager. In a hall with a good network, a known map and one owner this is the usual way.

HOW THE LECTURE IS DIVIDED
E1.3: who does which job. E1.4: how the robots pass each other. E1.6: the software around a fleet, with VDA 5050 and Open-RMF.

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (E1.G11 to E1.G20) are for readers who want proofs, programs, limits and literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.`,
  );

  s = D.slide(
    'Title only',
    'Three questions for part 2',
    null,
    `ROADMAP (1 min)
Total: about @TOTAL@ minutes. Opening @OPEN@, E1.3 @T3@, E1.4 @T4@, E1.6 @T6@, exercise @EX@, take-home sentences and quiz @END@ minutes. The number in brackets at the top of every note is the time for that slide.

TWO SESSIONS: first the opening, E1.3 and E1.4 with experiments 1 to 4 of the exercise (about 110 minutes), then E1.6, the other experiments and the quiz (about 80 minutes).

SHORT VERSION (about 80 minutes): the opening; from E1.3 the three robots, "The last robot pays", the auction, the box at the back and the forty boxes; from E1.4 the three ways to be in the way, the reserved cells, the three halls with their 200 starts and the late robot; from E1.6 the three levels, "An order is not a brake", base and horizon, and the lift; experiments 1 to 4.

WHAT THEY NEED: averages, percentages, and the search A* of lecture C5. We repeat A* in one sentence.

THE RED THREAD: ten robots, forty boxes and narrow aisles. Who does what, who waits, and how do robots of different makers understand each other?`,
  );
  H.roadmap(s, [
    ['E1.3', 'Who fetches which box?', 'Give the jobs to the robots: assignment and auctions', '@T3@ min', X.T],
    ['E1.4', 'How do ten robots pass each other?', 'Booked cells, right of way, and robots that are late', '@T4@ min', X.A],
    ['E1.6', 'Who speaks with the lift?', 'The software around a fleet: VDA 5050 and Open-RMF', '@T6@ min', X.S],
  ]);
  D.txt(s, '**This week in simulation:** a small warehouse with eight robots. You choose who fetches what, and the traffic rule.', { x: 0.6, y: 4.8, w: 12.1, h: 0.5, fontSize: 18 });

  //   picture E1_part2_opening_hall.png made by E1/E1_part2_animations_halls.py, part "hall"
  s = D.slide(
    'Text left',
    'The hall of today',
    [
      'Ten robots, forty boxes, and aisles that are as wide as **one** robot. This hall returns in the whole lecture and in the exercise.',
      'A robot drives to its box and loads it in three steps. It carries the box to one packing table and unloads it in three steps. The step of the arrival is the first of the three.',
      'One robot alone needs **1,155 steps** for the forty boxes. That is 19 minutes.',
      'How many minutes do ten robots need?',
    ],
    `OUR HALL (3 min)
Introduce the hall with its numbers. All later slides about the hall use them.

14 x 13 cells of 0.5 m, so 7 m x 6.5 m. 56 places for boxes, 5 packing tables, a parking place for each robot. One step = one cell = 0.5 m. At 0.5 m/s this is one second. Every order says which box goes to which table.

LOADING AND UNLOADING take three steps each, and the step in which the robot arrives is the first one. So each of them costs two steps more than driving through. Example: at the shelf in step 6, loaded in step 8, at the table in step 18, unloaded in step 20. 6 + 2 + 10 + 2 = 20.

ONE ROBOT: 1,155 steps on average of 200 random lists with forty orders (90% of the lists: 1,114 to 1,190). It always takes the nearest box next. 1,155 s = 19.3 minutes.

Let the class guess the time for ten robots and write the guesses on the board. Ten times faster would be 116 steps, about two minutes. The answer comes in E1.4.

WHAT IS SIMPLIFIED: the robots move from cell to cell, all at the same time, and at first no robot is late. Many warehouses really work with cells: a robot drives from one code on the floor to the next (C6). Later in E1.4 the robots are late.`,
  );
  await fig(s, A + 'E1_part2_opening_hall.png', 'Hall seen from above: eight blocks of shelves with forty boxes, five packing tables on the left, five robots at the upper wall and five at the lower wall; a legend explains the colours', { key: 'Ten times faster would be two minutes. What can go wrong?' });

  s = D.slide(
    'Text top',
    'One box asks five questions',
    ['Somebody orders a kettle. Until it stands on the packing table, five questions need an answer. Each one has its own program.'],
    `THE WAY OF ONE BOX (3 min)
Walk along the chain with the kettle.

1 WHO? Ten robots, forty boxes. Which robot takes this one? (E1.3)
2 WHICH WAY? The shortest way for this robot alone. That is A* from C5.
3 WHEN? Nine others are on the road. Who drives first over the crossing? (E1.4)
4 WHAT IF? The plan says step 17, but a person stands in the way. (E1.4, and E3 for the brake)
5 WHO OPENS? Behind the hall there is a door, and behind the door a lift of another company. (E1.6)

Ask: "Which question is the hardest one for a computer?" Most say 1 or 2. It is number 3. For a thousand robots, question 1 takes less than a tenth of a second. To find the best plan for question 3 can take too long even for ten robots, as we will see.

WHY NOT ALL FIVE TOGETHER? One big calculation would be too large, and the world changes while it runs. Solving one after the other costs some quality. In return, every part can be tested and repaired alone.`,
  );
  [
    ['1', 'Who?', 'Ten robots, forty boxes', 'E1.3', X.T],
    ['2', 'Which way?', 'The shortest one, for me alone', 'C5', X.G],
    ['3', 'When?', 'Nine others are on the road', 'E1.4', X.A],
    ['4', 'What if?', 'A person stands in the way', 'E1.4', X.A],
    ['5', 'Who opens?', 'A door and a lift of another company', 'E1.6', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 2.47;
    D.card(s, x, 2.5, 2.25, 2.75);
    D.dot(s, x + 0.2, 2.7, 0.62, r[4], r[0], { fs: 20 });
    D.txt(s, r[3], { x: x + 1.1, y: 2.7, w: 1.0, h: 0.62, fontSize: 15, color: X.G, align: 'right', valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.2, y: 3.47, w: 1.95, h: 0.45, fontSize: 20, bold: true, color: r[4] });
    D.txt(s, r[2], { x: x + 0.2, y: 3.95, w: 1.9, h: 1.2, fontSize: 17 });
    if (i < 4) D.line(s, x + 2.27, 3.85, x + 2.45, 3.85, { arrow: true, w: 3, color: X.DK });
  });
  key(s, 'One program for all five would be too large, and the world does not wait. So each question is solved alone, quickly, and again and again.', 0.6, 5.5, 12.13, 0.95, { fs: 19 });

  D.courseMap(
    'E1',
    `COURSE MAP (1 min)
Part 1 was about robots without a boss: messages, swarms, common maps, learning together. Part 2 is about a fleet with a centre.

What we use from before: the search A* and the guess that is never too large (C5), messages that are late or lost and the broker of MQTT (C1), shelves that come to people (C6), one helper for many robots (C6, E2), and the safety function that stops a robot by itself (E3).

What comes next: people (E2), safety (E3), and the design of a whole system (E4).`,
  );

  // ════════════════ E1.3
  D.section('E1.3 Who does what?', 'E1.3');

  //   animation E1_part2_slide04_topic3_opener.gif made by E1/E1_part2_opener_animations.py, part "p1"
  s = opener(
    'E1.3',
    'Who fetches which box?',
    ['Seven robots, seven boxes, 5,040 possibilities.'],
    'About @T3@ minutes',
    `OPENER (1 min)
Every robot looks at every box and tells its price: the thin lines. Then one line stays for each robot, and they drive.

7 x 6 x 5 x 4 x 3 x 2 x 1 = 5,040 ways to give seven boxes to seven robots. The program behind this picture did not try them all.`,
  );
  await D.fit(s, G + 'E1_part2_slide04_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: seven coloured robots send bids to seven boxes, then each one drives to its box');

  const TAB = (hi) => {
    const v = [[4, 5, 9], [5, 12, 13], [8, 9, 10]];
    return [['Seconds', 'Box 1', 'Box 2', 'Box 3'], ...v.map((r, i) => [`**Robot ${i + 1}**`, ...r.map((q, j) => (hi[`${i}${j}`] ? `[[${hi[`${i}${j}`]}|${q}]]` : String(q)))])];
  };
  const TO = { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 1.61, 1.61, 1.61], fs: 22, rowH: [0.6, 0.72, 0.72, 0.72] };
  s = D.slide(
    'Text left',
    'Three robots, three boxes: your turn',
    [
      'The table shows how many seconds each robot takes to reach each box. Every robot gets one box.',
      'Which robot takes which box, so that the **total** is as small as possible?',
      'A simple rule: take the smallest number of the table first. Then the next number that is still possible.',
      'Is the result of this rule the best one?',
    ],
    `YOUR TURN (3 min)
Write the table on the board. Two minutes alone or in pairs.

This is an ASSIGNMENT problem: every robot gets exactly one job, every job exactly one robot, and the total cost should be as small as possible. We met it in part 1, when the drones got their places in the picture.

Hints: "How many different answers are there?" Robot 1 has three choices, robot 2 then two, robot 3 one: 3 x 2 x 1 = 6.

Do not give the answer yet. It is on the next slide.`,
  );
  D.table(s, TAB({}), TO);
  key(s, 'How many possibilities are there? Try some of them, and write down your smallest total.', 5.7, 4.5, 7.03, 1.0, { fs: 20 });

  s = D.slide(
    'Text left',
    'The smallest number first is not the best',
    [
      'The simple rule takes 4, then 9. For robot 2 only box 3 is left: 13. The total is **26**.',
      'The best of the six possibilities has the total **20**. Robot 1 and robot 3 do not get their fastest box.',
      'Robot 2 loses 7 seconds if it does not get box 1. Robot 1 loses only 1 second.',
      'So do not ask who is fastest. Ask who loses most with the **second** choice.',
    ],
    `ASSIGNMENT (3 min)
All six totals: 20, 23, 26, 26, 26, 29.

A rule that always takes what looks best at this moment is called GREEDY. It does not see what is left for the others. Robot 1 takes box 1, but robot 2 needs box 1 much more: both other boxes are far away from it.

EVERYDAY LIFE: three friends move house. One is strong, one can drive. If the only driver starts to carry boxes, because she stands next to them, the van does not move.

WHERE THE SAME PROBLEM APPEARS: taxis and customers; the 320 drones of part 1 and their places; people in two camera pictures; predictions and true boxes when an object detector is trained (D1).`,
  );
  D.table(s, TAB({ '00': 'a', 21: 'a', 12: 'a', '01': 's', 10: 's', 22: 's' }), TO);
  big(s, 5.7, 4.45, 3.42, '4 + 9 + 13 = 26', 'smallest number first', X.A, 1.3);
  big(s, 9.31, 4.45, 3.42, '5 + 5 + 10 = 20', 'the best total', X.S, 1.3);

  s = D.slide(
    'Text left',
    'Do not try them all',
    [
      'With 10 robots a computer can still try every possibility. With 20 it would need **77 years**.',
      'A method from 1955, the **Hungarian method**, finds the best total without trying them all.',
      'In Python it is one line. A table of 1,000 robots and 1,000 boxes takes less than a tenth of a second.',
      'The hard part comes later: a second from now the table is out of date.',
    ],
    `ONE LINE (3 min)
3! = 6. 10! = 3,628,800. 20! = 2.4 x 10^18. With 10^9 tries per second 20! takes 2.4 x 10^9 seconds = 77 years. 1,000! has 2,568 digits.

MEASURED on a laptop of 2026 with random numbers: 0.04 s for 1,000 x 1,000 and 0.5 s for 3,000 x 3,000 (middle of five runs).

HISTORY: Harold Kuhn published the method in 1955 and named it after two Hungarian mathematicians, Dénes Kőnig and Jenő Egerváry, whose ideas he used. The function in SciPy uses a later and faster relative of it (Crouse, 2016). Both give the best total.

THE IDEA IN ONE MINUTE: subtract the same number from a complete row. The best choice does not change, because every robot takes exactly one box. The same is true for columns. Subtract until every robot can take a zero. All steps are in E1.G11.

THE LAST SENTENCE: orders arrive, robots become free, batteries become empty. So the calculation is repeated again and again, and only the next job of a robot is really fixed.

ASK: "What is the danger if the plan is new every second?" Robots may turn round again and again. So a job is only taken away if the new plan is clearly better.`,
  );
  D.table(
    s,
    [
      ['Robots', 'Possibilities', 'Try them all*', 'The method'],
      ['3', '6', 'at once', 'at once'],
      ['10', '3.6 million', '0.004 s', 'at once'],
      ['20', '2.4 × 10¹⁸', '[[a|77 years]]', 'at once'],
      ['1,000', '2,568 digits', 'never', '**0.04 s**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.9, 1.85, 1.65, 1.63], fs: 18, rowH: [0.5, 0.5, 0.5, 0.5, 0.5] },
  );
  D.txt(s, '* with a billion tries per second', { x: 5.7, y: 3.95, w: 7.03, h: 0.3, fontSize: 14, color: X.G });
  D.code(
    s,
    `from scipy.optimize import linear_sum_assignment

seconds = [[4, 5, 9], [5, 12, 13], [8, 9, 10]]
robot, box = linear_sum_assignment(seconds)
# robot: 0 1 2     box: 1 0 2     total: 20`,
    5.7, 4.35, 7.03, 1.65, 16,
  );
  src(s, `Method: ${cites('kuhn1955')}. Program: ${cites('crouse2016', 'scipy_lsa')}. Times: own measurement`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G11', 'The method step by step');

  //   animation E1_part2_slide07_topic3_match.gif made by E1/E1_part2_animations_2d.py, part "match"
  s = D.slide(
    'Text left',
    'The last robot pays',
    [
      'Nine robots, nine boxes. On the left the nearest pair is always taken first.',
      'This looks good for a long time. Then the last robot has to cross the whole hall: **26 metres**.',
      'On the right you see the smallest total. The longest way is 10 metres.',
      'We chose this example because the difference is large. The next slide shows the average.',
    ],
    `GREEDY AGAINST BEST (2 min)
Left: 73 m together, the longest way is 26.2 m. Right: 52 m together, the longest way is 10.2 m.

BE OPEN ABOUT THE EXAMPLE: our program searched through many random halls until it found one in which the simple rule is at least 40% worse. A single picture is no proof.

Ask: "For whom is the simple rule bad?" For the robot that chooses last, and for the customer who waits for its box.`,
  );
  await fig(s, G + 'E1_part2_slide07_topic3_match.gif', 'Animation: nine robots get nine boxes. With the nearest pair first the last line crosses the whole hall, 73 metres together. With the smallest total all lines are short, 52 metres together', {
    key: '73 metres or 52 metres: the same robots and the same boxes.',
    src: 'Own simulation, an example with a large difference',
  });

  s = D.slide(
    'Text left',
    'How much worse is a simple rule?',
    [
      'We placed robots and boxes at random in 2,000 halls of 50 m × 30 m.',
      'With 10 robots the rule “nearest pair first” drives **12%** more than the best plan. In one hall of twenty it is more than 29%.',
      'If the robots choose one after the other, it is 20% more.',
      'The larger the team, the more a good plan saves. With three robots the simple rule often finds the best plan.',
    ],
    `THE AVERAGE (3 min)
2,000 random halls for each team, as many boxes as robots, ways along the walls (difference in x plus difference in y).

METRES PER ROBOT: any box at random 26.7; one robot after the other takes its nearest box 15.2; nearest pair first 14.2; best plan 12.8 (all for 10 robots).

HOW MUCH MORE THAN THE BEST, average and the range that contains 90% of the halls:
3 robots: in turn 9% (0 to 46%), nearest pair 5% (0 to 29%). In 63% of the halls the nearest pair rule finds the best plan.
10 robots: in turn 20% (1 to 47%), nearest pair 12% (0 to 29%).
50 robots: in turn 33% (18 to 51%), nearest pair 21% (11 to 34%).

TWO OBSERVATIONS
1 The largest step is from "any box" to "a near box". The step from there to the best plan is smaller. A first simple idea often brings most of the gain.
2 With more robots and boxes all ways become shorter: 12.8 m with 10 robots, 6.6 m with 50. There is always a box nearby. Large taxi fleets have the same advantage.`,
  );
  bar(
    s, ['3 robots', '10 robots', '50 robots'],
    [
      ['One robot after the other', [3, 10, 50].map((n) => n0(100 * (J['halls' + n].turn[0] - 1))), 'p'],
      ['Nearest pair first', [3, 10, 50].map((n) => n0(100 * (J['halls' + n].greedy[0] - 1))), 'a'],
    ],
    5.7, 1.35, 7.03, 4.1,
    { title: 'More metres than the best plan (%)', hi: 40, gap: 60, alt: 'Bar chart: extra way compared with the best plan. One robot after the other: 9, 20 and 33 percent with 3, 10 and 50 robots. Nearest pair first: 5, 12 and 21 percent' },
  );
  key(s, 'Best plan: 12.8 m for each robot with 10 robots, and 6.6 m with 50. In a large team a box is always near.', 5.7, 5.55, 7.03, 0.85);
  src(s, 'Own calculation, 2,000 random halls for each team, averages', 5.7, 6.55, 7.03);

  //   animation E1_part2_slide08_topic3_auction.gif made by E1/E1_part2_animations_2d.py, part "auction"
  s = D.slide(
    'Text left',
    'Let them bid: an auction',
    [
      'All boxes are given out before the robots start. They are called one after the other. Every robot answers with **one** number, its **bid**: when would I arrive at this box?',
      'The lowest bid wins. The winner calculates its next bid from there.',
      'Look at box 4: C already has box 3, and still it wins. Its way ends near box 4.',
      'The centre does not have to know why a robot is expensive.',
    ],
    `AUCTION (4 min)
The numbers at the top are the bids in seconds: the time when this robot would arrive at the box, after all boxes that it already has. No robot moves during the auction. We count only the ways, not the loading.

Box 1: A 4, B 8, C 11, so A wins. Box 2: B with 6. Box 3: C with 6. Box 4: A 19, B 21, C 14, so C wins. Box 5: A with 10. Box 6: A 18, B 22, C 20, so A wins. The last robot arrives after 18 seconds.

PLAY IT IN CLASS (3 minutes): four students stand in different corners. You hold up objects: "The pen on the window sill!" Everybody estimates the number of steps and calls it. The lowest one gets it, and must remember to start from there next time.

WHY COMPANIES LIKE AUCTIONS
Every robot calculates its own price: old battery, wrong gripper, narrow door. A new robot only has to be able to bid. A robot that does not answer does not bid, and the work goes on.

HISTORY: the contract net protocol of Reid Smith, 1980. The software Open-RMF, which we meet in E1.6, asks the fleets for bids, too.

IF COMPANIES COMPETE: a bidder may give a false price. Then the rules of the auction must make true prices worth while. That is a topic of economics.`,
  );
  await fig(s, G + 'E1_part2_slide08_topic3_auction.gif', 'Animation: three robots bid for six boxes, one box after the other. The lowest number wins, and the way of the winner grows', {
    key: 'One short message from each robot for each box.',
    src: `Contract net: ${cites('smith1980')}. Own simulation`,
  });

  s = D.slide(
    'Text left',
    'What belongs in a bid?',
    [
      'The nearest robot is not always the right one. It may be busy, or its battery may be almost empty.',
      'A good bid counts **time**: when am I free, and how long do I need from there?',
      'R1 stands next to the box, but it still has to unload. R2 is far away and free.',
      'R3 would be fastest, but it does not bid. With 8% it needs a charger.',
    ],
    `THE BID (3 min)
Calculate the table with the class. R1: 25 + 5 = 30. R2: 0 + 18 = 18. R3: 0 + 12 = 12, but its battery is at 8%. It would stop on the way. So R2 wins with 18.

WHAT ELSE MAY BELONG IN A BID? The weight that the robot can carry, the right gripper, a ride with the lift, a person who waits.

A bid is a COST FUNCTION: one number that says how expensive a choice is. The person who writes it decides what counts: speed, energy, wear, fairness, silence at night. This decision should be made on purpose and with the people who work in the hall.

LINK TO REINFORCEMENT LEARNING: a bid is an estimate of the cost from here to the end of the job. You can write it by hand, or learn it from data.`,
  );
  D.table(
    s,
    [
      ['Robot', 'Free in', 'Way', 'Battery', 'Bid'],
      ['**R1**, next to the box', '25 s', '5 s', '70%', '30'],
      ['**R2**, at the other wall', '0 s', '18 s', '90%', '[[k|18, wins]]'],
      ['**R3**, in the next aisle', '0 s', '12 s', '[[a|8%]]', 'no bid'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.75, 0.95, 0.85, 1.05, 1.43], fs: 18, rowH: [0.5, 0.7, 0.7, 0.7] },
  );
  key(s, 'The bid says what is important: speed, energy, fairness, silence at night. People decide this, the robot only calculates.', 5.7, 4.3, 7.03, 1.2, { fs: 19 });

  s = D.slide(
    'Text left',
    'The box at the back waits',
    [
      'The hall of the exercise: eight robots, and new orders all the time.',
      'If the best price always wins, a box at the back can wait **for ever**. In 94 of 100 tests an order from the first step was still open at the end.',
      'If the oldest order goes first, the longest wait is 109 steps. But fewer boxes arrive.',
      'A discount for waiting helps: every step makes the box 0.1 steps cheaper. This is called **ageing**.',
    ],
    `STARVATION AND AGEING (4 min)
All numbers: the program of the exercise, 8 robots, booked cells, 600 steps, average of 100 random lists of orders. In brackets the range of 90% of the lists.
Oldest first: 133 boxes (129 to 137), longest wait 109 steps (104 to 115).
Best price, bid = steps until free + steps to the box: 145 boxes (141 to 149), longest wait 598 steps, the whole test. It would grow in a longer test.
The same with the discount: 141 boxes (137 to 145), longest wait 170 steps (158 to 184).
"Longest wait": the longest time from the order to the packing table. For an order that is still open after 600 steps we count its age.

THE REPORT OF THE EXERCISE has two numbers for this: the longest wait of the boxes that have ARRIVED, and the age of the oldest order that is still OPEN. For the best price the first one is only 368 steps on average. The box that never arrives is missing in it. Always ask what is not counted.

THE WORD in computer science is STARVATION. The scheduler of an operating system has the same problem: a process with low priority may never get its turn. What helps has the same name there, ageing.

Ask: "Which of the three would you choose as the boss of the warehouse?" Then: "And as the customer who waits for the box at the back?"

FOR FAST STUDENTS: a discount of 0.4 steps gives 137 boxes and 120 steps, almost like "oldest first". A discount of 0.05 gives 143 boxes and 229 steps.

REMEMBER FOR ALL MEASUREMENTS: look at the average and at the worst case. E3 says the same for safety.`,
  );
  {
    const L = ['oldest first', 'best price', 'best price, with ageing'],
      K = ['jobs_turn', 'bid_free', 'bid_aged'];
    bar(s, L, [['Boxes', K.map((k) => n0(M[k].boxes[0])), 's']], 5.7, 1.35, 7.03, 2.2, { title: 'Boxes delivered in 600 steps', hi: 185, gap: 70 });
    bar(s, L, [['Steps', K.map((k) => n0(M[k].longest[0])), 'a']], 5.7, 3.6, 7.03, 2.2, { title: 'Longest wait in 600 steps, open orders included', hi: 770, gap: 70 });
    D.card(s, 5.7, 5.85, 7.03, 0.65);
    D.eq(s, 'E1_part2_eq_price', 5.85, 5.85, { fs: 17, w: 6.73, h: 0.65 });
  }
  src(s, 'Own simulation, average of 100 random lists of orders', 5.7, 6.62, 7.03);

  //   animation E1_part2_slide11_topic3_routes.gif made by E1/E1_part2_animations_2d.py, part "routes"
  s = D.slide(
    'Text left',
    'A small total, or an early finish?',
    [
      'Three robots, nine boxes. What does “best” mean?',
      '**Smallest total:** one robot stays at home, another one does most of the work. They finish after 66 seconds.',
      '**Earliest finish:** all three drive. Together they drive 26 metres more, but they finish after 48 seconds.',
      'Both plans are the best possible. They answer different questions.',
    ],
    `TOTAL OR FINISH (3 min)
Both plans were found by trying every way to share the nine boxes among three robots (3^9 = 19,683) with the best order in each tour. Speed 1 m/s, so metres and seconds are the same number.
Smallest total: 0 + 37.1 + 65.6 = 102.7 m. Earliest finish: 43.7 + 37.1 + 48.1 = 128.9 m, the last robot is ready after 48.1 s.

WHEN DO YOU WANT WHICH?
Smallest total: energy, wear, a normal day with orders all the time.
Earliest finish: a lorry leaves at 18:00; a search after an earthquake; a field that must be mown before the rain.

THIS IS HARDER THAN BEFORE. When one robot does several boxes, the order of the boxes counts, too. No fast method is known that always finds the best tours. In practice one uses auctions, or improves a first plan step by step.

EVERYDAY LIFE: group work. The smallest total of hours is often reached when the best student does everything. Is this the goal of group work?

LINK TO MACHINE LEARNING: a loss that uses the average, or one that uses the worst case.`,
  );
  await fig(s, G + 'E1_part2_slide11_topic3_routes.gif', 'Animation: with the smallest total one robot stays at home and the team is ready after 66 seconds; with the earliest finish all three drive and are ready after 48 seconds', {
    key: 'Before you optimise, say **what** shall be small.',
    src: 'Own calculation, all possibilities tried',
  });

  s = D.slide(
    'Text left',
    'How good is an auction?',
    [
      'We compared auctions with the best of all plans: three robots, nine boxes, 300 random halls.',
      'If the total shall be small, a robot bids its **extra** way. The result is almost the best one.',
      'If the finish shall be early, it bids its **whole** tour. Here the auction is 21% worse on average.',
      'With the wrong bid the finish is 51% later than necessary.',
    ],
    `HOW GOOD? (3 min)
All nine boxes are open at the beginning. In every round each robot names its price for every open box, and the lowest price of all wins one box. Then the next round begins. (On the slide "Let them bid" the boxes came one after the other. This version looks at all of them.)

AVERAGES of 300 halls of 50 m x 30 m:
Total: best 74.3 m, auction 75.5 m. Ratio 1.01, in 90% of the halls between 1.00 and 1.08.
Longest tour: best 32.8 m, auction 39.5 m. Ratio 1.21, in 90% of the halls between 1.00 and 1.54.
Wrong bid (extra way, but we want the early finish): longest tour 49.7 m. Ratio 1.51.
The percentages on the slide are averages of the 300 ratios. So they differ a little from the ratio of the averages.

The best plan was found by trying all possibilities. For nine boxes this takes a moment, for thirty it is hopeless. The auction needs nine rounds.

THEORY: for the total, this auction is never worse than twice the best. For the finish, the guarantee is much weaker. See E1.G12.`,
  );
  D.table(
    s,
    [
      ['What shall be small?', 'Best of all plans', 'Auction', 'Worse by'],
      ['Total way', '74 m', '75 m', '[[k|1%]]'],
      ['Longest tour', '33 m', '40 m', '[[a|21%]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.4, 1.93, 1.4, 1.3], fs: 19, rowH: [0.75, 0.7, 0.7] },
  );
  rows(
    s,
    [
      ['Small total', 'bid = how much longer does my tour become?', X.S],
      ['Early finish', 'bid = how long is my whole tour then?', X.A],
    ],
    5.7, 3.85, 7.03, 0.75, 0.12, 2.0, { f1: 18, f2: 17 },
  );
  key(s, 'The bid must fit the goal of the team.', 5.7, 5.6, 7.03, 0.75, { fs: 20 });
  src(s, 'Own calculation, average of 300 random halls. “Worse by” is the average over the halls', 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G12', 'How far from the best?');

  s = D.slide(
    'Title only',
    'Which method for which team?',
    null,
    `COMPARISON (2 min)
Read the table line by line and let the class name an example for each.

OLDEST FIRST: a queue. It is fair and easy to explain. Good when the order of the jobs matters, for example in a hospital pharmacy.
NEAREST BOX: one sentence, runs on every robot. All need one common list, so that no box is fetched twice.
AUCTION: when robots differ or belong to different companies. It needs one message from each robot for each box.
BEST PLAN: when one computer knows all ways and many jobs are given out at the same moment.

LINK TO PART 1: the first three can also work without a centre, if the list or the auctioneer can move to another robot.`,
  );
  D.table(
    s,
    [
      ['Method', 'Idea', 'Good for', 'Weak point'],
      ['**Oldest first**', 'a queue of orders', 'fair service, fixed sequence', 'long trips without a box'],
      ['**Nearest box**', 'each free robot takes a near box', 'a first version, a small team', 'the box at the back waits'],
      ['**Auction**', 'the lowest bid wins', 'different robots or companies', 'the best plan is not guaranteed'],
      ['**Best plan**', 'one computer calculates the smallest total', 'many jobs at the same moment', 'must know all ways of all robots'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 3.6, 3.3, 3.13], fs: 18, rowH: [0.5, 0.85, 0.85, 0.85, 0.85] },
  );
  key(s, 'All four can use a bid with time, battery and ageing. The table only says how the numbers are used.', 0.6, 5.5, 12.13, 0.85, { fs: 19 });

  s = D.slide(
    'Text left',
    'Forty boxes: which method wins?',
    [
      'Now the hall of today: ten robots, forty boxes. The robots **book** their cells, so that they do not meet (next topic). We measured the time until the last box is on its table.',
      'The four methods differ by less than **2%**.',
      'Why? The order fixes shelf and table, so the shortest way **with** the box is the same for every robot. Mainly the way **to** the box can be saved. And after the start usually only one robot is free at a time.',
    ],
    `MEASURE FIRST (3 min)
Average of 200 random lists with forty orders, in brackets the range of 90% of the lists:
oldest first 163 steps (153 to 174), nearest box 162 (152 to 171), auction 161 (151 to 170), best plan 161 (153 to 170).

THE REAL WAY WITH THE BOX can be longer than the shortest one, because a robot drives around the bookings of the others. In one list the forty shortest ways have 496 cells together, and the robots drove 570 to 582. So the method changes this part a little, too.

THE DIFFERENCE between the four averages is smaller than the spread from list to list. With one single run you could "prove" any of them to be the best.

WHY IS THE BEST PLAN NOT THE BEST HERE? It finds the smallest total for the robots that are free at this moment. It does not know the traffic, and it does not know which robot becomes free next.

DOES IT ALWAYS LOOK LIKE THIS? No. In our large random halls the difference between a simple rule and the best plan was 12 to 21%. Large halls, long trips without a box and many free robots at once make a good plan worth while.

So the expensive question in this hall is not "who?". It is "when?". This is the next topic.`,
  );
  bar(
    s, ['oldest first', 'nearest box', 'auction', 'best plan'],
    [['Steps', ['turn', 'nearest', 'auction', 'best'].map((k) => n0(T['jobs ' + k].t)), 't']],
    5.7, 1.35, 7.03, 3.75,
    { title: 'Steps until the last of forty boxes is on its table', hi: 205, gap: 60, alt: 'Bar chart: 163 steps with the oldest order first, 162 with the nearest box, 161 with an auction, 161 with the best plan' },
  );
  key(s, 'Measure first whether a clever method is worth its work. In this hall the narrow aisles decide.', 5.7, 5.25, 7.03, 1.1, { fs: 19 });
  src(s, 'Own simulation, ten robots, average of 200 random lists', 5.7, 6.55, 7.03);

  // ════════════════ E1.4
  D.section('E1.4 Passing each other', 'E1.4');

  //   animation E1_part2_slide13_topic4_opener.gif made by E1/E1_part2_opener_animations.py, part "p2"
  s = opener(
    'E1.4',
    'How do ten robots pass each other?',
    ['Each robot knows its shortest way. Together these ways block the hall.'],
    'About @T4@ minutes',
    `OPENER (1 min)
Fourteen robots in the hall of the exercise. A bright light carries a box, a coloured one drives empty. Look for a place where two lights come close, and see how one of them waits for a moment.

In this film every cell was reserved in advance.`,
  );
  await D.fit(s, G + 'E1_part2_slide13_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: fourteen lights drive through the aisles of a warehouse at night and leave traces');

  //   animation E1_part2_slide14_topic4_conf.gif made by E1/E1_part2_animations_2d.py, part "conf"
  s = D.slide(
    'Text left',
    'Three ways to be in the way',
    [
      'Every single way is perfect. Problems appear only when the ways come together.',
      '**Conflict in a cell:** two robots want the same cell at the same time.',
      '**Conflict on an edge:** two robots want to change places. They are never in the same cell, but they would drive through each other.',
      '**Deadlock:** each robot waits for another one, in a ring. Without help they wait for ever.',
    ],
    `CONFLICTS (4 min)
THE WORLD OF THIS TOPIC: a floor made of cells, and time in steps. In each step a robot goes to a neighbouring cell or waits.

CELL: easy to check. EDGE: A goes from cell 5 to 6 while B goes from 6 to 5. A program that only compares cells finds nothing wrong here. This is a common mistake.

DEADLOCK: a ring of waiting. Computer engineers know it from operating systems: four processes, four locks.
In the picture all four could move at the same moment. But each one waits until the cell in front of it is empty, and it never becomes empty.

DEMONSTRATION: four students stand in a square, each with a hand on the shoulder of the next one. Rule: "Go one step as soon as the person in front of you has gone." Wait ten seconds.

Ask: "How do drivers prevent this at a crossing?" Do not enter the crossing if you cannot leave it. This is a good rule for robots, too.`,
  );
  await fig(s, G + 'E1_part2_slide14_topic4_conf.gif', 'Animation: two robots enter the same cell; two robots in neighbouring cells want to change places; four robots wait for each other in a ring');
  rows(
    s,
    [
      ['Cell', 'Is the next cell free at the next step?', X.A],
      ['Edge', 'Does a robot come from there to me in the same step?', X.T],
      ['Deadlock', 'One step ahead is not enough. It needs a plan or a rule', X.S],
    ],
    5.7, 4.25, 7.03, 0.66, 0.1, 1.55, { f1: 18, f2: 17 },
  );
  D.deeper(s, 'E1.G17', 'Deadlock: rules and a test');

  s = D.slide(
    'Text left',
    'Plan all ten robots at once?',
    [
      'In a hall with 100 cells one robot can be in 100 places. For A* this is a small search.',
      'Two robots together: 100 × 100 = 10,000 situations. Still easy.',
      'Ten robots together: a one with **20 zeros**. No computer can look at all of them.',
      'So practical methods plan for **one robot at a time** and handle the conflicts separately.',
    ],
    `THE EXPLOSION (2 min)
Situations = cells to the power of robots. This is an upper limit, because two robots may not stand in one cell. Without these cases ten robots still have 6.3 x 10^19 situations.

The moves explode, too. Every robot has five possibilities: four directions and waiting. Ten robots: 5^10 = 9,765,625 joint moves in one step, at most. Walls and conflicts take some of them away.

To find the best plan for all is NP-hard: no method is known that is fast in every case (E1.G15). Good plans can be found quickly. The next slides show how.

THE NAME of the field is multi-agent path finding, MAPF. Computer games had the problem early: 200 figures want to cross one bridge.

LINK to E1.7 in part 1: the joint brain of ten learners had more than a million joint actions. It is the same explosion.`,
  );
  D.table(
    s,
    [
      ['Robots', 'Situations, at most', 'Joint moves, at most'],
      ['1', '100', '5'],
      ['2', '10,000', '25'],
      ['5', '10¹⁰', '3,125'],
      ['10', '**10²⁰**', '**9.8 million**'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.3, 2.4, 3.33], fs: 18, rowH: [0.55, 0.62, 0.62, 0.62, 0.62] },
  );
  D.card(s, 5.7, 4.65, 7.03, 0.9);
  D.eq(s, 'E1_part2_eq_states', 5.85, 4.65, { fs: 20, w: 6.73, h: 0.9 });
  key(s, 'One after the other gives a good plan, not always the best one.', 5.7, 5.7, 7.03, 0.75);
  D.deeper(s, 'E1.G15', 'When is there a plan?');

  //   animation E1_part2_slide16_topic4_space.gif made by E1/E1_part2_animations_2d.py, part "space"
  s = D.slide(
    'Text left',
    'Reserve cells like seats in a cinema',
    [
      'A seat ticket says row, seat and **time**. We do the same with cells: cell (4, 3) at step 7 belongs to robot 2.',
      'In the picture time goes upwards. A way is a line that climbs. A robot that waits goes straight up.',
      'On the floor the ways cross. In space the lines never touch: at each time each cell has one robot.',
      'Robot 1 plans first. Robot 2 plans around it, then robot 3.',
    ],
    `CELLS AND TIME (4 min)
This is the key picture of the topic. Give it time.

THE ANIMATION: four robots on a floor with four blocks. On the floor you see the shadows of the ways, and they cross several times. Above the floor the lines never touch. All white dots climb at the same speed, because time is the same for all.

LOOK AT THE ORANGE ONE: its shortest way would have 9 steps, but it needs 13. It planned second and has to go around the teal one, which planned first and needs only 8 steps.

THE TABLE of all bookings is the RESERVATION TABLE. The method is called prioritised planning or cooperative A*. David Silver described it in 2005 for computer games.

You have seen the idea in C5: time as one more direction.

Ask: "How does the line of a parked robot look?" It goes straight up for ever. A parking place in an aisle would block this aisle for all later plans. So our hall has parking places beside the road.`,
  );
  await fig(s, G + 'E1_part2_slide16_topic4_space.gif', 'Animation: four coloured lines climb above a floor plan; their shadows cross, but the lines do not touch', { src: `Method: ${cites('silver2005')}. Own simulation` });

  s = D.slide(
    'Text left',
    'The booking table by hand',
    [
      'Robot 1 drives from W to E over the crossing. It plans first and books its cells.',
      'Robot 2 wants to drive from S to N. At step 1 the crossing X is booked.',
      'So it books S for one more step: it **waits**. At step 2 it drives over X.',
      'The last cell stays booked after the arrival, because the robot is still there.',
    ],
    `BY HAND (4 min)
Draw the crossing and the empty table on the board. Fill in robot 1 with the class: W at step 0, X at step 1, E from step 2 on.

Then robot 2: S at step 0. It would like X at step 1. Booked. Can it wait at S? Yes, S is free at step 1. X at step 2: free, because robot 1 has gone on to E. N from step 3 on.

NEW TASK: robot 3 stands at N at step 0 and wants to go to W. Can it plan now? At step 1 X is booked by robot 1, at step 2 by robot 2. It could take X at step 3 and be in W at step 4. But robot 2 enters N at step 3, exactly when robot 3 leaves it. At step 2 robot 2 is in X and robot 3 in N. From step 2 to step 3 they would change places: a conflict on the edge. So robot 3 finds no plan. In the order 1, 3, 2 all three arrive: robot 3 takes X at step 2 and W at step 3, robot 2 takes X at step 3 and N at step 4. The order counts. The slide after next is about this.`,
  );
  {
    const x = 6.05, y = 1.45, c = 0.72;
    const cell = (i, j, t, col, f) => H.box(s, t, null, x + i * c, y + j * c, c - 0.05, c - 0.05, f || 'FFFFFF', { fs: 18, color: col || X.INK });
    D.card(s, 5.7, 1.35, 7.03, 2.35);
    cell(1, 0, 'N');
    cell(0, 1, 'W');
    cell(1, 1, 'X', X.INK, 'F7DDB5');
    cell(2, 1, 'E');
    cell(1, 2, 'S');
    D.txt(s, ['[[s|Robot 1:]] W, X, E', '[[a|Robot 2:]] S, wait, X, N'], { x: 8.7, y: 1.6, w: 3.8, h: 1.8, fontSize: 20, valign: 'middle', paraSpaceAfter: 8 });
    const o = '[[s|1]]', t = '[[a|2]]';
    D.table(
      s,
      [
        ['Cell', 'Step 0', 'Step 1', 'Step 2', 'Step 3'],
        ['**W**', o, '', '', ''],
        ['**X**', '', o, t, ''],
        ['**E**', '', '', o, o],
        ['**S**', t, t, '', ''],
        ['**N**', '', '', '', t],
      ],
      { x: 5.7, y: 3.85, w: 7.03, colW: [1.43, 1.4, 1.4, 1.4, 1.4], fs: 18, rowH: [0.42, 0.42, 0.42, 0.42, 0.42, 0.42], align: ['left', 'center', 'center', 'center', 'center'] },
    );
  }

  s = D.slide(
    'Text left',
    'A* with one more number',
    [
      'A **state** of the search is now a cell **and** a step.',
      'Waiting is a move, too: the same cell, one step later.',
      'Two tests are new. Is the cell booked at the next step? Does another robot come from there to me?',
      'The rest is A* (C5): steps so far (//g//) plus steps still needed on an empty road (//h//).',
    ],
    `A* FOR ROBOT 2 (3 min)
The same crossing as on the last slide. Robot 1 has booked W, X and E. Robot 2 starts at S and wants to go to N.

FIRST ROW: X at step 1 is booked. This state is thrown away.
SECOND ROW: wait in S. One step is used (g = 1), and two are still needed (h = 2). Together 3. It is the only state that is left, so it is opened next.
THIRD ROW: X at step 2 is free. g = 2, h = 1. Together 3.
FOURTH ROW: wait once more: 2 + 2 = 4. It stays in the list, but it is not needed.
LAST ROW: N at step 3. The goal, after three steps.
From X the robot could also go to W, go to E or wait. E is booked, the other two have a larger sum. We left them out.

THE GUESS h is the true distance on the empty road. Other robots can only make the way longer. So the guess is never too large, and the way that is found is a shortest one for this robot, with the bookings that exist.

THE GOAL needs one more test: is it free for ever from this step on? The robot stays there.

A LIMIT is needed, too. Time never ends, so there are always new states. In a blocked hall the search would run for ever. The exercise searches about 140 steps ahead.

THE PROGRAM is in E1.G21. In the exercise it is the class Booking in tools.py.`,
  );
  D.table(
    s,
    [
      ['From', 'To', 'Booked?', '//g// + //h//'],
      ['S, step 0', 'X, step 1', '[[a|yes, by robot 1]]', 'dropped'],
      ['S, step 0', 'S, step 1 (wait)', 'no', '[[k|1 + 2 = 3]]'],
      ['S, step 1', 'X, step 2', 'no', '[[k|2 + 1 = 3]]'],
      ['S, step 1', 'S, step 2 (wait)', 'no', '2 + 2 = 4'],
      ['X, step 2', '**N, step 3**', 'no', '[[k|3 + 0 = 3]]'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [1.45, 2.13, 1.95, 1.5], fs: 18, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, 'The smallest sum is always opened first. So robot 2 waits once and then drives.', 5.7, 5.05, 7.03, 1.0, { fs: 19 });
  src(s, `Method: ${cites('hart1968', 'silver2005')}`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G21', 'The program');

  //   animation E1_part2_slide18_topic4_prio.gif made by E1/E1_part2_animations_traffic_and_lifting.py, part "prio"
  s = D.slide(
    'Text left',
    'Who may plan first?',
    [
      'A corridor with one niche. A wants to go to the right, B to the left.',
      'Above, A plans first and takes the straight way. B cannot reach the niche in time and finds **no plan**.',
      'Below, B plans first. A sees the bookings of B, waits in the niche, and both arrive after 11 steps.',
      'So planning one after the other can fail, although a plan exists.',
    ],
    `THE ORDER COUNTS (3 min)
The corridor has seven cells, the niche is next to the second one. A starts on the left, B on the right.

ABOVE: A books the seven cells for steps 0 to 6 and then parks on the starting place of B. Whatever B does, it is in the way.
BELOW: B drives straight through. A goes into the niche, waits there, and arrives after 11 steps.

A method that finds a plan whenever one exists is called COMPLETE. Prioritised planning is not complete, and its plan is not always the shortest one for the team.

COMPARE WITH PART 1, "Two robots, one narrow corridor": there two learners found a custom by trying. Two separate learners needed about 800 rounds, one common brain about 400. Here a program calculates the plan at once, because it knows the map and the rules. If you know the rules of the world, you can plan. If you do not know them, learning can help.`,
  );
  await fig(s, G + 'E1_part2_slide18_topic4_prio.gif', 'Animation: a corridor with a niche. If A plans first, B finds no way; if B plans first, A waits in the niche and both arrive after 11 steps', {
    key: 'The same corridor, the same two robots. Only the order of planning is different.',
    src: 'Own simulation',
  });

  s = D.slide(
    'Text left',
    'What helps when a robot finds no plan?',
    [
      '**Another order:** the robot that failed plans first in the next attempt.',
      '**Other places:** let robots start and stop **beside** the road, never on it.',
      '**One rule more:** do not drive over the place of a robot that has not planned yet. With both, a plan was found in all 500 tests.',
      'Sometimes it is cheaper to change the building than the program.',
    ],
    `THREE THINGS THAT HELP (3 min)
THE TEST: 16 robots in our hall, 500 random tasks, one random order of planning each. "Solved" means: all 16 found a way in the first attempt.
Starts and goals on the road: 165 of 500.
Starts and goals beside the road (parking places and shelves): 433 of 500.
Beside the road, and no robot drives over the starting place of a robot that has not planned yet: 500 of 500.
With 8 robots: 453, 494 and 500 of 500.

WHY DOES IT ALWAYS WORK THEN? In the worst case a robot waits at its place until all robots that planned earlier have arrived. Then the road is empty, and it can drive. The places beside the road never block it.
A hall in which all places lie like this is called WELL-FORMED (Čáp and others, 2015). The proof is in E1.G15. It also needs a search that looks far enough ahead.

Ask: "Where do cars park in a city?" At the side of the road, in most cases. Now you know why.`,
  );
  bar(
    s, ['places on the road', 'places beside the road', 'beside the road, and start places kept free'],
    [['Solved', [P['priority road 16'].starts_free, P['priority beside 16'].starts_free, P['priority beside 16'].starts_kept], 's']],
    5.7, 1.35, 7.03, 4.0,
    { title: '16 robots: tasks solved in the first attempt (of 500)', hi: 620, gap: 60, cf: 14, alt: 'Bar chart: 165 of 500 tasks solved with places on the road, 433 with places beside the road, 500 if also the starting places are kept free' },
  );
  key(s, 'Parking places beside the road are a part of the software.', 5.7, 5.5, 7.03, 0.85, { fs: 19 });
  src(s, `Well-formed halls: ${cites('cap2015')}. Own simulation`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G15', 'When is there a plan?');

  s = D.slide(
    'Title only',
    'Repair only the conflicts',
    null,
    `CONFLICT-BASED SEARCH (4 min)
Sharon, Stern, Felner and Sturtevant, 2015. This method finds the best plan for all, if it has enough time.

ABOVE: first every robot plans alone, as if there were no others. The total is 8 steps. Then the program looks for the first conflict: A and B both want cell X at step 2.

One of the two has to give way. The program does not know which choice is better, so it tries both. This makes a tree.
LEFT: a new rule for A only: "not in X at step 2". A plans again, B keeps its way. New total: 9.
RIGHT: the same rule for B. New total: 9.

Always continue with the box that has the smallest total. If it has no conflict, it is a best plan.

WHY IS IT OFTEN FAST? Robots that never meet are planned once and never touched again. The work depends on the conflicts.
WHY CAN IT BE SLOW? Every conflict can double the number of boxes. In our hall with 8 robots, our simple program found the best plan in 122 of 200 random tasks within 3,000 boxes, with 10 robots in only 37 of 200.

SO IT IS A TOOL FOR small teams, or for a check how far a fast method is from the best. Faster versions accept a plan that is a few percent longer.

COMPUTER SCIENCE: a search tree with rules that are added only when they are needed.`,
  );
  {
    const b = (t, l, x, y, w, col, sum) => {
      D.card(s, x, y, w, 1.2);
      D.dot(s, x + w - 1.0, y + 0.22, 0.75, col, String(sum), { fs: 22 });
      D.txt(s, t, { x: x + 0.22, y: y + 0.12, w: w - 1.35, h: 0.45, fontSize: 19, bold: true, color: col });
      D.txt(s, l, { x: x + 0.22, y: y + 0.6, w: w - 1.35, h: 0.45, fontSize: 17 });
    };
    b('Each robot plans alone', 'Conflict: A and B in cell X at step 2', 3.4, 1.35, 6.5, X.A, 8);
    D.line(s, 5.2, 2.6, 3.6, 3.2, { arrow: true, w: 3, color: X.DK });
    D.line(s, 8.1, 2.6, 9.7, 3.2, { arrow: true, w: 3, color: X.DK });
    b('New rule for A', 'A is not in X at step 2', 0.6, 3.25, 5.9, X.S, 9);
    b('New rule for B', 'B is not in X at step 2', 6.83, 3.25, 5.9, X.T, 9);
    D.txt(s, 'The number is the total of all steps. Only the robot with the new rule plans again.', { x: 0.6, y: 4.6, w: 12.13, h: 0.45, fontSize: 18, align: 'center' });
    key(s, '**Conflict-based search** always continues with the smallest total. The first plan without a conflict is a best one. With many conflicts the tree becomes too large.', 0.6, 5.25, 12.13, 1.1, { fs: 19 });
  }
  src(s, `Method: ${cites('sharon2015')}. The numbers are an example`, 0.6, 6.55, 7.5);
  D.deeper(s, 'E1.G13', 'Conflicts and the tree');

  s = D.slide(
    'Title only',
    'Three halls: predict first',
    null,
    `PREDICT (2 min)
The same ten robots, the same forty boxes, the same start. Only the traffic rules differ. All robots take the nearest box.

Let the class vote for each hall: does it finish? In how many steps? Remind them: one robot alone needs 1,155 steps.

TWO-WAY TRAFFIC: each robot takes its shortest way. If the next cell is occupied, it waits until the cell is free.
ONE-WAY STREETS: every road has one direction. Ways become longer, but two robots never meet head to head. If the next cell is occupied, they wait, too.
ONE RULE MORE in these two halls: while its packing table is in use, a robot stays out of the cell in front of the table, also if this cell is empty. The way to a table is also the way back. Without this rule the robot at the table could not leave it.
BOOKED CELLS: the method of the last slides. Each robot books its whole trip: to the shelf, to the table, and home.`,
  );
  [
    ['Two-way traffic', 'Each robot takes its shortest way. If the next cell is occupied, it waits.', X.A],
    ['One-way streets', 'Every road has one direction. If the next cell is occupied, the robot waits.', X.T],
    ['Booked cells', 'Each robot books every step of its trip before it starts.', X.S],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.12;
    D.card(s, x, 1.45, 3.89, 2.75);
    D.dot(s, x + 0.25, 1.7, 0.7, r[2], String(i + 1), { fs: 22 });
    D.txt(s, r[0], { x: x + 1.1, y: 1.7, w: 2.7, h: 0.7, fontSize: 21, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: x + 0.25, y: 2.65, w: 3.4, h: 1.4, fontSize: 19 });
  });
  D.txt(s, 'In halls 1 and 2 a robot also stays out of the cell in front of its packing table while this table is in use.', { x: 0.6, y: 4.4, w: 12.13, h: 0.5, fontSize: 18, valign: 'middle' });
  key(s, 'Ten robots, forty boxes. Which hall finishes, and after how many steps? Write down three numbers.', 0.6, 5.1, 12.13, 1.1, { fs: 21 });

  //   animation E1_part2_topic4_halls.gif made by E1/E1_part2_animations_halls.py, part "halls"
  s = D.slide(
    'Text left',
    'Three halls, the same forty boxes',
    [
      '**Two-way:** after 33 steps the hall stands still, with 4 of 40 boxes delivered. Every robot waits for another one: a deadlock.',
      '**One-way:** finished after 161 steps.',
      '**Booked:** finished after 162 steps.',
      'Do we need the planning at all, if simple signs are as fast?',
    ],
    `THE FILM (3 min)
Orange robots stand still for ever. In the first hall look at the crossing near the packing tables: robots with boxes want to go in, robots without boxes want to go out.

This is ONE start of 200, chosen because its three results are close to the averages. The next slide shows all 200.

Ask before you go on: "Would you sell the hall with one-way streets to a customer after this film? What would you test first?"`,
  );
  await fig(s, G + 'E1_part2_topic4_halls.gif', 'Animation: three halls side by side. Two-way traffic stands still after 33 steps with 4 of 40 boxes; one-way streets finish after 161 steps; booked cells finish after 162 steps', {
    key: 'Signs or plan: here they need the same time. One film is not a proof.',
    src: 'Own simulation with the program of the exercise. One typical start',
  });

  s = D.slide(
    'Title only',
    'One film is not a proof: 200 starts',
    null,
    `200 STARTS (4 min)
200 random lists with forty orders, ten robots. In brackets the range of 90% of the starts.

TWO-WAY: all 200 halls stop. Middle value: they stop at step 32 (20 to 70) with 4 boxes.
ONE-WAY: all 200 finish, on average after 162 steps (149 to 175).
ONE-WAY WITH A GAP: 175 of 200 finish, after 160 steps (148 to 174). 25 of 200 stop for ever, with 25 boxes on average when it happens. In 1,000 other lists it was 103.
BOOKED: all 200 finish, after 162 steps (152 to 171).
BOOKED AND ONE-WAY: all 200 finish, after 161 steps (148 to 173).

THE GAP is a real mistake. The first signs of our exercise had it, and we saw it only because we asked why some halls stop. In every aisle two neighbouring cells allow both directions. There two robots can still meet head to head. The rest of the signs is right. Experiment 8 of the exercise has these old signs. Do not tell now where the gap is: it is just above the middle road.

WHY DO COMPLETE SIGNS WORK? Three things together.
1 Tables: while its table is in use, a robot stays out of the cell in front of it. So the robot at the table can always leave. Without this rule 0 of 200 halls finish, although all signs are right.
2 Places at the shelves and parking places: each one belongs to one robot at a time. Nobody waits for them.
3 Roads: every road has one direction. So robots can wait for ever only in a ring, in which each one wants the cell of the next one. The shortest ring in this hall has 16 cells. Ten robots cannot fill it.
This is a proof for this hall, not only a test. With 24 robots it can happen: 10 of 1,000 halls stopped, each time with 16 robots in a shortest ring. But a full ring does not always stop: if one of its robots wants to leave the ring and can, the others get free.

WHY DOES BOOKING NEVER JAM HERE? Because a robot starts only if its whole trip is booked, and all places lie beside the road (the slide "What helps").

WHAT DOES BOOKING GIVE THAT SIGNS DO NOT? Roads with two directions, so shorter trips. And before the start one knows that the trip works, and when the box arrives.

THE ANSWER TO THE GUESS OF THE OPENING: ten robots need 162 steps instead of 1,155. That is 7 times faster, not 10 times. The rest is waiting, driving around others, and the end, when the last boxes are few and most robots have nothing to do.

FOR ENGINEERS: a hall that jams on one of eight mornings cannot be used. You see it only if you test many times (E4). And then you look for the reason.`,
  );
  {
    const f = (k) => `${T[k].finished} of 200`;
    D.table(
      s,
      [
        ['Traffic rule', 'Halls that finish', 'Steps for forty boxes', 'What happens'],
        ['**Two-way traffic**', `[[a|${f('ten blind')}]]`, '–', 'stops after about 32 steps'],
        ['**One-way streets**', `[[k|${f('ten oneway')}]]`, String(n0(T['ten oneway'].t)), 'no hall stops'],
        ['**One-way, with a gap**', `[[a|${f('ten gap')}]]`, String(n0(T['ten gap'].t)), '25 halls stop for ever'],
        ['**Booked cells**', `[[k|${f('ten booked')}]]`, String(n0(T['ten booked'].t)), 'no hall stops'],
        ['**Booked and one-way**', `[[k|${f('ten both')}]]`, String(n0(T['ten both'].t)), 'no hall stops'],
      ],
      { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 2.5, 2.83, 3.8], fs: 18, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6] },
    );
  }
  big(s, 0.6, 5.1, 5.95, '1,155 → 162 steps', 'one robot, and ten robots with booked cells: 7 times faster', X.S, 1.3);
  big(s, 6.78, 5.1, 5.95, 'A small gap in the signs', 'In each aisle two cells allow both directions. One test would probably not show it', X.A, 1.3);
  src(s, 'Own simulation, ten robots, 200 random lists of forty orders', 0.6, 6.55);

  s = D.slide(
    'Text left',
    'More robots, more boxes?',
    [
      'Now new orders arrive all the time. We count the boxes in 600 steps.',
      '**Booked, two directions:** best with up to 4 robots, because the ways are short. After 20 robots there is hardly any gain.',
      '**Complete signs** bring more in a full hall. Signs **and** bookings bring the most.',
      '**Signs with a gap:** with 24 robots 93 of 100 halls stop.',
    ],
    `THE CURVE (3 min)
The program of the exercise, always twelve open orders, 600 steps, 100 random lists for each point.

BOXES WITH 1, 8, 16, 24 ROBOTS
Booked, two directions: 23, 144, 227, 248. No hall stopped.
Complete signs: 21, 150, 247, 260. One hall of 100 stopped with 22 robots. In a longer test with 1,000 lists none stopped with 8, 16 or 20 robots, and 10 stopped with 24: sixteen robots in a ring, and each one wanted the cell of the next one.
Complete signs and booked: 21, 150, 258, 275. No hall stopped.
Signs with a gap (the old signs of experiment 8): 21, 135, 115, 64. Stopped halls: 0, 19, 75 and 93 of 100. In 1,000 other lists: 32% with 8 robots, 77% with 16, 94% with 24. Such a share needs many tests: in blocks of 100 lists we counted between 19 and 42 stopped halls for the same setting.

FEW ROBOTS: signs cost way. One robot delivers 23 boxes without signs and 21 with signs.
MANY ROBOTS: with two directions the robots drive around each other. Booked: 22 cells for each box with one robot, 42 with 24 robots. With complete signs and booking only 31. The cells for each box are a second measure for a fleet: they cost energy and tyres. (All cells that the fleet drove, divided by the boxes that arrived.)

WHERE IS THE LIMIT? One narrow road leads along the five packing tables. More robots do not make it wider. We tested a second road behind the tables (booked, two directions): 16 robots bring 271 boxes instead of 226, and 24 bring 339 instead of 248. So 16 robots with a second road bring more than 24 without it. This is why warehouses are simulated before they are built.

PART 1 had the same result for exploring an office: twice as many robots are not twice as fast.`,
  );
  {
    const N = [1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24],
      v = (k) => N.map((n) => +M[k + n].boxes[0].toFixed(1));
    lines(s, N, [['Complete signs and booked', v('fullboth'), 's'], ['Complete signs', v('fullsigns'), 'p'], ['Booked', v('booked'), 't'], ['Signs with a gap', v('oneway'), 'a']], 5.7, 1.35, 7.03, 4.2, {
      title: 'Boxes delivered in 600 steps', xt: 'Robots in the hall', xu: 4, x0: 0, x1: 24, xf: '0', lo: 0, hi: 300, unit: 50,
      alt: 'Line chart: boxes against robots. Complete signs with booking rise to 275 boxes with 24 robots, complete signs to 260, booked cells to 248. Signs with a gap reach 143 with 10 robots and fall to 64 with 24',
    });
    D.txt(s, 'signs with a gap', { x: 10.35, y: 2.75, w: 1.9, h: 0.34, fontSize: 14, bold: true, color: X.A });
  }
  key(s, 'One narrow road leads along the packing tables. With a second one, 16 robots bring 271 boxes instead of 226.', 5.7, 5.62, 7.03, 0.88, { fs: 17 });
  src(s, 'Own simulation, average of 100 random lists for each point', 5.7, 6.55, 7.03);

  //   animation E1_part2_slide22_topic4_late.gif made by E1/E1_part2_animations_traffic_and_lifting.py, part "late"
  s = D.slide(
    'Text left',
    'The plan is perfect, the floor is not',
    [
      'A person steps in front of robot A. A stops for two steps.',
      'Left: the plan says **when**. B crosses at step 5, as planned. But A is late and still there.',
      'Right: the plan says **in which order**. B crosses after A. If A is late, B waits.',
      'So a plan with exact times needs more: every robot must learn that another one is late.',
    ],
    `LATE ROBOTS (3 min)
In the plan A is at the crossing at step 3 and B at step 5: two steps of distance. A stands still for two steps. Now both are at the crossing at step 5.

WHY ARE ROBOTS LATE? A person in the way, a slippery floor, a heavy load, a slow lift, a message that comes late.

The brake of B would stop it in reality, if it sees A (E3). But then B is late, too, and the plan is wrong for the next robots. A late plan can end in a jam, also without a crash.

THREE IDEAS
1 Plan again when a robot is late. This needs a fast planner.
2 Leave free steps between two robots. This costs space, and a long delay is still too long.
3 Keep the order at every crossing: B comes after A, whatever the time is. This is the right side of the picture. The next slide measures it.

EVERYDAY LIFE: "I arrive at 12:05" and "I come after you". The second sentence is still true when you are late.`,
  );
  await fig(s, G + 'E1_part2_slide22_topic4_late.gif', 'Animation: robot A is held up for two steps. On the left robot B drives by the clock and hits A at the crossing. On the right B waits until A has passed', {
    key: '“B at step 5” is wrong after one delay. “B after A” stays right.',
    src: `Idea: ${cites('honig2019')}. Own simulation`,
  });

  s = D.slide(
    'Text left',
    'Keep the order, forget the clock',
    [
      'We took the plans of our 200 halls and held robots up at random, five steps each time.',
      'By the **clock**, a chance of 0.1% per robot and step is enough: in 151 of 200 halls two robots meet.',
      'By the **order**, no robots meet. The work takes 166 steps instead of 162.',
      'This needs good timing: one robot enters while the other one leaves. With the message “I have left” it takes 192 steps, also without delays.',
    ],
    `MEASURED (3 min)
The booked plans of ten robots and forty boxes, 200 lists. In every step each robot is held up with a small probability and then stands for five steps.

THE CHANCE is for each robot and each step. By the order this gives 0, 1.7, 8.7 and 18.0 stops in a hall on average.
BY THE CLOCK, two robots meet (same cell, or change of places) in 0, 151, 200 and 200 of 200 halls. We stop the test there, on average at step 64 with 0.1%.
BY THE ORDER: 0 in all tests. Steps until the last box is unloaded: 162, 166, 180, 193.

HOW THE ORDER WORKS: at every cell there is a list, for example "first 7, then 2, then 5". Robot 2 comes after robot 7. The times of the plan are thrown away, the lists stay.

TWO VERSIONS
Together (the table): a robot enters a cell in the same step in which the other one leaves it. The robots must move at the same moment, as the carriages of a train do. A message "I have left" is not enough for this, because it comes after the move.
One after the other: a robot enters only after the message that the cell IS empty. This is easier to build. The hall needs 192 steps without any delay, 19% more, and 196, 209 and 220 steps with the three chances of a stop. No robots met here either. E1.G16 shows both.

OUR TEST KNOWS NO LOST MESSAGES. In reality the message "I have left" can be late or lost (C1). Then the next robot waits: it costs time, but the order stays right. The brake for people is still a separate thing (E3).

In the drawing robots "meet" means: the plan has failed. Real robots with a safety scanner would stop first.`,
  );
  {
    const K = ['late 0', 'late 0.001', 'late 0.005', 'late 0.01'];
    D.table(
      s,
      [
        ['Chance of a stop', 'By the clock: halls in which robots meet', 'By the order: steps until the end'],
        ...K.map((k, i) => [['0', '0.1%', '0.5%', '1%'][i], P[k].clock_hits ? `[[a|${P[k].clock_hits} of 200]]` : '0 of 200', `[[k|${n0(P[k].order[0])}]]`]),
      ],
      { x: 5.7, y: 1.35, w: 7.03, colW: [1.5, 2.9, 2.63], fs: 19, rowH: [0.8, 0.62, 0.62, 0.62, 0.62] },
    );
  }
  key(s, 'By the order, robots met in **0 of 800** tests. The plan stays valid.', 5.7, 4.95, 7.03, 0.95, { fs: 19 });
  src(s, `Method: ${cites('honig2019')}. Own simulation, 200 halls in each line`, 5.7, 6.55, 7.03);
  D.deeper(s, 'E1.G16', 'Plans that survive delays');

  //   animation E1_part2_topic4_manners.gif made by E1/E1_part2_animations_halls.py, part "manners"
  s = D.slide(
    'Text left',
    'Without a long plan: a right of way',
    [
      'Another idea plans only **one step**. Each robot has a rank. Whoever has been on the way longest comes first.',
      'A has the highest rank and wants to go through the aisle. B is in the way, so A passes its rank on to B, and B must make room.',
      'C stands behind B. So B passes the rank on to C.',
      'After A has gone, B and C drive to their goals.',
    ],
    `PRIORITY INHERITANCE (4 min)
The method is called PIBT, priority inheritance with backtracking (Okumura and others, 2019 and 2022).

IN EACH STEP the robots choose in the order of their rank. A robot takes the neighbouring cell that is nearest to its goal. If another robot is there, that one chooses next, with the borrowed rank, and it may not go to the place from which the push came. If it cannot make room, it says so, and the first robot takes its second best cell. This way back is the "backtracking".

THE RANK grows with every step on the way and falls to the lowest value when the goal is reached. So a robot that has arrived is behind all robots that are still on the way. Whoever is still on the way arrives, or moves up until it is the most important one. Then it arrives, too.

HOW FAST? One step for 16 robots takes less than 0.02 milliseconds in our simple Python program. A step in the hall takes a second.

THE GUARANTEE: if every road belongs to a ring, every robot reaches its goal sooner or later. In a dead end it can fail, because the pushed robot has no place to go. Details and our measurements: E1.G14.

EVERYDAY LIFE: an ambulance in a narrow street. The car in front of it has to move, and it gets the right to push the next one.`,
  );
  await fig(s, G + 'E1_part2_topic4_manners.gif', 'Animation: robot A drives through a narrow aisle and pushes robots B and C back, until they can leave it. Then B and C drive to their goals over other roads', {
    key: 'A plan for one step is enough if ranks can be passed on.',
    src: `Method: ${cites('okumura2022')}. Own simulation`,
  });
  D.deeper(s, 'E1.G14', 'Push and make room');

  s = D.slide(
    'Title only',
    'Which way of passing for which hall?',
    null,
    `COMPARISON (2 min)
SIGNS ONLY: cheap, no radio needed, and a late robot does not break any plan. With complete signs our hall cannot stop with fewer than 16 robots, because the shortest ring has 16 cells (and because of the rule for the tables, see the slide with the 200 starts). With 24 robots 10 of 1,000 halls stopped. One gap, and 25 of 200 halls stopped with ten robots. And signs need a second road for the other direction.
BOOKED CELLS: one computer with the table of all bookings. In a hall with places beside the road a plan is always found.
BEST PLAN: conflict-based search. It is the measure for the others. In our hall the simple program became too slow from about eight robots on.
RIGHT OF WAY: a new decision in every step. It reacts to delays by itself, because it does not look far ahead. The ways are longer, and dead ends are a problem.

IN PRACTICE these ideas are mixed: one-way streets AND bookings; a plan for the next ten seconds, calculated again every second; an order at the crossings.

Ask: "Which one would you use in a hospital corridor with people?" People do not book cells. There one uses few robots, wide corridors, reservations only for the narrow places such as doors and lifts, and a robot that can wait.`,
  );
  D.table(
    s,
    [
      ['Method', 'Looks ahead', 'Good for', 'Weak point'],
      ['**Signs only**', 'not at all', 'few robots, roads in rings', 'a gap or a full ring can stop the hall'],
      ['**Booked cells**', 'the whole trip', 'known halls with places beside the road', 'later robots make detours, delays'],
      ['**Best plan**', 'the whole trip of all', 'small teams, comparison', 'too slow with many conflicts'],
      ['**Right of way**', 'one step', 'very many robots, delays', 'dead ends, longer ways'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 2.7, 3.9, 3.33], fs: 18.5, rowH: [0.5, 0.8, 0.8, 0.8, 0.8] },
  );
  key(s, 'Real systems mix them: one-way streets, bookings for the next seconds, and a fixed order at every crossing.', 0.6, 5.35, 12.13, 0.95, { fs: 19 });

  s = D.slide(
    'Text left',
    'What is possible in December 2026',
    [
      'In simulation, programs plan for **thousands** of robots. They look only a short time ahead, and plan again and again.',
      'A real hall has late robots, people and doors.',
      'What companies say about their own halls was not checked by others.',
    ],
    `STATE OF RESEARCH, December 2026 (3 min)
1,000 ROBOTS (Li and others, 2021): the robots get new goals all the time. The program plans some steps ahead without conflicts, the robots drive a few of them, and it plans again. Simulated warehouse maps, up to 1,000 robots.
10,000 ROBOTS (Arita and Okumura, 2026): each step is calculated in less than a second in a simulated warehouse with 10,000 robots. About 30% more goals than PIBT.
COMPANIES: Amazon says (30 June 2025) that it has one million robots, and that a model called DeepFleet shortens the travel time of its fleet by 10%. A statement of the company. DeepFleet is a group of neural networks that predict the traffic (paper by Agaskar and others, 2025).
COMPETITION: the League of Robot Runners. In its 2026 edition the robots are late at random, so that the plans have to survive this.

WHERE TO TRY IT: the maps of movingai.com are used to compare the methods. The best known benchmark problems are open to everybody.

OPEN QUESTIONS: robots of different size and speed, people in the same aisles, delays, and who gives the jobs so that jams do not appear in the first place.`,
  );
  rows(
    s,
    [
      ['1,000 robots', `new goals all the time. Simulation, 2021`, X.S],
      ['10,000 robots', `every step in less than one second. Simulation, 2026`, X.S],
      ['10% less time', `for the trips, with a learned model of the traffic, says Amazon, June 2025`, X.T],
      ['Late robots', `since 2026 part of a public competition`, X.A],
    ],
    5.7, 1.35, 7.03, 0.92, 0.12, 2.15, { f1: 19, f2: 17 },
  );
  key(s, 'Ask three things: how full was the map, were robots late, and who measured it?', 5.7, 5.6, 7.03, 0.8);
  src(s, cites('li2021', 'arita2026', 'amazon2025', 'agaskar2025', 'robotrunners2026'), 5.7, 6.55, 7.03);
};
