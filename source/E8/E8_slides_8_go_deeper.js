// E8: Go deeper, E8.G1 to E8.G10
module.exports = async (H, L) => {
  const { D, X, A, G, W } = H;
  let s;
  D.section('Go deeper', '');
  D.deepOpener(
    [
      ['E8.G1', 'Motor and gear with reserves', 'Torque, turns, and a rule that was tested on 48 lists'],
      ['E8.G2', 'Battery and voltage dip', 'How much power arrives, and the internal resistance from two readings'],
      ['E8.G3', 'Calibrating the wheels', 'Where the string formula comes from, and four methods compared'],
      ['E8.G4', 'Timing on a small computer', 'What waiting for an echo does to the speed'],
      ['E8.G5', 'Noise and earth in the wiring', 'One shared wire, and counts that are not there'],
      ['E8.G6', 'Printed parts that fit', 'Tolerances in a row, holes, and a test piece'],
      ['E8.G7', 'Planning tests', 'How many good runs prove what'],
      ['E8.G8', 'From the simulator to the robot', 'Which numbers to measure, and in which order'],
      ['E8.G9', 'Open hardware and licences', 'What “open” means, and the three kinds of CERN-OHL'],
      ['E8.G10', 'Planning weeks with chance', 'The model behind the 89% and the 58%'],
    ],
    `GO DEEPER
From here on the slides are for readers who want the calculations. In class, show at most one item: E8.G3 for groups that build, E8.G1 for groups that choose parts at the moment.`,
  );

  // ───────── G1
  s = D.deep('E8.G1', 'Title only', 'From the ramp to torque and turns', null, `TORQUE AND TURNS
m = 2.07 kg, g = 9.81 m/s², α = 4.99° (10 cm on 1.15 m), c_r = 0.02 (rolling on a hard floor, our assumption).
sin α = 0.0870, plus 0.02: 0.107. F = 2.07 × 9.81 × 0.107 = 2.17 N.
M = 2.17 / 2 × 0.04 = 0.0434 N m for each wheel.
n = 60 × 0.35 / (π × 0.080) = 83.6 rpm.
Left out here: the torque that speeds the robot up. With a soft start of 1 s the acceleration is 0.35 m/s², this needs 2.07 × 0.35 = 0.72 N, one third of the force on the ramp. On the flat floor it is no problem. A robot that starts ON the ramp needs both.
Units in data sheets: 1 kg cm = 98.1 mNm. 1 oz in = 7.06 mNm.`);
  L.get(s, 'You get the two numbers that a motor must have, for each wheel.');
  H.formula(s, 'E8_eq_force', '**F** force of both wheels together, **m** mass 2.07 kg, **g** 9.81 m/s², **α** slope 5°, **c** rolling 0.02', 0.6, 1.75, 12.13, 1.2, { fs: 26, split: 5.2, size: 17 });
  H.formula(s, 'E8_eq_one', '**M** torque of one wheel, **d** diameter 0.080 m, **n** turns per minute, **v** speed 0.35 m/s', 0.6, 3.1, 12.13, 1.3, { fs: 24, split: 6.0, size: 17 });
  L.table(
    s,
    [
      ['Wheel', 'Torque for each wheel', 'Turns for 0.35 m/s'],
      ['65 mm', '35 mNm', '103 rpm'],
      ['80 mm', '43 mNm', '84 rpm'],
      ['120 mm', '65 mNm', '56 rpm'],
    ],
    [4.0, 4.1, 4.03],
    { y: 4.6, fs: 17, rowH: 0.46 },
  );
  s = D.deep('E8.G1', 'Text left', 'The line of a motor', ['The torque of a motor falls in a straight line with its turns. Both ends of the line move with the voltage.', 'At **11.1 V** (our battery) the ramp lies below the line: the motor can do it. With **7.4 V** it lies above. The robot still climbs, but slower than 0.35 m/s.', 'Below the line means: share of the torque + share of the turns is **less than 100%**. Our rule wants 85%, because real robots are heavier and real batteries weaker.'], `THE MOTOR LINE
The line comes from the two equations of a DC motor in A4.1. The ends: turns without load n0 (126 rpm at 12 V) and stall torque (410 mNm at 12 V). Both are almost proportional to the voltage.
At 11.1 V: 117 rpm and 379 mNm in this picture. The budget in the exercise says 364 mNm: it also takes off the voltage dip of the battery (0.37 V) and the friction in the gears.
The line in one formula: M / M_held + n / n0 = 1. All working points of the motor at full power fulfil it. With less power the motor works below the line.
A rule with two separate reserves, for example twice the torque and 1.5 times the turns, is not safe: a motor that has exactly these reserves gets 50% + 67% = 117%, and lies above its line.
In the simulation 54 of 60 robots with the pack of 7.4 V arrived when the program asked for 0.35 m/s. A robot as on paper really drives about 0.26 m/s on the ramp. When it asked for 0.25 m/s, 60 of 60 arrived.
The reason: our program steers with small differences around 0.35 m/s, for example 0.38 and 0.32 m/s. Both are more than the motors can do on the ramp, so both wheels turn at their limit and nothing changes. The robot can still turn, but only when the program makes the inner wheel slower than the limit: 0.258 and 0.204 m/s give (0.258 − 0.204) / 0.18 = 0.30 rad/s. Ours does this only for large errors.
So the cheapest repair for "too weak" is often: drive slower.`);
  await H.fig(s, A + 'E8_G1_motor.png', 'Chart: turns over torque of the middle motor at 12, 11.1 and 7.4 V. The point for the ramp, 43 mNm at 84 rpm, lies below the first two lines and above the third', { key: 'A wheel at its limit cannot get faster. Then the robot steers only by **slowing** the other wheel. So leave reserve in the turns.', fs: 17 });
  s = D.deep('E8.G1', 'Title only', 'A rule, tested on 48 lists', null, `THE RULE
48 lists: 4 motors × 3 wheels × 4 batteries, always with the small computer and without the tape.
A list is "strong" when at least 19 of 20 random robots can drive up the ramp with 0.35 m/s. 19 of the 48 are strong. This is a short calculation with the motor and the battery only, without steering and without the protection board. "Strong" does not mean that the list can be built: some of these motors do not allow the voltage of the battery.
The table counts how many lists the rule judges correctly. It is experiment 9 of the exercise.
The 85% were chosen with these 48 lists, so we tested the rule again with 200 other random robots for each list: 41 of 48, with 0.35 m/s and also with 0.25 m/s. The 48 lists were the same. For other shops it is a proposal, not a law.
The wrong ones that are left: 4 weak lists that the rule calls strong. Three of them have the fast motor and the four small cells: the rule does not know the internal resistance. So look at the voltage dip in addition. And one strong list that it calls weak (87%).
Twice the torque AND 1.5 times the turns, a rule that you find in many places, is right for 41.
For long work also look at heat. One maker recommends at most a quarter of the stall current as a general rule, and gives a largest torque for long work for each motor.`);
  L.get(s, 'You get a rule for the first choice, and you see how good it is.');
  H.formula(s, 'E8_eq_pick', '**M**, **n** needed. **M held**, **n₀** the two ends of the line at your voltage **U**', 0.6, 1.7, 12.13, 1.25, { fs: 21, split: 8.6, size: 16.5 });
  L.table(
    s,
    [
      ['Rule', 'Right for', 'Weak lists called strong', 'Strong lists called weak'],
      ['Enough torque', '19 of 48', '29', '0'],
      ['Twice the torque', '22 of 48', '25', '1'],
      ['Enough torque and enough turns', '35 of 48', '13', '0'],
      ['Both shares together below 100%', '37 of 48', '11', '0'],
      ['**Both shares together below 85%**', '**43 of 48**', '4', '1'],
      ['Both shares together below 70%', '39 of 48', '3', '6'],
    ],
    [5.0, 1.9, 2.7, 2.53],
    { y: 3.1, fs: 17, rowH: 0.47 },
  );
  H.src(s, 'Strong: 19 of 20 random robots reach 0.35 m/s on the ramp. Own calculation, without steering and protection board. Heat: ' + H.cites('pololu_25d'));

  // ───────── G2
  s = D.deep('E8.G2', 'Title only', 'How much current for a given power?', null, `POWER BALANCE
A converter, or a motor whose speed is held by a program, takes a fixed POWER, not a fixed current: if the voltage falls, they take more current, and the voltage falls further.
This holds only as long as the converter and the motor program have enough voltage to work with. When the motor already gets full power, the current falls with the voltage again.
The quadratic equation R I² − U0 I + P = 0 has two solutions. The formula shows the smaller current, with the higher voltage: this is the normal one. At the other one the battery loses more power than it gives.
There is no solution when P is larger than U0² / (4R). Then the voltage breaks down.
Four cells: 36 / 4.4 = 8.2 W. But our computer already starts again at 4.5 V, and there only 6.1 W arrive.
Pack 7.4 V, 0.15 Ω: 91 W. Pack 11.1 V, 0.20 Ω: 154 W. These are numbers of the formula. The protection board switches off at 5 A, far before.
Bookworm with the middle motors needs 3.3 W on the ramp and 1.7 W on the flat floor, both with the computer.`);
  L.get(s, 'You get the current, and the largest power that a battery can give.');
  H.formula(s, 'E8_eq_balance', '**P** power that the robot needs, **U₀** voltage at rest, **R** internal resistance. (The smaller one of two solutions.)', 0.6, 1.75, 12.13, 1.4, { fs: 22, split: 8.6, size: 16 });
  H.formula(s, 'E8_eq_most', 'If P is larger than this, there is no solution: the voltage breaks down.', 0.6, 3.3, 12.13, 1.2, { fs: 24, split: 3.4, size: 18 });
  L.table(
    s,
    [
      ['Battery', 'U₀, R', 'Largest power (formula)', 'What stops it before'],
      ['Four small cells', '6.0 V, 1.10 Ω', '8.2 W', 'the computer, at 4.5 V and 6.1 W'],
      ['Pack 7.4 V', '7.4 V, 0.15 Ω', '91 W', 'the protection board, at 5 A'],
      ['Pack 11.1 V', '11.1 V, 0.20 Ω', '154 W', 'the protection board, at 5 A'],
    ],
    [2.7, 2.5, 3.0, 3.93],
    { y: 4.7, fs: 16, rowH: 0.45 },
  );
  s = D.deep('E8.G2', 'Text left', 'More current is not more power', ['At the beginning more current brings more power. Then the battery keeps more and more for itself, as heat.', 'The top is at half of the voltage. To the right of it everything gets worse.', 'Our computer does not reach the top. It starts again at 4.5 V, where only 6.1 W arrive.'], `THE CURVE
P(I) = (U0 − R I) I with U0 = 6.0 V and R = 1.10 Ω.
Top: I = U0 / (2R) = 2.73 A, U = 3.0 V, P = 8.18 W.
At the top the battery turns the same power into heat inside itself. Do not try this with a pack: this is close to a short circuit.
At 4.5 V: I = 1.36 A, P = 6.14 W.
The plastic motors take 1.0 to 1.5 A each at the ramp. This is why experiment 2 fails.`);
  await H.fig(s, A + 'E8_G2_power.png', 'Chart: power that arrives over the current, for four small cells. The top is 8.2 W at 2.7 A. The computer starts again at 1.4 A, where 6.1 W arrive', { src: 'Own calculation with 6.0 V and 1.10 Ω' });
  s = D.deep('E8.G2', 'Title only', 'Measure the internal resistance with two readings', null, `TWO READINGS
First reading: the robot stands, only the computer works. Second reading: the motors work hard.
In the simulator we hold both wheels at full power. Healthy robot: 11.09 V at 0.05 A, 10.73 V at 1.84 A. R = 0.36 / 1.79 = 0.20 Ω. This is the value that we put in.
Robot with the bad plug: 10.11 V and 0.05 A, then 1.79 V and 0.47 A: R = 8.32 / 0.42 = 20 Ω. The formula finds the plug.
On a REAL robot nobody holds a wheel, and it does not push against a wall: fingers are caught, and a motor or driver can be damaged within seconds. Take a small power meter between battery and robot (it shows volts and amperes), and read it while the robot drives up the ramp with its load. The robot of the example then takes only about 0.3 A. This is too little for an exact value of a good battery (it loses 0.06 V), and enough to find a bad plug: 1 Ω more costs 0.3 V more.
A plug with a high resistance gets warm. Switch off before you touch it.
Write both readings on sheet 4. Never connect plus and minus directly to measure a "largest current". Under 18: with an adult.`);
  L.get(s, 'You get one number that finds bad plugs, thin wires and old batteries.');
  H.formula(s, 'E8_eq_two', '**rest**: only the computer works.\n**load**: the motors work hard. In the simulator the wheels are held, a real robot drives up the ramp.', 0.6, 1.75, 12.13, 1.4, { fs: 26, split: 4.6, size: 18 });
  L.table(
    s,
    [
      ['Simulated robot', 'At rest', 'Under load', 'Internal resistance'],
      ['Healthy', '11.1 V, 0.05 A', '10.7 V, 1.84 A', '0.2 Ω'],
      ['Bad plug at the battery', '10.1 V, 0.05 A', '1.8 V, 0.47 A', '20 Ω'],
      ['**Your robot**', '', '', ''],
    ],
    [3.6, 2.8, 2.9, 2.83],
    { y: 3.4, fs: 18, rowH: 0.6 },
  );
  L.key(s, 'Never hold a wheel that has power. On a real robot a power meter in the battery wire reads **while it drives**.', 5.95, 0.72, 17.5);

  // ───────── G3
  s = D.deep('E8.G3', 'Title only', 'Where the string formula comes from', null, `DERIVATION
Both wheels turn with the same speed, but the right one is larger by the share e. Then the robot drives a circle to the left with the radius ρ = b / e (for small e; exactly b (2 + e) / (2 e) for the middle of the axle, here 36 m for 0.5%).
A chord of length L is away from its arc by s = L² / (8 ρ) in the middle (for s much smaller than L).
Put in ρ: e = 8 b s / L².
The start direction does not matter: it turns arc and chord together. This is the difference to "how far is it beside the line at the end".
Side error after the way x: y = x² / (2ρ) = e x² / (2 b).
Reading error of 1 mm over 3 m: e changes by 8 × 0.18 × 0.001 / 9 = 0.016%. So 3 m are long enough, and 1 m (0.14% for each mm) is not.`);
  L.get(s, 'You get the reason why only the middle mark counts.');
  H.formula(s, 'E8_eq_sag', '**ρ** radius of the circle that the robot drives, **b** distance of the wheels', 0.6, 1.75, 12.13, 1.45, { fs: 24, split: 7.6, size: 17 });
  H.formula(s, 'E8_eq_side', '**y** to the side after the way **x**. For 0.5% and 6 m: 50 cm', 0.6, 3.35, 12.13, 1.3, { fs: 26, split: 3.4, size: 18 });
  D.txt(s, ['- A wrong direction at the start turns the curve **and** the string together. So s stays the same.', '- A long drive helps twice: with 3 m an error of 1 mm at the ruler means 0.016%, with 1 m it means 0.14%.'], { x: 0.6, y: 4.95, w: 12.1, h: 1.4, fontSize: 18.5, paraSpaceAfter: 7 });
  s = D.deep('E8.G3', 'Text left', 'Four methods, 4,000 robots', ['Each random robot was calibrated and then drove 6 m. The bars show the middle value: half of them stayed within this distance to the side.', 'The square of B1.2 is as good as the string. It also finds the distance between the wheels, but it needs ten drives.', 'Pushing 1 m finds a fault of 2%. It is too rough for half a per cent.'], `THE COMPARISON
Assumptions: wheels differ from the sheet with a spread of 0.4% each; the floor turns the robot a little at random (0.2° for each square root of a metre); put down by hand with 0.6°; string read with 2 mm, square with 5 mm.
The right column: within 30 cm to the side after 6 m. It says nothing about the time or the way itself. 4,000 of 4,000 with three strings, 3,997 with one, 3,990 with the squares, 1,551 without calibration.
Three strings: we take the middle one of three results.
95% of the robots have a rest error below: no calibration 1.13%, push 0.44%, string once 0.10%, string three times 0.07%, square 0.08%.
Perfect wheels would still give 4.6 cm in the middle: this is the floor and the hand.
The square in both directions is the test of Borenstein and Feng (UMBmark), 1996. For a robot that turns much, use it: the string says nothing about the distance between the wheels. Here we took only the first half of the method, the difference of the wheels.`);
  await H.fig(s, A + 'E8_G3_methods.png', 'Bars: distance to the side after 6 m, middle value, and share of the robots within 30 cm. No calibration 40 cm, 39%; push 16 cm, 80%; string once 6 cm, 99.9%; string three times 5 cm, 100%; squares 5 cm, 99.8%', { key: 'One string and three marks were enough for this task.', src: 'Own simulation. The square: ' + H.cites('borenstein1996'), fs: 18 });
  s = D.deep('E8.G3', 'Title only', 'Put it into the program, then check', null, `INTO THE PROGRAM
Why two factors and not one? If you change only one wheel, the average way also changes a little. These two factors keep the average at 1. For 0.5% it makes no difference that you can see. In the exercise one factor is enough.
Example: the robot turns left, so the right wheel is larger, e = 0.005: left 0.9975, right 1.0025.
The way itself: drive 3 m by the counters, measure with a tape measure. If it is 2.95 m, both factors are multiplied by 0.983.
Check with ANOTHER drive than the one that you calibrated with. Otherwise you only see your own number again.
Calibrate again after: new wheels, another load (soft tyres get flatter), another floor.
The numbers belong to one robot. E4.6 stores them in a file with the number of the robot.`);
  L.get(s, 'You get two factors for the program, and a check that is worth its name.');
  H.formula(s, 'E8_eq_split', 'The factors change the direction and keep the average size.\nFor e = 0.005: **0.9975** and **1.0025**', 0.6, 1.75, 12.13, 1.4, { fs: 24, split: 6.2, size: 18 });
  H.rows(
    s,
    [
      ['1  Direction', 'String test three times, middle value, put in the two factors', X.S],
      ['2  Way', 'Drive 3 m by the counters, measure, multiply both factors', X.S],
      ['3  Check', 'A new drive of 6 m. Not the drive that gave you the numbers', X.OK],
      ['4  Again', 'After new wheels, with another load, on another floor', X.A],
    ],
    0.6,
    3.35,
    12.13,
    0.66,
    0.1,
    2.6,
    { f1: 18, f2: 18 },
  );

  // ───────── G4
  s = D.deep('E8.G4', 'Title only', 'A program that waits for sound', null, `WAITING FOR THE ECHO
The most usual timing fault of first robots. The sensor sends a click, the program waits for the echo and does nothing else in this time.
The wall is far away: the echo needs longer. So the time of one round depends on the room!
Computing the rest needs 1.5 ms in our example (own assumption).
The upper half of the picture is drawn for a wall at 4 m: 23.3 ms of waiting, 24.8 ms for one round.
If no echo comes back at all, simple programs wait until a time limit, often 38 ms with this kind of sensor.
Do not ask too often: the data sheet of the common sound sensor wants more than 60 ms between two questions, so that an old echo does not come back into a new question. Our program 3 looks at the clock and asks again when more than 60 ms have passed. With rounds of 20 ms this is every fourth round, so every 80 ms.
The lower half: a round every 10 ms. The echo is measured in the background, by an interrupt or by a timer.`);
  L.get(s, 'You see why the time of one round depends on the room.');
  const yg4 = await L.wide(s, A + 'E8_G4_loop.png', 'Two time lines of 80 ms. Above: short work, then 23 ms of waiting, so four rounds. Below: a round every 10 ms, so nine rounds', 1.7, 12.13);
  H.formula(s, 'E8_eq_echo', '**d** distance to the wall, **c** speed of sound', 0.6, yg4 + 0.12, 12.13, 0.95, { fs: 20, split: 7.0, size: 17 });
  s = D.deep('E8.G4', 'Title only', 'Then the robot drives with the wrong speed', null, `THE EFFECT
The program calculates: speed = counts since the last round / 10 ms. If the round takes 24.8 ms, it sees 2.48 times the counts and believes that it is 2.48 times as fast. The controller brakes until the believed speed is right: 0.35 / 2.48 = 0.14 m/s.
Near a wall (0.4 m) one round takes only 3.8 ms. Then the program wants 0.91 m/s. Our middle motor reaches only 0.49 m/s without load, so it gives everything it has. This is the dangerous case: it is fastest directly in front of the wall.
Calculated, for a controller that reaches its goal exactly, and for a round that should take 10 ms. Our program 3 uses 20 ms.
counts → m/s: one count is 0.17 mm of way (25.1 cm / 1,500).
The repairs, best together:
1. Measure the real time of each round and divide by it.
2. Appointments: the next round begins at a fixed time. If a round was too long, do not make the next ones shorter to catch up: begin again from now, and count how often it happens.
3. Do not wait: the echo comes by interrupt, or the waiting ends after 6 ms (1 m), as in our program 3.
D4.4 explains loops with appointments, C1.1 the watchdog. A6 shows what delay does to a controller.`);
  L.get(s, 'You see what this does to the wheels, and how to avoid it.');
  L.table(
    s,
    [
      ['Distance to the wall', 'One round takes', 'It believes', 'So it tries to drive'],
      ['0.4 m', '3.8 ms', '10 ms', '**0.91 m/s**'],
      ['2 m', '13.2 ms', '10 ms', '0.27 m/s'],
      ['4 m', '24.8 ms', '10 ms', '0.14 m/s'],
    ],
    [3.6, 2.9, 2.7, 2.93],
    { y: 1.75, fs: 18, rowH: 0.52 },
  );
  L.four(
    s,
    [
      ['1', 'Measure the time', 'Divide by the real time of this round, not by the planned one.', X.S],
      ['2', 'Make appointments', 'The next round begins 20 ms after this one **began**.', X.T],
      ['3', 'Do not wait', 'End the waiting after 6 ms, or let the echo report itself.', X.A],
      ['4', 'Look at the clock', 'Print the longest round once a minute. Use the watchdog.', X.OK],
    ],
    3.95,
    1.3,
    1.36,
    16,
  );
  H.src(s, 'Own calculation for a wanted speed of 0.35 m/s and 1.5 ms of other work. Our motor itself ends at 0.49 m/s.');

  // ───────── G5
  s = D.deep('E8.G5', 'Title only', 'One shared wire makes a wrong voltage', null, `SHARED RETURN
Every wire has a small resistance. The current of the motors flows back to the battery through the black wire and lifts its far end by I × R.
A sensor that shares this wire has a zero that is not zero any more. The computer measures from the common point near the battery (green in the picture), so it sees the sensor 0.18 V too high. If computer and sensor both sat at the same end of the shared wire, the error would cancel. When the motors stop, the error is gone. So the fault comes and goes with the motors.
Numbers: copper has 0.0175 Ω mm²/m. A thin plug wire of 0.1 mm² and 20 cm has 0.035 Ω, at 1.8 A this is 63 mV. Two plugs and a longer wire make 0.1 Ω quickly (own example).
0.18 V of 3.3 V are 5.5% of the range of an analogue sensor.
With separate wires only the small current of the sensor flows in its own wire: 0.02 A × 0.1 Ω = 2 mV.
E4.G3 has the theory for a larger robot. Ott's book is the standard work.`);
  L.get(s, 'You see why the tape sensor jumps when the motors start.');
  const yg5 = await L.wide(s, A + 'E8_G5_earth.png', 'Left: motors and tape sensor share one thin wire of 0.1 ohm to the battery, 1.8 A make 0.18 V. Right: each one has its own wire to the battery', 1.7, 12.13);
  H.formula(s, 'E8_eq_earth', 'Voltage that is lost in the shared wire', 0.6, yg5 + 0.05, 12.13, 0.72, { fs: 20, split: 7.6, size: 17 });
  H.src(s, 'Own example. Background: ' + H.cites('ott2009') + ', and E4.G3');
  s = D.deep('E8.G5', 'Title only', 'Wires that keep quiet', null, `SIX HABITS
A wheel counter gives 1,500 counts for one turn in our example. At 84 rpm these are 2,090 counts per second. If noise adds a few false ones, the robot believes in a longer way: 15 false counts are 1% of a turn.
Test: robot on a block, wheels in the air. Run program 2 for the right side only. Program or meter: the counter of the left wheel, which has no power, must not move.
Motor wires as a twisted pair: the fields of plus and minus cancel each other a little further away.
Small capacitors at the motor (100 nF, ceramic, directly at its connections): many motors with counters have them on their board. Look before you add some.
The large store near the driver: its size stands in the data sheet of the driver. It must be made for the voltage of your battery, and it has a plus and a minus side. A capacitor that is connected the wrong way can burst. Under 18: with an adult.
We give the reasons in E4.G3.`);
  L.get(s, 'You get six habits that cost almost nothing.');
  L.four(
    s,
    [
      ['1', 'Two wires, twisted', 'Plus and minus of each motor go together, twisted around each other.', X.A],
      ['2', 'Keep away', 'Motor wires on the left side, sensor wires on the right side. Where they cross: at a right angle.', X.S],
      ['3', 'One meeting point', 'All minus wires meet at one point near the battery.', X.INK],
      ['4', 'A store near the driver', 'A capacitor from the data sheet of the driver. Look at its plus and minus side.', X.P],
      ['5', 'Hold the plugs', 'Tie each cable to the frame, 3 cm behind the plug.', X.T],
      ['6', 'Test for noise', 'Wheels in the air, only the right motor runs. The left counter must stay still.', X.OK],
    ],
    1.75,
    1.42,
    1.55,
    16.5,
  );

  // ───────── G6
  s = D.deep('E8.G6', 'Text left', 'Four parts in a row', ['A printed part is seldom exact. Our example: each part may be **0.2 mm** too large or too small. Simple printers reach ± 0.5 mm (A5.2).', 'In a row the errors add up. The **worst case** is the sum, 0.8 mm.', 'Errors in both directions partly cancel. The root formula says 0.4 mm. In our example **92 of 100** robots stay inside this, not all.', 'For something that must never touch, take the worst case.'], `TOLERANCES IN A ROW
Four parts with ± 0.2 mm, every value equally likely, 200,000 random robots: 92% (91.6) stay inside ± 0.40 mm, the value of the root formula, and 95% inside ± 0.45 mm. The worst case is 0.8 mm.
The root formula has no fixed share by itself: 92% belongs to four errors that are equally likely everywhere in their range.
± 0.2 mm is our own example. Printing services give their own tables. A5.2 uses ± 0.5 mm for simple printers.
A large part has more: with 0.5% a plate of 235 mm may be 1.2 mm too long or too short.
What this means for Bookworm: the wheel needs more than 1 mm of free space to the frame. We gave it several.
The formula with the root needs independent errors. If your printer makes ALL holes too small, the errors do not cancel.`);
  await H.fig(s, A + 'E8_G6_chain.png', 'Plate, holder, motor and wheel in a row, each with plus or minus 0.2 mm. Worst case plus or minus 0.8 mm; 92 of 100 robots inside of plus or minus 0.40 mm, 95 of 100 inside 0.45 mm', { src: 'Own calculation, 200,000 random robots' });
  H.formula(s, 'E8_eq_worst', '', 5.7, 4.95, 7.03, 1.25, { fs: 17 });
  s = D.deep('E8.G6', 'Title only', 'Print a test piece first', null, `THE TEST PIECE
This is the habit that saves the most time. A holder needs three hours, the test piece ten minutes (own guess).
Holes: printed holes come out smaller than drawn, because the plastic shrinks and the nozzle cuts the corner of a circle. How much depends on the printer, the plastic and the speed. So we give no number. Print holes of 3.0, 3.2, 3.4 and 3.6 mm beside each other and try your own screw.
Layers: a printed part breaks most easily between two layers. A5.2 explains why.
Threads: a screw that is turned directly into plastic holds only a few times. For parts that you open often: a nut in a pocket, or a brass insert that is pressed in with a soldering iron. It is hot, so glasses, stand, and under 18 with an adult.
PLA gets soft at about 60 °C.`);
  L.get(s, 'You get your own numbers in ten minutes, in place of ours.');
  L.four(
    s,
    [
      ['1', 'Holes', 'Print 3.0, 3.2, 3.4 and 3.6 mm in a row. Which one fits your M3 screw? Holes come out smaller than drawn.', X.S],
      ['2', 'The shaft', 'Print only the hub of the wheel, 5 mm high, in three sizes.', X.A],
      ['3', 'Direction', 'Layers break apart most easily. Lay the part so that the force goes along them.', X.T],
      ['4', 'Screws that you open often', 'A nut in a pocket, or a brass insert. The insert goes in hot: glasses, and under 18 with an adult.', X.P],
    ],
    1.8,
    1.8,
    1.95,
    17.5,
  );
  L.key(s, 'Write your results on the wall beside the printer. They are valid for **this** printer and **this** plastic.', 5.8, 0.75);

  // ───────── G7
  s = D.deep('E8.G7', 'Title only', 'What a test lets pass', null, `THE CURVE OF A TEST
n runs, the test is passed with at least c good ones, and p is the real share of good runs. The formula adds the chances for c, c+1 ... n good runs. It needs runs that do not influence each other and a robot that does not change.
9 of 10: 70% robot 14.9%, 80% 37.6%, 90% 73.6%, 95% 91.4%.
27 of 30: 80% robot 12.3%, 90% robot 64.7%, 95% 93.9%. (The values are in E8_chart_data.json for steps of 2%.)
So the longer test is better at refusing the 80% robot, and it also refuses the 90% robot sometimes.
A test has two mistakes: a bad robot passes, a good robot fails. So say first which robot is bad enough to fail and which one is good enough to pass, for example 80% and 96%. Look at these two lines: with more runs the bad one passes less often (38, 21, 12%), and the good one more often (94, 96, 97%).
A robot that lies exactly at 90% gains nothing from more runs (74, 68, 65%). For this robot each test stays close to a coin.
E4.G4 and E4.G10 have the confidence interval for a finished test.`);
  L.get(s, 'You can say before the test how often a bad robot will pass it.');
  H.formula(s, 'E8_eq_pass', '**p** real share of good runs, **n** runs, **c** smallest number of good runs', 0.6, 1.75, 12.13, 1.5, { fs: 24, split: 6.4, size: 18 });
  L.table(
    s,
    [
      ['The robot really works in', 'passes “9 of 10”', 'passes “18 of 20”', 'passes “27 of 30”'],
      ['70% of all runs', '15%', '4%', '1%'],
      ['80%', '38%', '21%', '12%'],
      ['90%', '74%', '68%', '65%'],
      ['96%', '94%', '96%', '97%'],
    ],
    [4.0, 2.7, 2.7, 2.73],
    { y: 3.5, fs: 18, rowH: 0.52 },
  );
  H.src(s, 'Own calculation with the formula above');
  s = D.deep('E8.G7', 'Title only', 'How many good runs in a row?', null, `NO FAILURE AT ALL
If the real share were p, then n good runs in a row have the chance p to the power of n. If this chance is below 5%, we say with 95% confidence: the share is better than p.
14 for 80%, 29 for 90%, 59 for 95%, 299 for 99%.
A quick rule for this: no failure in n runs still allows a failure rate of about 3/n (the rule of three, Hanley and Lippman-Hand 1983).
One failure is allowed, too, but it costs more runs: for "at least 90%" with one failure you need 46 runs.
CONDITIONS: each run has the same chance, and no run influences the next one. So the same battery state, floor and load, and no small corrections in between.
The 60 random robots of our simulator are something else: 60 different robots, one run each. Your test is one robot, many runs.
STOPPING: do not run until the result looks good. Whoever stops after a good series will always find one. Decide n before the first run.
AFTER A CHANGE all counts start at zero. This is the mathematical reason for freezing.`);
  L.get(s, 'You get the number of runs before you begin.');
  H.formula(s, 'E8_eq_zero', '**n** good runs in a row, no failure. **p** the share that you want to show, with 95% confidence', 0.6, 1.75, 12.13, 1.4, { fs: 24, split: 6.2, size: 18 });
  [['80%', '14'], ['90%', '29'], ['95%', '59'], ['99%', '299']].forEach(([p, n], i) => {
    const x = 0.6 + i * 3.08;
    D.card(s, x, 3.4, 2.89, 1.6);
    D.txt(s, n, { x, y: 3.45, w: 2.89, h: 0.9, fontSize: 40, bold: true, color: X.S, align: 'center', valign: 'middle' });
    D.txt(s, 'runs for ' + p, { x, y: 4.35, w: 2.89, h: 0.5, fontSize: 18, align: 'center' });
  });
  L.key(s, 'Decide the number **before** the first run. It holds only if nothing changes between the runs. After a change the count starts at zero.', 5.3, 0.95);
  H.src(s, 'Method: ' + H.cites('clopper1934') + '. A quick rule, 3/n: ' + H.cites('hanley1983'));

  // ───────── G8
  s = D.deep('E8.G8', 'Title only', 'Which numbers to measure first', null, `SENSITIVITY
400 random robots with plastic motors, 65 mm wheels, pack of 7.4 V. The question: how fast can each of them climb the ramp at full power? Most of them between 0.27 and 0.63 m/s. The simulator with data sheets says 0.55 for all of them.
The first line of measurements is really TWO numbers: the friction of the left and of the right motor. Measured only on one side and used for both, friction, weight and voltage give 11% and not 8%.
The error is the average of |predicted − real| / real. Each number goes into the simulator exactly, without a measuring error. So this is the best case: it shows the order, not the result of your afternoon.
The column "alone": only this one number is known. The voltage of the battery alone makes the prediction worse (29 in place of 26%): the label voltage is lower than the average real one, and this error had cancelled another one before. A good example why one corrected number can make things worse.
The column "one after the other": each time the number that helps most is added.
After friction, weight and voltage: 8%.
The result depends on our assumptions about the spread. For another robot do the same calculation with your own ranges: change one number at a time and look how much the answer moves.
C2.3 and C2.G11 to C2.G15 explain identification in general.`);
  L.get(s, 'You spend your first hour of measuring on the numbers that count.');
  L.table(
    s,
    [
      ['If this number were known exactly', 'How to measure it', 'Alone', 'One after the other'],
      ['Nothing, only data sheets', '', '26%', '26%'],
      ['Friction of **both** gears', 'Current of each motor, wheel in the air', '16%', '16%'],
      ['Weight', 'Kitchen scale', '19%', '13%'],
      ['Voltage of the battery', 'Multimeter, directly before the run', '29%', '8%'],
      ['Rolling on the floor', 'Pull with a spring scale, motors not connected', '23%', '4%'],
      ['Internal resistance', 'Two readings, E8.G2', '23%', '1%'],
    ],
    [3.5, 4.9, 1.4, 2.33],
    { y: 1.7, fs: 17, rowH: 0.52 },
  );
  L.key(s, 'One corrected number **alone** can make the answer worse: two errors had cancelled each other before.', 5.65, 0.8);
  H.src(s, 'Average error of the predicted speed on the ramp, without measuring errors. Own calculation, 400 random robots');
  s = D.deep('E8.G8', 'Title only', 'What the simulator said, and what 60 robots did', null, `PAPER AND SIXTY
List for 118 euros: plastic motors, 65 mm, pack of 7.4 V, tape. The second column is robot 0, exactly as on paper. The third column is the range of 60 random robots in the same simulator.
The TIME is predicted well, because a controller holds the speed. It hides the differences of the parts.
The CURRENT is not: the heaviest robot with the stiffest gears needs almost twice as much as the paper robot. The battery must be chosen for the third column.
Not the driver and not the fuse: these are runs in which nothing was blocked. If a wheel is stuck, its motor takes its held current: up to 2.1 A with a full battery in this list. Our driver allows only 1.3 A for a long time. So it limits the current by itself, and the program must stop when a wheel does not turn. One stuck wheel is not enough to make the battery switch off (5 A). The fuse protects the wire: its size comes from the wire and the battery, together with a person who knows it.
The current here is the current of the battery, with the computer. In a motor it can be higher, because the driver switches on and off.
So before you trust a simulator, ask which numbers a controller hides.
Again: these robots are random robots of our model. For a real robot write your own numbers into the last column.`);
  L.get(s, 'You see which answers of a simulator are safe, and which are not.');
  L.table(
    s,
    [
      ['List for 118 euros', 'As on paper', '60 random robots', 'Your robot'],
      ['Time for the whole way', '18.8 s', '18.6 to 20.6 s', ''],
      ['To the side at the end', '1 cm', '−16 to +15 cm', ''],
      ['Lowest voltage', '7.2 V', '6.3 to 8.0 V', ''],
      ['Largest current', '1.4 A', '1.4 to 2.6 A', ''],
    ],
    [4.0, 2.6, 3.2, 2.33],
    { y: 1.8, fs: 18, rowH: 0.62 },
  );
  L.key(s, 'The controller holds the **speed**, so the time is right. For this the motors take more **current**. Choose the battery for the third column. The driver must allow the **held** current of one motor.', 5.25, 1.0, 18.5);
  H.src(s, 'Own simulation with the exercise');

  // ───────── G9
  s = D.deep('E8.G9', 'Title only', 'What “open hardware” means', null, `OPEN SOURCE HARDWARE
The definition 1.0 of the Open Source Hardware Association is based on the definition for open programs. We give it in our own words.
Important and often forgotten: the files in the form that is best for changing. A picture of a drawing, or only an STL file, is not enough. For a printed part: the file of the drawing program, or at least STEP.
The name of the project may be protected, also when the design is open: a copy may be sold, but not under your name.
Open does not mean without price, and it does not mean without responsibility. If you sell a robot, other rules come in addition (product safety, batteries, radio). They are not part of this lecture.
Good examples to look at: OpenBot (MIT licence for body files and parts list) and Duckietown.`);
  L.get(s, 'You can say whether your robot is open, and what is missing.');
  L.four(
    s,
    [
      ['1', 'Everybody may', 'study it, change it, build it, pass it on and sell it.', X.OK],
      ['2', 'The files that you work with', 'Not only a picture: the file of the drawing program, the board, the parts list.', X.T],
      ['3', 'Your name stays', 'You may ask that your name is given. Changed copies may need another name.', X.S],
      ['4', 'No person is left out', 'You may not forbid a group of people or a kind of use.', X.A],
    ],
    1.85,
    1.7,
    1.85,
    17.5,
  );
  L.key(s, 'A folder with only STL files can be printed, but hardly changed. Add the original drawing.', 5.75, 0.75);
  H.src(s, 'In our own words, after ' + H.cites('oshwa_definition') + '. Example: ' + H.cites('openbot_site'));
  s = D.deep('E8.G9', 'Title only', 'P, W or S? The CERN open hardware licence', null, `THREE KINDS
Version 2 exists since 2020 in three kinds. The letters mean permissive, weakly reciprocal, strongly reciprocal. Reciprocal means: what you get, you also give.
All three: keep the notices. Whoever passes on a CHANGED design adds a note with the date and a short description of the change.
S: the changed design stays under the same licence. Whoever passes on a product made from it gives the complete design files, OR tells the people where they can find them (a place that will stay open for at least three years).
W: the same for the design itself, but it may be a part of a larger product whose other parts stay closed.
P: nobody has to give the design files.
A good first choice for a group: P if you want that as many people as possible use it, S if you want that improvements stay open for everybody. Nobody must send them to you.
Do not take a licence for programs for a drawing only because you know its name: the licences for hardware also speak about products that are built.
This is a short overview and no legal advice. Read the text of the licence, and ask your school or university who owns the work of students.`);
  L.get(s, 'You can choose one of the three letters, and give a reason.');
  L.table(
    s,
    [
      ['CERN-OHL version 2', 'Who builds and sells the robot', 'Who changes the design and passes it on', 'Good when'],
      ['**P** permissive', 'keeps your notices', 'keeps your notices, adds date and change', 'as many as possible shall use it'],
      ['**W** weakly reciprocal', 'gives the files, or says where they are', 'shares the changed design, other parts may stay closed', 'your part goes into larger products'],
      ['**S** strongly reciprocal', 'gives the files, or says where they are', 'shares the complete design', 'improvements shall stay open'],
    ],
    [2.8, 2.9, 3.5, 2.93],
    { y: 1.8, fs: 17, rowH: 0.85 },
  );
  L.key(s, 'An overview, no legal advice. Ask who owns the work: you, the group, or the school?', 5.6, 0.8);
  H.src(s, H.cites('cern_ohl', 'choosealicense_cernohl'));

  // ───────── G10
  s = D.deep('E8.G10', 'Text left', 'Each job gets its own random factor', ['For each job we take the planned time and multiply it by a random factor.', 'Half of the factors are above **1.3**, one of ten is above **2.3**. About one job of four is faster than planned.', 'The jobs that can run beside each other do so: the parts travel while you program. The longer one of the two decides.'], `THE MODEL
Factor: lognormal, median 1.3, spread 0.45 of the logarithm. Mean 1.44. This is our own assumption. It is a little kinder than the 1.64 of the study.
Planned weeks: sentence 0.7, order 0.3, parts travel 2.5, simulator 3, build 1.5, first start 0.5, version 1 on the floor 1.5, version 2 2.0, tests 1 (half of it for version 1).
Ready = the later one of (parts here and built) and (program works in the simulator), plus the work on the floor, plus the tests.
40,000 random semesters. The factors are independent of each other. In a real group they are not: who is late once is often late again. Then the spread is larger.
The program: E8_numbers.py, section 8. Put in your own jobs.`);
  await H.fig(s, A + 'E8_G10_job.png', 'Curve of the random factor: most jobs take between half and twice the planned time; one of ten takes more than 2.3 times', { src: 'Own assumption' });
  s = D.deep('E8.G10', 'Title only', 'What the late order costs', null, `RESULTS
The two right columns: share of 40,000 random semesters in which the version is ready and tested after 12 weeks (when we want to freeze) and after 14 weeks.
"Not before week 5" means: the group begins to order in week 5, or later if its sentence is not ready. The same holds for week 1: only in 58% of the random semesters is the sentence ready within the first week.
Look at the first line: the sum of the planned times is 7.5 weeks, and half of the semesters need more than 10.8. A plan without reserve is a wish.
Four weeks later in the order are only 2.7 weeks later at the end (13.5 in place of 10.8), because the simulator work fills a part of the time.
Orders from week 3 on: almost as good as from week 1 on for version 1, because the simulator work fills the time anyway. So one week of thinking costs little. Four weeks of discussion cost much.
Another use of the model: which job shall we make shorter? Shorten one job by half and calculate again. The jobs on the longest chain help, the others do not (critical path, Kelley and Walker 1959).`);
  L.get(s, 'You see what each week of waiting costs.');
  L.table(
    s,
    [
      ['Ordered not before', 'Version 1: half need more than', 'Version 1 ready after 12, 14 weeks', 'Version 2 ready after 12, 14 weeks'],
      ['week 1', '10.8 weeks', '70%, **89%**', '16%, 45%'],
      ['week 3', '11.7 weeks', '56%, 83%', '7%, 30%'],
      ['week 5', '13.5 weeks', '22%, 58%', '0%, 8%'],
      ['week 7', '15.5 weeks', '2%, 22%', '0%, 1%'],
    ],
    [2.7, 3.0, 3.2, 3.23],
    { y: 1.8, fs: 18, rowH: 0.65 },
  );
  L.key(s, 'One week of thinking costs little. Four weeks of discussion cost **one third** of the chances for version 1, and almost all for version 2.', 5.35, 0.95);
  H.src(s, 'Own calculation, 40,000 random semesters. The longest chain: ' + H.cites('kelley1959'));
};
