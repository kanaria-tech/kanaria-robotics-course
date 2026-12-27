// E8.4 "Why does it not do what I programmed?"
module.exports = async (H, L) => {
  const { D, X, A, G, md, W, opener } = H;
  let s;
  D.section('Why does it not do what I programmed?', 'E8.4');
  s = opener('E8.4', 'Why does it not do what I programmed?', ['Every first robot has faults. We learn which measurement comes first, how a wheel is calibrated with a string, and how the numbers go back into the simulator.'], 'About 41 minutes', `E8.4 (41 min)
The picture: a simulated Bookworm that should drive straight on. It turned left and now stands in front of the shelf.
E4.2 has the search by halving for long chains of parts. Here we look at the usual faults of a small robot.`);
  await D.fit(s, A + 'E8_topic4_opener.jpg', 7.3, 1.2, 5.4, 5.0, 'Bookworm stands at the left edge of the corridor in front of a bookshelf, beside the ramp');

  s = D.slide(
    'Text left',
    'Three robots, one symptom',
    ['Three groups built the same robot. All three should drive **straight on**. All three turn left.', 'Each robot has another fault.', 'What could it be? Write down three reasons before you turn the page.', 'And: which **one** test would you do first?'],
    `PREDICT FIRST (4 min)
Let the class collect reasons on the board. Good ones: a wheel is loose, a wheel is smaller, a motor is weaker, a counter does not count, a wheel is tight, the floor is not flat, a mistake in the program.
Then ask for the first test. Many will say: change the motor. Write it down, we come back to it.
The ways are from the simulator. A drives straight for 3 m and then turns. B turns slowly from the beginning. C turns at once.
The way already tells something. Ask the class what.`,
  );
  await H.fig(s, G + 'E8_topic4_left.gif', 'Three corridors from above. Robot A drives straight and turns left after 3 metres. Robot B turns left slowly from the beginning. Robot C turns left at once', {
    cap: 'Simulated. The dashed line is the way that they should drive.',
  });

  s = D.slide('Title only', 'Look, measure, then repair', null, `THE ORDER OF THE SEARCH (3 min)
The natural order is: repair something, look whether it helps. It feels fast.
The better order begins with the eyes, and it costs nothing: what exactly happens, since when, and what did we change last?
"What did we change last" finds many faults alone.
One change at a time: if you tighten a wheel and also change the program, and the robot then works, you do not know why. The fault can come back on the day of the demonstration.
The values of the healthy robot are on sheets 3 and 4. A measured value without a value to compare says little.`);
  [
    ['1', 'Look', 'What exactly happens? Since when? What did we change last?', X.S],
    ['2', 'Think', 'Which two or three reasons fit to this?', X.T],
    ['3', 'Measure', 'Which one test separates these reasons? Compare with the value of the healthy robot.', X.S],
    ['4', 'Repair', 'One change. Only one.', X.A],
    ['5', 'Try again', 'The same test. Then the whole run. Write it into the diary.', X.OK],
  ].forEach(([n, h, t, col], i) => {
    const y = 1.35 + i * 0.86;
    D.card(s, 0.6, y, 12.13, 0.76);
    D.dot(s, 0.8, y + 0.1, 0.56, col, n, { fs: 19 });
    D.txt(s, h, { x: 1.6, y, w: 2.2, h: 0.76, fontSize: 21, bold: true, valign: 'middle', color: col });
    D.txt(s, t, { x: 3.8, y, w: 8.7, h: 0.76, fontSize: 18.5, valign: 'middle' });
  });
  L.key(s, 'If you repair two things at once and it works, you do not know **why**. Then the fault comes back.', 5.75, 0.8);

  s = D.slide('Title only', 'What to measure first', null, `FROM THE SYMPTOM TO THE TEST (4 min)
Read one line aloud from left to right, then let the class do the next.
The minutes are the values of our exercise. They are guesses for a group that has its tools ready.
Robot A, B and C turn to one side: second line, so push it by hand.
The first line is the battery for a good reason. A weak battery or a bad plug can look like any other fault: a robot that is slow, that starts again, whose sensors tell nonsense. If you are not sure where to begin, begin there. It costs two minutes.
Sheet 5 has this tree as a table.`);
  await L.wide(s, A + 'E8_topic4_tree.png', 'Let the robot drive and look. It is dead or starts again: measure the battery at rest and on the ramp, 2 minutes. It turns to one side: push it 1 m and read both counters, 5 minutes. It stops too early or too late: put a box at 50 cm and read 100 values, 5 minutes. It is weak or one side is slow: wheels in the air at half power, 5 minutes', 1.3, 11.5);
  L.key(s, 'Not sure where to begin? Begin with the **battery**. It takes two minutes.', 6.15, 0.55, 17);

  s = D.slide(
    'Text left',
    'One push separates three faults',
    [
      'Switch the motor driver off. Push the robot **one metre** along a ruler, straight. Both counters should say 100 cm.',
      '**A** says 2.8 and 100.0: the left wheel turns, but its shaft almost does not. The wheel is **loose**.',
      '**B** says 102.1 and 100.0: the left wheel turns more often for the same way. It is **smaller**.',
      '**C** says 100.0 and 78.1: the right counter **loses** about one count of five.',
    ],
    `ONE TEST, THREE ANSWERS (4 min)
This is a good test for a robot with two wheels, because the motors have no power and the program only counts. Wheels, shafts, gears and counters take part.
The three answers are sure only for the six faults of our exercise. A real robot has more: a counter that is disturbed only while the motor runs, or a wheel that slips only under load. The push test does not see these two.
A: the motor turns the shaft, but the shaft slips in the wheel. When it drives, the counter believes that the wheel turns. Pushed by hand, the counter sees almost nothing.
B: 2% smaller. A smaller wheel makes more turns for 1 m, so the program believes in a longer way: 100 / 0.98 = 102.0. The simulator says 102.1.
C: a bad plug. The program believes that the right wheel is slow and gives it more power, so the robot turns left.
Tight gears also show up here: they brake the wheel, and it slips on the floor (95.8 and 79.8 cm in the simulator).
Who said "change the motor" before? None of the three has a fault in the motor.`,
  );
  await H.fig(s, A + 'E8_topic4_push.jpg', 'The simulated robot beside a yellow ruler on the floor. It is pushed 1 metre along the ruler', {
    cap: 'Simulated, motor driver off',
    key: 'A good test uses only **a few** parts. If it fails, the fault is in one of them.',
    fs: 18,
  });

  s = D.slide(
    'Text left',
    'At rest the battery looks good',
    [
      'A fourth robot starts again and again at the ramp. The multimeter at the resting robot says **10.1 V**. Is the battery all right?',
      'Now it drives up the ramp, and the program stores the lowest voltage: **4.1 V**. A healthy robot stays at **11.0 V**.',
      'A bad plug lets a small current pass. A larger current loses much of the voltage there.',
    ],
    `MEASURE UNDER LOAD (3 min)
Both robots are simulated, whole task, lowest voltage of the drive. The healthy one loses less than 0.1 V.
The sick robot has a plug with a resistance of 20 ohm. At rest only the computer needs current, about 0.05 A, so only 1 V is lost.
How a real robot measures this: program 3 reads the battery voltage in each round, keeps the smallest value and prints it at the end. It looks once in 20 ms, so a shorter dip can be missed. Its limit of 9.9 V protects the battery. The 4.5 V of the simulator are another limit: there the computer starts again.
In the exercise the test "Battery" holds both wheels at full power: 10.7 V for the healthy robot, 1.8 V for the sick one. This is possible only in a simulator. NEVER hold the wheels of a real robot that has power: fingers are caught, and motor and driver can be damaged within seconds.
Warm plugs are a sign, too: a plug that gets warm has a resistance. Switch off before you touch it.`,
  );
  await H.fig(s, A + 'E8_topic4_plug.png', 'Four bars. Healthy robot: 11.1 V at rest, 11.0 V on the ramp. Robot with a bad plug: 10.1 V at rest, 4.1 V on the ramp', {
    cap: 'Simulated: robot 2 of the exercise, lowest voltage of the drive',
    key: 'A battery is measured **while it works**. Never hold a wheel that has power.',
  });

  s = D.slide('Title only', 'Is measuring not slower?', null, `THE PRICE OF GUESSING (3 min)
A calculation with the six faults of the exercise. One of them is in the robot, all six are equally likely.
Measuring: 3 minutes of driving, then 2 minutes for the battery or 5 for another test: 7.5 minutes on average. Then one repair of 20 minutes and one test drive: 30.5.
Changing parts: in any order, the right part is on average number 3.5. Each try costs 20 + 3 minutes: 83.5 in total.
The 20 minutes for one repair are our own guess. With 5 minutes it is 16 against 31, with 40 minutes 51 against 154. Measuring wins in all these cases.
And changing parts has a second price: each opened plug can become the next fault.`);
  H.big(s, 0.6, 1.5, 5.95, '31 minutes', 'Measure first: 3 minutes of looking, one or two tests, one repair, one test drive', X.S, 1.6);
  H.big(s, 6.78, 1.5, 5.95, '84 minutes', 'Change one part after the other until it works', X.A, 1.6);
  D.txt(s, ['- Six possible faults, each one equally likely. One repair takes 20 minutes, one test drive 3 minutes. These times are our own guess.', '- In the worst case, changing parts takes **141 minutes**, and the group has paid for five parts that were not broken.', '- If a repair takes only 5 minutes, measuring still wins: 16 against 31 minutes.'], { x: 0.6, y: 3.4, w: 12.1, h: 2.1, fontSize: 19, paraSpaceAfter: 8 });
  L.key(s, 'Measuring feels slow, because nothing gets repaired. On average it was more than **twice as fast**.', 5.75, 0.8);
  H.src(s, 'Own calculation with the six faults of the exercise');

  s = D.slide('Title only', 'Usual faults of first robots', null, `A LIST TO COME BACK TO (3 min)
Do not read the table aloud. Let the class cover the right column and guess.
The list comes from the neighbours of this lecture (E4.2, A3.5, B1.2) and from the exercise. We have no statistics about which fault is the most frequent one, so the order says nothing.
Line 4: the reflected light of the sun or a lamp. A tape sensor that worked in the evening may fail at noon.
Line 6: this is a small program that waits for something, for example for an echo. See E8.G4.
Keep the table with sheet 5, the fault diary.`);
  L.table(
    s,
    [
      ['What you see', 'Often the reason', 'What you measure'],
      ['Starts again when it drives off', 'Dip of the battery voltage, bad plug', 'Lowest voltage while it starts'],
      ['Drives a slow curve', 'Wheels are not equal', 'Push, or the string'],
      ['Counter jumps when the motor runs', 'Noise in the counter wire', 'Turn the wheel by hand, motor off'],
      ['Works in the evening, not at noon', 'Sunlight on the tape sensor', 'Readings on tape and floor, both times'],
      ['Works with the cable, not without it', 'No common minus, or the cable gave the power', 'Voltage at the computer'],
      ['Sometimes reacts late', 'The program waits for something', 'Longest time of one round'],
    ],
    [4.1, 4.2, 3.83],
    { fs: 17, rowH: 0.7 },
  );

  s = D.slide(
    'Text left',
    'Half a per cent becomes half a metre',
    [
      'No two wheels are equal. If the left one is **0.5%** smaller, that is 0.4 mm of 80 mm. Nobody can see it.',
      'After 2 m the robot is 6 cm beside its line. After 6 m it is **50 cm** beside it.',
      'The error grows with the **square** of the distance: three times the distance, nine times the error.',
    ],
    `SMALL ERROR, LONG WAY (3 min)
Distance between the wheels: 18 cm. Side error = share × distance² / (2 × 0.18 m between the wheels): 0.005 × 36 / 0.36 = 0.50 m. After 2 m: 5.6 cm.
This is why version 1, 2 m, works without a tape and without calibration: 60 of 60 robots in our simulation.
In the exercise the wheels of the random robots differ from the data sheet by some tenths of a per cent (spread 0.4%, our assumption).
B1.2 explains odometry, B1.G5 the errors of the whole family.
QUESTION: "Which two ways are there against this?" Look at the world (the tape), or make the numbers better (the next slide).`,
  );
  await H.fig(s, A + 'E8_topic4_drift.png', 'Chart: distance to the side over the way, for wheels that differ by 0.2, 0.5, 1 and 2 per cent. At 0.5 per cent it is 50 cm after 6 m', {
    src: 'Own calculation, 18 cm between the wheels',
  });
  D.deeper(s, 'E8.G3', 'Calibrating the wheels');

  s = D.slide(
    'Text left',
    'Calibrate it with a string',
    [
      'Let the robot drive **3 m** as straight as it believes. Mark three places on the floor: start, middle, end.',
      'Hold a string from start to end. Measure how far the **middle mark** is from the string.',
      '31 mm means: the wheels differ by 0.5%.',
      'It turned to the **left**? Then the left wheel is the smaller one. Tell the program: left wheel = 1 − 0.005 = **0.995**. Drive again.',
    ],
    `THE STRING (4 min)
To calibrate means: measure the error of your own robot and put a number against it into the program.
Why the middle and not the end? Nobody can put the robot down exactly straight. A wrong direction at the start moves the middle and the end mark together with the string, so the distance s does not change. Only the curve is left.
Example: 8 × 0.18 m × 0.031 m / (3 m)² = 0.00496, about 0.5%.
In our calculation with 4,000 random robots, 39% stayed inside of 30 cm after 6 m without calibration. With one string test it was 3,997 of 4,000. E8.G3 compares four methods, also the square of B1.2.
Which wheel is the smaller one? The robot turns to the side of the smaller wheel. Left and right are always seen in the direction of driving.
The program needs a number close to 1, not 0.005: 1 means "as large as in the data sheet", 0.995 means "half a per cent smaller". If the right wheel is the smaller one, the right wheel gets 0.995.
Do it three times and take the middle value.`,
  );
  await H.fig(s, A + 'E8_topic4_string.png', 'Seen from above. The robot drives from the left to the right and turns to its left: its way is a curve from the start over the middle mark to the end. A string goes straight from start to end. s is the distance of the middle mark from the string, L is 3 m', {});
  H.formula(s, 'E8_eq_string', '**e** difference of the wheels, **b** distance between them (0.18 m), **s** middle mark to string, **L** length', 5.7, 5.05, 7.03, 1.35, { fs: 26, split: 2.4, size: 17 });
  D.deeper(s, 'E8.G3', 'Calibrating the wheels');

  s = D.slide('Title only', 'A number, or a screwdriver?', null, `WHAT CAN THE PROGRAM REPAIR? (3 min)
QUESTION first: "Which faults of the exercise can we repair with a number in the program?" Then show the table.
The rule: a number repairs an error that is always the same. It does not repair an error that comes and goes.
In the simulator the number 0.98 for the left wheel brought robot B to the table, less than 1 cm beside the line. With 0.975 or 0.985 it was too far to the side before it reached the line.
The dangerous case is the third column of the first line: you find a number that hides a loose wheel. It works today and fails tomorrow.
So first look for the mechanical reason, then calibrate.`);
  L.table(
    s,
    [
      ['The fault', 'With a number?', 'Why'],
      ['The left wheel is 2% smaller', '**Yes**: left wheel 0.98', 'The error is always the same'],
      ['The sensor always says 2 cm too much', '**Yes**: minus 2 cm', 'Always the same'],
      ['A wheel is loose on its shaft', 'No, tighten it', 'The error is different each time'],
      ['A plug is bad', 'No, a new plug', 'It comes and goes'],
      ['Gears are too tight', 'No, find the reason', 'It costs current and gets hot'],
    ],
    [4.7, 3.6, 3.83],
    { fs: 18, rowH: 0.66 },
  );
  L.key(s, 'A number repairs an error that is **always the same**. Everything else needs a hand.', 5.65, 0.8);

  s = D.slide(
    'Text left',
    'Give your numbers back to the simulator',
    [
      'The simulator still drives the robot of the data sheets. Now you have a real one. **Measure it and correct the simulator.**',
      'We asked 400 random robots: how fast can you climb the ramp? With data sheets alone, the answer was **26%** wrong on average.',
      'Three measurements bring it down to 8%: the friction of **both** motors, the weight, the battery voltage.',
    ],
    `BACK INTO THE SIMULATOR (3 min)
What to measure, and how:
Friction of the gears: the current of EACH motor with its wheel in the air, at a known voltage. These are two numbers. With a power meter in the battery wire: one motor at full power in the air, and how much more current than without it.
If you measure only one motor and use its number for both, the error is 11% and not 8%.
Weight: kitchen scale.
Battery voltage: multimeter, directly before the run.
Rolling: pull the robot with a small spring scale, motors not connected.
The "real" robots here are random robots of our own model, and we gave the exact numbers to the simulator. So this is a calculation, not a measurement: real measuring errors come in addition. It shows which number is worth the work first. For another robot the order can be different.
C2.3 has the general method. In the exercise the numbers go into the file parts.py.`,
  );
  await H.fig(s, A + 'E8_topic4_back.png', 'Bars: average error of the predicted speed on the ramp. Only data sheets 26 per cent; with measured friction of both gears 16; with weight 13; with battery voltage 8; with rolling on the floor 4', {
    cap: 'Average error of the predicted speed on the ramp',
    key: 'A simulator with **your** numbers answers questions about **your** robot.',
    src: 'Own calculation, 400 random robots',
    fs: 17,
  });
  D.deeper(s, 'E8.G8', 'Which numbers to measure');

  s = D.slide('Title only', 'The fault diary', null, `THE DIARY (3 min)
Four columns, one line for each fault. It takes two minutes, directly after the repair, not in the evening.
The diary pays three times. First, when the same fault comes back. Second, on the day of the demonstration. Third, when somebody else builds the robot (E8.6).
The three lines are from the simulator.
RULE for the group: a repair without a line in the diary does not count as finished.
Sheet 5 is this table.`);
  L.table(
    s,
    [
      ['What we saw', 'What we measured', 'The reason', 'What we changed'],
      ['Turns left, stops in front of the shelf after 2.8 m', 'Pushed 1 m: left 102.1 cm, right 100.0 cm', 'Left wheel 2% smaller', 'Left wheel 0.98 in the program'],
      ['Starts again at the ramp', '10.1 V at rest, 4.1 V on the ramp', 'Bad plug at the battery', 'New plug, and we pull at it before each run'],
      ['Stops 80 cm too early', 'Box at 50 cm: 41 of 106 readings useless', 'Bad plug at the sensor', 'New plug, cable tied to the frame'],
    ],
    [3.1, 3.4, 2.6, 3.03],
    { fs: 17, rowH: 0.95 },
  );
  L.key(s, 'Two minutes for each fault. Write it **directly** after the repair.', 5.55, 0.8);
};
