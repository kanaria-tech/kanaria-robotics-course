// Deck E4, part d: topic E4.6 "Versions of everything", the exercise and the closing slides
module.exports = async (H, J, L) => {
  const { D, X, A, G, S, md, src, opener, big, HX } = H;
  const { key, keyR, AMB } = L;
  let s;

  // ═════════════════════════════ E4.6
  D.section('E4.6 Versions of everything', 'E4.6');

  s = opener(
    'E4.6',
    'It worked last Friday',
    ['Often this sentence is true. But what was “it”? Which program, which settings, which robot?'],
    'About 23 minutes',
    `TRANSITION (1 min)
The coloured points are changes. Somebody works on a new idea in a side branch (violet, amber) and brings it back to the main line (teal). At three points a robot was built from exactly this state: v1, v2, v3.
Many people in the room know git, the program that remembers every change of a text file. But git usually contains only the program. A robot consists of more.
Ask: "Who has said this sentence, or heard it, in the last month?"`,
  );
  await D.fit(s, G + 'E4_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a graph of changes grows, at three points a robot with the version v1, v2 and v3 appears');

  s = D.slide(
    'Title only',
    'Five things decide what a robot does',
    null,
    `THE FIVE (3 min)
Last Friday the courier parked perfectly. Today it parks 90 centimetres beside the mark. "But I did not change the program!" That can be true. There are four more places to look.
PROGRAM: git takes care.
SETTINGS: speed limit, gains, thresholds. Often changed directly on the robot during a test, "only for a moment", and then forgotten.
CALIBRATION: wheel size, camera position, zero of the arm. Different for every single robot.
NETWORK AND DATA: the weights of the network and the data from which it was trained.
HARDWARE: somebody changed a wheel, or the camera was hit and is now turned by one degree.
QUESTION: "Which of the five is in your git at the moment?" Usually one, sometimes two.
THE TEST FOR A PROJECT: can you bring back the robot of last Friday in ten minutes? For the first four this is possible. For the hardware you need a notebook: date, robot number, what was changed.
FOR MACHINE LEARNING: a result that cannot be repeated has often lost one of these five.`,
  );
  {
    const q = [
      ['Program', 'Who changed a line?', 'git', md.MdCode, HX.t],
      ['Settings', 'Speed, limits, gains', 'git: one file for each kind of robot', md.MdTune, HX.p],
      ['Calibration', 'Wheels, camera, zero points', 'git: one file for **each robot**', md.MdStraighten, HX.s],
      ['Network, data', 'Which weights? Trained with what?', 'a fingerprint in git, the files in a store', md.MdPsychology, HX.t],
      ['Hardware', 'New wheel? Camera moved?', 'a notebook for **each robot**', md.MdBuild, HX.a],
    ];
    for (let i = 0; i < 5; i++) {
      const x = 0.6 + i * 2.456,
        r = q[i];
      D.card(s, x, 1.4, 2.3, 4.15);
      await D.icon(s, r[3], x + 0.2, 1.6, 0.8, r[4], r[0]);
      D.txt(s, r[0], { x: x + 0.2, y: 2.55, w: 2.0, h: 0.42, fontSize: 20, bold: true });
      D.txt(s, r[1], { x: x + 0.2, y: 3.02, w: 1.98, h: 0.8, fontSize: 16.5 });
      D.txt(s, 'Where is it kept?', { x: x + 0.2, y: 3.95, w: 2.0, h: 0.3, fontSize: 14, color: X.G });
      D.txt(s, r[2], { x: x + 0.2, y: 4.28, w: 1.98, h: 1.1, fontSize: 16.5, color: r[4] === HX.p ? '8A5A00' : r[4] });
    }
  }
  key(s, 'The test: can you bring back the robot of last Friday **in ten minutes**?', 5.8, 0.8, 20);

  s = D.slide(
    'Text left',
    'The same program, two robots',
    [
      'The wheels of courier 07 are new: radius **100 millimetres**. The wheels of courier 08 are worn: **97 millimetres**.',
      'A robot measures how far its wheels turn. With the radius **in its calibration file** it calculates the way. If somebody copies the file to the other robot, every distance is wrong by 3%.',
      'After 30 metres this is almost **one metre**. No error message appears.',
      'So each robot has its own file, and the program checks the robot number in it.',
    ],
    `CALIBRATION BELONGS TO ONE ROBOT (3 min)
THE WAY from the wheels: turns x 2 x pi x radius. The factor 2 pi is the same for both files, so only the ratio of the two numbers counts.
CALCULATION: robot 07 with the file of 08 believes that a turn is shorter than it is. When it has counted 30 m, it has driven 30 x 100 / 97 = 30.93 m: 93 cm too far. Robot 08 with the file of 07: 30 x 97 / 100 = 29.10 m: 90 cm too short.
In the exercise we measured 87 cm (experiment 6). There the robot stops a few centimetres early even with the right file.
HOW DOES THIS HAPPEN? "I took the memory card of 07, because it worked so well." Or a script copies the folder to all robots, including the calibration.
RULES
1. The robot number stands inside the file, not only in the file name.
2. The program compares it with the number of the robot, and refuses to drive if they differ.
3. The date of the measurement is in the file.
4. A calibration file is never edited by hand to "make it work". Measure again.
THE SAME WITH: camera (C3), position of the laser, zero of each arm joint.
ASK: "Could the robot notice the mistake by itself?" Yes: compare the wheels with the laser and the map (C4). A constant difference of 3% is no noise.`,
  );
  await D.fit(s, G + 'E4_topic6_calib.gif', 5.7, 1.35, 7.03, 4.31, 'Animation: with its own file the robot stops on the mark, with the file of another robot it stops 93 cm too far or 90 cm too short');
  D.code(s, '{"robot": "courier 07", "wheel_radius_m": 0.1000,\n "measured_on": "2026-12-14"}', 5.7, 5.76, 7.03, 0.84, 14);

  s = D.slide(
    'Text left',
    'Check the settings when they are loaded',
    [
      'A wrong number in a settings file gives no error message. The robot starts, and drives into the wall.',
      'So **check each file when you load it**. Does it belong to this robot? Is each number in its range?',
      'If not, refuse to start, and say **what** is wrong.',
      'The range also catches a wrong unit: 100 is millimetres, not metres.',
    ],
    `SETTINGS NEED THE SAME CARE AS CODE (3 min)
THE CODE on the slide runs as it is in the folder controllers/courier of the exercise, with its two calibration files. The exercise program itself does not have this check, otherwise experiment 6 could not show the mistake. You can add it. We tested it with the values 100, 0.0949, 0.095, 0.105, 0.1051, -1 and "not a number": only the two limits themselves pass.
READ IT TOGETHER: open the file, compare the robot, compare each number with its limits, give the settings back. "raise" stops the program with a message.
NAMES WITH UNITS: wheel_radius_m, timeout_s, speed_m_s. Longer names, fewer accidents.
SETTINGS OR CODE? What differs between robots or places belongs in a file. What should never change stays in the code.
A CHANGE ON THE ROBOT, late in the evening: it works. Next week a new version is installed, and the change is gone. Rule: every change on the robot ends in git on the same day, or it is thrown away.
FOR MACHINE LEARNING: the parameters of a training (learning rate, seed, version of the data) belong in a file with the same rules.`,
  );
  D.code(
    s,
    'import json\n\nLIMITS = {"wheel_radius_m": (0.095, 0.105)}\n\ndef load(path, robot):\n    with open(path) as file:\n        c = json.load(file)\n    if c["robot"] != robot:\n        raise ValueError(f"file of {c[\'robot\']}")\n    for name, (low, high) in LIMITS.items():\n        if not low <= c[name] <= high:\n            raise ValueError(f"{name} = {c[name]}")\n    return c\n\nload("calibration/robot_08.json", "courier 07")',
    5.7,
    1.35,
    7.03,
    4.25,
    14,
  );
  D.card(s, 5.7, 5.72, 7.03, 0.85);
  D.txt(s, 'It stops and says:', { x: 5.95, y: 5.78, w: 6.5, h: 0.28, fontSize: 14, color: X.G });
  L.says(s, 'ValueError: file of courier 08', 5.95, 6.08, 6.6, 0.42, X.A, 17);

  s = D.slide(
    'Text left',
    'A fingerprint for large files',
    [
      'Git is made for text. A network with two gigabytes does not belong in it. How do you know **which** network is on the robot?',
      'You calculate a **fingerprint**, a short text that belongs to exactly this file. The usual method is called SHA-256.',
      'In the picture, one number out of 576 changes by one. Your eye does not see it. But most characters of the fingerprint change.',
      'The large file goes to a store. The fingerprint goes into git.',
    ],
    `FINGERPRINTS (2 min)
THE ANIMATION uses real SHA-256 values of a small grey picture with 24 x 24 numbers. In each step one number changes by one. About 60 of the 64 characters change. (1 of 16 stays the same by accident, so 60 is what we expect.)
THREE PROPERTIES
1. The same file always gives the same fingerprint, on every computer.
2. The smallest change gives a very different one.
3. As far as is known, it is practically impossible to find a second file with the same full fingerprint.
On the slide we show only the first 8 of 64 characters. This is enough to compare a few files by eye. Compare all 64 if somebody could cheat.
TOOLS: git gives every change such a fingerprint. Git LFS and DVC store large files somewhere else and keep a small text in git.
FOR A TRAINED NETWORK write down six things together: list of the data, which part was for training and which for the test, version of the program, versions of the packages, parameters, fingerprint of the weights.
DEMONSTRATION: "sha256sum file" on Linux, "shasum -a 256 file" on a Mac, "certutil -hashfile file SHA256" on Windows. Change one letter in a text file and do it again.`,
  );
  await D.fit(s, G + 'E4_topic6_hash.gif', 5.7, 1.35, 7.03, 3.2, 'Animation: changing one of 576 numbers of a picture changes about 60 of the 64 characters of its fingerprint');
  D.code(s, 'import hashlib\n\ndef mark(path):      # fingerprint of a file\n    data = open(path, "rb").read()\n    return hashlib.sha256(data).hexdigest()[:8]', 5.7, 4.75, 7.03, 1.75, 15);
  src(s, 'The method: ' + D.cite('nist2015sha') + '.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Text left',
    'One line that saves days: the passport',
    [
      'When the robot starts, it prints **one line**: who am I, which program, which calibration, which network?',
      'This line stands at the top of every log file and every table of results.',
      'The word **dirty** means: somebody has changed a file, and git does not have the change. You cannot bring back this robot exactly.',
    ],
    `THE PASSPORT (2 min)
The program runs as shown, together with the function "mark" of the slide before. We tested it in a small git project with the calibration files of the exercise. eyes.onnx stands for the file of your own network: the exercise has no such file.
READ THE OUTPUT
courier 07: number of the robot.
v2.5: the name of the version in git. If there are changes after the last name, git adds their number and a short fingerprint, for example v2.5-1-ga171eea.
2a078d7e: the first eight characters of the fingerprint of the calibration file. Eight are good for people. Write all 64 into the log file as well.
7ca5bd87: the same for the network.
dirty: a file that git knows differs from the saved one. A completely new file does not count: git describe does not report it. So use "git status" as well.
A RULE of many teams: no "dirty" version drives at a customer.
THE EXERCISE does it too: the first line of last_trip.csv contains the design, the distance from which it shall see people, and all 64 characters of the fingerprint of the calibration.
WHAT IS STILL MISSING? The packages and the operating system. A container helps, it has a fingerprint too (C1.7). And the hardware: the number of the last page in the notebook.`,
  );
  D.code(
    s,
    'import subprocess\n\ngit = ["git", "describe", "--tags", "--dirty"]\nprogram = subprocess.run(git, text=True,\n    capture_output=True, check=True).stdout.strip()\nprint("courier 07 | program", program,\n      "| calibration",\n      mark("calibration/robot_07.json"),\n      "| eyes", mark("eyes.onnx"))',
    5.7,
    1.35,
    7.03,
    2.65,
    14,
  );
  D.card(s, 5.7, 4.15, 7.03, 2.35);
  D.txt(s, 'Everything is saved in git', { x: 5.95, y: 4.25, w: 6.5, h: 0.3, fontSize: 15, color: X.G });
  L.says(s, ['courier 07 | program v2.5', '| calibration 2a078d7e | eyes 7ca5bd87'], 5.95, 4.58, 6.6, 0.6, '1F7A45', 15);
  D.txt(s, 'Somebody has changed a setting on the robot', { x: 5.95, y: 5.38, w: 6.5, h: 0.3, fontSize: 15, color: X.G });
  L.says(s, ['courier 07 | program v2.5-dirty', '| calibration 2a078d7e | eyes 7ca5bd87'], 5.95, 5.71, 6.6, 0.6, X.A, 15);
  src(s, D.cite('git_describe') + '. Own run.', 5.7, 6.62, 7.03);

  s = D.slide(
    'Title only',
    'Seven tests for a hundred changes',
    null,
    `SEARCHING IN TIME (4 min)
Version 2.0 stopped in time. Version 2.4 stops too late. Between them there are 100 changes by five people. Which one is it?
THE SAME IDEA as with the 16 stations: always the middle. Change 50 is good. 75 is bad. 62 is good. 68 bad, 65 bad, 64 bad, 63 bad. So 63 is the first bad one. Seven tests. Up to 128 changes, seven are enough.
GIT DOES IT ALONE: "git bisect run" needs a program that says good (exit code 0) or bad (exit code 1). For us this is a trip in the simulator that checks the way until the robot stands. Git loads the middle version, starts the test, and goes on by itself. At the end "git bisect reset" brings you back.
WE DID THIS in a small project with 100 changes. In change 63 somebody had exchanged the network, and the thinking time went from 0.107 to 0.32 seconds. The calculated way grew from 1.10 to 1.61 metres (this test used budget.py and not Webots). The picture shows the order of the seven tests.
CONDITIONS
Small changes. If change 63 contains 4,000 lines, you have won little.
Every version must start. If git must skip some, several changes can be left at the end.
One change made it bad, and it stayed bad.
An automatic test with a clear answer. If the fault comes only sometimes: E4.G4.
ASK: "What if the fault is in the calibration?" Then git finds it only if the calibration is in git too.`,
  );
  {
    const x0 = 0.9,
      w = 11.5 / 100,
      y = 2.45;
    D.card(s, 0.6, 1.35, 12.13, 3.0);
    s.addShape(S.rect, { x: x0, y: y + 0.52, w: 62.5 * w, h: 0.16, fill: { color: X.OK }, line: { type: 'none' }, objectName: 'good versions' });
    s.addShape(S.rect, { x: x0 + 62.5 * w, y: y + 0.52, w: 37.5 * w, h: 0.16, fill: { color: X.A }, line: { type: 'none' }, objectName: 'bad versions' });
    D.txt(s, 'v2.0', { x: x0, y: y + 0.8, w: 1, h: 0.35, fontSize: 17, bold: true, color: '1F7A45' });
    D.txt(s, 'v2.4', { x: x0 + 100 * w - 1, y: y + 0.8, w: 1, h: 0.35, fontSize: 17, bold: true, color: X.A, align: 'right' });
    D.txt(s, '100 changes. Which one made the robot stop too late?', { x: 0.85, y: 1.45, w: 9, h: 0.4, fontSize: 19, bold: true });
    [
      [50, 1],
      [75, 0],
      [62, 1],
      [68, 0],
    ].forEach((r, i) => {
      const cx = x0 + r[0] * w;
      D.dot(s, cx - 0.25, y + 0.35, 0.5, r[1] ? '1F7A45' : X.A, String(i + 1), { fs: 17 });
      D.txt(s, String(r[0]), { x: cx - 0.4, y: y + 0.92, w: 0.8, h: 0.32, fontSize: 16, align: 'center' });
    });
    D.txt(s, 'tests 5, 6, 7: changes 65, 64, 63', { x: x0 + 64 * w - 2.0, y: y - 0.3, w: 4.0, h: 0.32, fontSize: 16, bold: true, color: X.A, align: 'center' });
    D.line(s, x0 + 64 * w, y + 0.05, x0 + 64 * w, y + 0.5, { arrow: true, w: 2.5, color: X.A });
    D.txt(s, '[[k|green:]] it still stops in time      [[a|orange:]] it stops too late', { x: 0.85, y: y + 1.42, w: 9, h: 0.34, fontSize: 16 });
  }
  D.code(s, 'git bisect start\ngit bisect bad  v2.4          # stops too late\ngit bisect good v2.0          # stopped in time\ngit bisect run python3 test_trip.py\n# seven trips later: change 63 is the first bad one', 0.6, 4.55, 7.4, 1.95, 14.5);
  big(s, 8.2, 4.55, 2.17, '7', 'tests for 100 changes', X.OK, 1.95);
  big(s, 10.56, 4.55, 2.17, '10', 'tests for 1,000 changes', X.T, 1.95);
  src(s, D.cite('git_bisect') + '. Own run in a small project.');
  D.deeper(s, 'E4.G4', 'Faults that come and go');

  s = D.slide(
    'Text left',
    'First one robot, then three, then ten',
    [
      'A new version is ready, and all tests are green. Ten robots are waiting. Do you press “install on all”?',
      '**Above:** all get it at once. On the first day all ten stand still. Ten robot days are lost.',
      '**Below:** one robot gets it first. The fault is the same, the damage is a tenth.',
      'This is called a **staged rollout**. It does not find every fault. It limits the damage.',
    ],
    `ROLLING OUT AN UPDATE (3 min)
Grey: old version. Orange: new version with a fault. Green: repaired version.
HOW LONG SHOULD THE FIRST ROBOT DRIVE ALONE? It depends on how rare the fault is. If it appears on a robot on one day in five:
1 robot, 1 day: found with 20%. 1 robot, 3 days: 49%. 3 robots, 3 days: 87%.
If it appears on one robot day in twenty: 3 robots, 3 days are nine robot days, and they find it with 1 - 0.95^9 = 37%.
This needs independent robot days. If the cause hits all robots on the same day, three robots in three days are worth only three days: 14%. If the fault comes only with rain or on Mondays, three dry days show nothing, with any number of robots.
Calculated as 1 - (1 - p)^n, if the days are independent.
WHICH ROBOT IS THE FIRST? A normal one, in a normal corridor, near a person who can help.
WHEN? On a day when the team is there on the next day too.
FOR MACHINE LEARNING: let a new network run in the shadow first. It sees the pictures and gives answers, but the old one drives. Compare the answers for a week.
QUESTION: "Who is allowed to press the button?" Two people.
Updates must also be protected against strangers: lecture E6.`,
  );
  await H.fig(s, G + 'E4_topic6_roll.gif', 'Animation: installing a faulty version on all ten robots loses ten robot days, installing it on one robot first loses one', {
    key: 'A fault on 1 of 20 robot days: nine **independent** robot days find it with **37%**.',
    fs: 17,
  });

  s = D.slide(
    'Text left',
    'Every update needs a way back',
    [
      'What if the new version does not even start? The robot stands in a corridor, and you are far away.',
      'Give the robot **two places** for its system, A and B. A runs. The update is written to B. Then the robot starts from B.',
      'If B fails to start three times, the robot goes back to A **by itself**. This is called a **rollback**.',
      'For a student project a second memory card with the old version does the same job.',
    ],
    `THE WAY BACK (2 min)
Two places for the system are common in phones and in devices that are far away. Free tools for Linux robots exist, for example SWUpdate.
WHO DECIDES THAT B IS GOOD? The new system must report "I am healthy" after its first minutes: the cameras send pictures, the motor board answers, the disk is not full. If the report does not come, a small independent program counts the attempts.
SETTINGS AND CALIBRATION need a place of their own that survives the change from A to B. If the new version changes the form of a settings file, the old version must still be able to read it.
Not while the robot drives, and not during the work in the hospital.
Details: E4.G9. Signed updates: E6.
ASK: "What cannot be rolled back?" Hardware, and data that the new version has already overwritten.`,
  );
  await H.fig(s, A + 'E4_topic6_ab.png', 'Three steps: version 2.4 is copied to place B while A runs, the robot starts from B, B fails three times and A runs again', {
    key: 'Try the way back **before** you need it.',
    src: 'One free tool for Linux: ' + D.cite('swupdate') + '. Own drawing.',
  });
  D.deeper(s, 'E4.G9', 'Software parts, updates');

  // ═════════════════════════════ EXERCISE
  D.section('Exercise and wrap-up', 'E4');

  s = D.slide(
    'Text left',
    'This week in simulation: one small wish',
    [
      '**Guess first,** because the first run starts by itself: the robot of today drives. Calculated are 32.4 s, 1.04 m until it stands, and 204 Wh for 8 hours. Which **measured** numbers will be larger, which smaller?',
      'Then open **courier.wbt** in Webots.',
      'Your job after this run: choose battery, motors, computer and eyes. See people from 4 metres, and break no budget.',
      'Nothing is collected and nothing is graded.',
    ],
    `THE EXERCISE (2 min)
THE FIRST RUN STARTS BY ITSELF as soon as the world is open. It is the first run of experiment 1: the robot of today. So collect the guesses first, and do not tell the result. The three calculated numbers are those of E4.1. First the program CALCULATES the six budgets. Then the robot drives, and time, way, push and energy are MEASURED. A nurse steps out of a door on the way. A second question for the class: which of the three calculations is the worst one?
Folder: webots_exercises/E4_one_small_wish. World: worlds/courier.wbt. The README has all steps. You need Webots and Python 3.
A control panel opens in the browser (next slide). The same choices stand at the top of the program controllers/courier/courier.py: SPEED, BATTERY, MOTOR, COMPUTER, EYES, SEE_FROM, CALIBRATION, TROUBLE. Change a line, save, reload the world.
WITHOUT WEBOTS: "python3 budget.py" in the same folder prints the six budgets. To try another design, change the last line of this file. So everybody can take part, also with an old laptop.
The animation shows two recordings, faster than in reality. Above: the courier with the desktop PC (the large violet box). Below: the compressed network on the robot computer. ASK: "Why does A stay there?" Collect guesses, and do not give the answer yet (experiment 2).
HOW REAL IS IT? The masses, forces and thinking times of the parts are given to the simulated robot. The mass of its body changes, the motors have a limited force, the network answers after its thinking time. So "calculated" and "measured" are two different ways to the same number.
WHAT IS ONLY ASSUMED? 1. How far the eyes see: 4.5 metres is a number from the parts list. The nurse always comes when the robot is 1.7 m in front of her, so the drive tests the stop and not the range. 2. The brakes: they always hold 1 m/s², also with small motors. 3. In the riddle the robot brakes at once when the camera is silent. The 0.2 s of the interface sheet are left out.`,
  );
  await H.fig(s, G + 'E4_exercise_recording.gif', 'Recording: two couriers stop for a nurse on the ramp. Design A with the desktop PC stays there, design B with the compressed network drives on', {
    key: 'Same wish, two designs. **Why does A stay on the ramp?**',
    src: 'Recorded in Webots R2027a, played faster.',
    fs: 17,
  });

  // picture: E4_panel_pictures.py
  s = D.slide(
    'Text left wide',
    'The control panel: predict, run, compare',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the parts for you.',
      'Six bars show the calculated budgets, green or red. Then the robot drives, and a curve shows its speed.',
      'Every finished run becomes a line in a table: budgets broken on paper, time, way, energy, parking.',
      'Under **Your own values** you can choose every part yourself.',
    ],
    `THE PANEL (1 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. One trip takes about 32 seconds, or a few seconds with "Fast" at the top.

When the world opens, the robot of today drives once by itself (the guess of the slide before). Its result is the first line of the table.

"What the program prints" shows the calculated and the measured values beside each other. For experiment 7 it also lists when and where the camera falls silent.

Whoever prefers the program changes the same values at the top of courier.py, saves the file, and reloads the world. The panel never changes the file.`,
  );
  await D.fit(s, A + 'E4_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 2 is open. It asks how many budgets break with the desktop PC, offers four answers, and has a button Run.');

  s = D.slide(
    'Title only',
    'Seven experiments: what do you expect?',
    null,
    `PREDICT (4 min)
Collect predictions by a show of hands. Do NOT show the next slides before the experiments are done, or keep them for the next lesson.
In the control panel the experiments have the same numbers. Number 0 is the first button of experiment 1.
IN THE PROGRAM: for 1 to 7 set SEE_FROM = 4.0. Then
0: nothing changed, SEE_FROM = 2.0. It is the robot of today.
1: EYES = "excellent"
2: also COMPUTER = "desktop PC"
3: also BATTERY = "extra", MOTOR = "strong"
4: small motors and medium battery again: EYES = "excellent", COMPUTER = "robot computer", BATTERY = "medium", MOTOR = "small"
5: like 4, but EYES = "compressed"
6: like 5, and CALIBRATION = "robot_08.json"
7: like 5, and TROUBLE = "riddle"
Hint for 7, only if asked: write down the places where the camera falls silent, not only the times.
For fast students, numbers 8 and 9 in the panel: another design that keeps all budgets, and a repair of the energy budget in budget.py.`,
  );
  D.table(
    s,
    [
      ['No.', 'The robot', 'Your guess'],
      ['**1**', 'Excellent eyes on the small board', 'Does it stop in time?'],
      ['**2**', 'Excellent eyes, desktop PC', 'Who has to carry and feed the PC?'],
      ['**3**', 'The same, extra battery, strong motors', 'Does more help more?'],
      ['**4**', 'Excellent eyes, robot computer', 'Is the middle enough?'],
      ['**5**', 'Like 4, with compressed eyes', 'Which budgets hold?'],
      ['**6**', 'Like 5, calibration file of robot 08', 'Which budget notices the mistake?'],
      ['**7**', 'Like 5, and the camera falls silent', 'When does it happen, or where?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 6.7, 4.63], fs: 18, rowH: [0.5, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  key(s, 'All seven shall see people from **4 metres**. Number 0 is the robot of today. **Write down seven guesses now.**', 5.95, 0.75);

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (for the next lesson, 6 min)
Webots R2027a. Small differences on other computers are normal. "Broken" counts the calculated budgets above 100%.
1: 1.92 s per picture. The robot touches the nurse with full speed, 1.2 m/s. The calculation says 5.45 m until it stands.
2: it sees in time and stops on the ramp after 0.88 m. In our run it did not start again. To drive up the ramp it would need 31 N, and its motors have 28 N.
3: 32.0 s and 0.95 m, but 36.4 kg, 4,500 euros, and the energy is still not enough for 8 hours. With small motors and the extra battery it does not even reach the nurse.
4: calculated 1.61 m, measured 1.48 m, allowed 1.40 m. The measured way depends on the moment of the last picture: with the nurse at ten places, 3.8 cm apart, it was 1.20 to 1.55 m, in four of the ten runs above the limit. The calculation is the worst case.
5: 31.9 s, 1.02 m, 356 of 384 Wh. All budgets hold. At the same ten places: 0.94 to 1.06 m, never above the limit.
6: all budgets hold, and it parks 87 cm too far. A budget says nothing about calibration.
7: 49 s, allowed are 35. On paper it is the same robot as number 5. The camera falls silent at 3.7, 7.8, 11.8, 17.3, 21.3 and 24.7 metres. The times are different in every run with another speed, the places stay. There are door sills and the ends of the ramps. A jolt, and a plug is loose.
CHALLENGE: find another design that keeps all budgets. Like 5, with strong motors: 2,730 euros. Or like 4 with SPEED = 1.08: it fits on paper with 1% reserve in the way and 0.2% in the time. Would you build it?
GOOD QUESTION AFTERWARDS: "Which budget is missing in our list?" Space inside the robot, heat, noise, working time.`,
  );
  const no = (n) => ({ t: String(n), align: 'center', color: n ? X.W : X.W, fill: n ? X.A : '1F7A45' });
  D.table(
    s,
    [
      ['No.', 'The robot', 'What happened', 'Broken on paper'],
      ['**1**', 'Excellent eyes, small board', 'It **touches the nurse** at full speed', no(1)],
      ['**2**', 'Excellent eyes, desktop PC', 'It stops, then it is **stuck on the ramp**', no(3)],
      ['**3**', 'Extra battery, strong motors', 'It arrives: 36 kg, 4,500 euros', no(3)],
      ['**4**', 'Excellent eyes, robot computer', 'It needs **1.48 m**, allowed are 1.40 m', no(1)],
      ['**5**', 'Compressed eyes', 'It stops after 1.02 m and arrives in 31.9 s', no(0)],
      ['**6**', 'File of robot 08', 'It parks **87 cm** too far', no(0)],
      ['**7**', 'Riddle', '**49 s**, allowed 35 s. Camera silent six times', no(0)],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [0.8, 3.9, 5.23, 2.2], fs: 18, rowH: [0.5, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56] },
  );
  key(s, 'Numbers 6 and 7 break no budget on paper, and still something is wrong. **Budgets are necessary, but not enough.**', 5.95, 0.75);
  src(s, 'Own runs in Webots R2027a. Last column: budgets above 100% in the calculation of budget.py.');

  s = D.slide(
    'Text left',
    'How good was the calculation?',
    [
      'Time, way and push differ by **4%** or less.',
      'The energy is 7% higher. Our list has no line for the **ramp** and for the starts. With both we calculate 220 Wh.',
      'So the difference shows what the calculation forgets.',
      'The simulator is a model too. Only the real robot shows the rest.',
    ],
    `CALCULATED AND MEASURED (2 min)
The robot of today, experiment 0.
Time 32.4 s calculated, 31.5 s measured: 2.8% less. Way 1.04 and 1.00 m: 3.8% less. Push 25 N in both. Energy 204 and 219 Wh: 7% more.
WHAT "MEASURED" MEANS HERE: it comes from the simulated drive. We did not simulate 8 hours: the energy is the one of a single trip, extended to 8 hours with half of the time driving.
WHY IS THE TIME SHORTER? The list plans 5 s of waiting for a person. The simulated nurse needs 3 s.
WHY MORE ENERGY? The list calculates a flat floor. BY HAND for one trip: rolling 120 J (26 m, on the way down the ramp the motors rest), climbing 0.35 m 81 J, two starts 34 J. Sum 235 J at the wheels, 470 J from the battery in 31.5 s, 14.9 W while driving. For 8 hours: 8 x (20 + 7.5) = 220 Wh. The simulation says 219. Students who only add the climb and the starts to budget.py (number 9 in the panel) get 233: their motors also work on the way down and while the robot waits.
ASK: "Is 7% good enough?" For the decision about the battery yes: 219 of 384 Wh. If we were at 97%, we would need a better model.
For the step from the simulator to a real robot: C2.3.`,
  );
  D.table(
    s,
    [
      ['Robot of today', 'Calculated', 'Measured'],
      ['Time for one trip', '32.4 s', '31.5 s'],
      ['Way until it stands', '1.04 m', '1.00 m'],
      ['Push on the ramp', '25 N', '25 N'],
      ['Energy for 8 hours', '204 Wh', '**219 Wh**'],
    ],
    { x: 5.7, y: 1.4, w: 7.03, colW: [3.23, 1.9, 1.9], fs: 20, rowH: [0.6, 0.72, 0.72, 0.72, 0.72], align: ['left', 'right', 'right'] },
  );
  keyR(s, 'Measured more than calculated? **Ask what the list has forgotten.**', 5.3, 1.0, 20);
  src(s, 'Calculated by budget.py. Measured in the simulator Webots R2027a, energy from one trip.', 5.7, 6.62, 7.03);
  D.deeper(s, 'E4.G10', 'How to test and report');

  // ═════════════════════════════ END
  s = D.slide(
    'Title only',
    'Sentences to take home',
    null,
    `TAKE HOME (2 min)
Cover the right part and let the class finish each sentence.
Back to our question: every part works alone, so why does the robot not work? Because parts share budgets, meet at interfaces, get old together and change. And how do I find out? Repeat it, write it down, cut in half, change one thing, prove it.
"Which of these could you use tomorrow in a project without a robot?" All of them.
WHERE IT GOES ON: compressing networks D4, safety of machines and law E3, security of software E6, your own robot E8.`,
  );
  H.takeaway(
    s,
    [
      ['E4.1', 'Turn each wish into a **number and a test**. Then keep all budgets at the same time.', X.T],
      ['E4.2', 'Look **between** the parts. Add one part after the other, and search in the middle.', X.A],
      ['E4.3', '**Buy** what everybody has, **build** what makes you different. Order the slowest part first.', X.S],
      ['E4.4', 'It will fail. Make the **repair quick**, and let the robot remember the last 40 seconds.', X.INK],
      ['E4.5', 'Break it **on paper** first. Look at the worst case before you look at the products.', X.T],
      ['E4.6', 'Program, settings, calibration, network, hardware: know the **version of all five**.', X.OK],
    ],
    0.8,
    0.9,
  );

  const quizNotes = 'CHECK YOURSELF (for reading, or as homework)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on a slide after the questions.';
  H.quiz(
    [
      {
        name: 'does it fit?',
        ask: [
          'Electronics need 12 W all the time, the motors 18 W for a third of the time. Which battery (in Wh) do you buy for 10 hours, if you use only 80% of it?',
          'Nine parts are put together. How many pairs can be a problem? How many are new when the ninth part is added?',
          'A battery with 24 volts, 0.2 ohm on the way to the plug, 25 amperes at the start. Which voltage is left at the plug?',
          'Buying costs 500 euros each. Building costs 20,000 euros first, then 100 each. From which number on is building cheaper?',
        ],
        notes: quizNotes,
      },
      {
        name: 'what is wrong, and since when?',
        ask: [
          'A signal passes 64 stations, and it is lost somewhere. How many measurements are enough?',
          'A robot works 100 hours between two faults, and a repair takes 25 hours. How much of the time is it ready?',
          'Two electric alarm clocks without batteries hang on one plug. Why do they protect you less than you hope?',
          '“I did not change the program.” Name three other things that may have changed.',
        ],
        notes: quizNotes,
      },
    ],
    [
      '12 + 18 ÷ 3 = 18 W on average. 18 × 10 = 180 Wh. 180 ÷ 0.8 = **225 Wh**.',
      '9 × 8 ÷ 2 = **36 pairs**. The ninth part brings **8** new ones.',
      '24 − 0.2 × 25 = **19 volts**.',
      '20,000 ÷ (500 − 100) = 50. With 50 pieces both cost the same, **from 51 on** building is cheaper.',
      '64 = 2 × 2 × 2 × 2 × 2 × 2, so **6** measurements.',
      '100 ÷ (100 + 25) = **80%**.',
      'A power cut stops both at once. This is a **common cause**. You may multiply only if the causes are separate.',
      'Settings, calibration, network or its data, hardware. Also the installed packages.',
    ],
    `ANSWERS (for reading)
1. The electronics never sleep, so their 12 W count fully. The motors count with a third. The battery must have more than it gives, because we do not empty it completely.
2. The new part can have a problem with each of the 8 parts that are already there.
3. The loss is resistance times current: 0.2 x 25 = 5 V.
4. The difference for each piece is 400 euros. 20,000 / 400 = 50. Exactly there the two lines cross.
5. Each measurement halves the rest: 64, 32, 16, 8, 4, 2, 1. This needs one fault that stays.
6. Time that it works, divided by this time plus the repair.
7. In the fault tree it is still an AND: both must fail. But one power cut makes both fail, so the probability is much larger than the product. A clock with its own battery removes this cause.
8. E4.6 has the five things. The packages belong to the program.
All numbers were calculated again by a small script.`,
  );

  D.terms(
    [
      ['Requirement', 'A sentence with a number and a test, for example: it stands after at most 1.4 metres.', 'E4.1'],
      ['Budget', 'A limit that all parts share: mass, energy, time or money.', 'E4.1'],
      ['Power, energy', 'Power (watts) says how quickly energy is used. Energy (watt-hours) is power times time.', 'E4.1'],
      ['Load', 'How much of its time a computer needs for its tasks, on average.', 'E4.1'],
      ['Compression', 'Making a neural network smaller, with a small loss of quality.', 'E4.1'],
      ['Margin', 'A reserve on purpose, because first estimates are usually too low.', 'E4.1'],
      ['Integration', 'The step in which the parts come together for the first time.', 'E4.2'],
      ['Interface', 'The place where two parts meet, and what both sides promise there.', 'E4.2'],
      ['Soft start', 'The program raises the power of a motor slowly, so that the current stays small.', 'E4.2'],
      ['Spike', 'A very short false voltage in a cable, often from a motor cable beside it.', 'E4.2'],
      ['Twisted pair', 'Two wires, twisted together. Often they carry a signal and its mirror image, and the receiver takes the difference.', 'E4.2'],
      ['Parts list', 'One line for every part: exact number, price, mass, weeks, second source. Also called bill of materials (BOM).', 'E4.3'],
      ['Break-even point', 'The number of pieces for which buying and building cost the same. With more pieces, building is cheaper.', 'E4.3'],
      ['Critical path', 'The chain of tasks that decides the date. One day lost there is one day lost at the end.', 'E4.3'],
      ['SBOM', 'Software bill of materials: the parts list of a program, with version and licence of each package.', 'E4.3'],
      ['Licence', 'The text that says what others may do with a program, a network or data.', 'E4.3'],
      ['Bathtub', 'The textbook curve of failures: many at the start, few in the middle, many when things get old.', 'E4.4'],
      ['MTBF, service life', 'MTBF, mean time between failures: time of all devices together, divided by the failures. Service life: time until a part is worn out.', 'E4.4'],
      ['Availability', 'The share of the time in which the robot is ready to work.', 'E4.4'],
      ['Log', 'The diary of the robot: when, where, what, how much, and which version.', 'E4.4'],
      ['Ring', 'A memory that holds the last seconds. New data overwrite the oldest.', 'E4.4'],
      ['V-model', 'A plan in which each promise on the way down has its own test on the way up.', 'E4.5'],
      ['FMEA', 'Failure mode and effects analysis: a table with five questions for every part.', 'E4.5'],
      ['Action priority', 'The order of work in an FMEA since 2019: first how bad, then how often, then how hard to notice.', 'E4.5'],
      ['Fault tree', 'It starts with the bad end and asks how we could get there, with OR and AND.', 'E4.5'],
      ['Common cause', 'One event that stops two parts at once, for example a power cut.', 'E4.5'],
      ['Calibration', 'The measured numbers of one single robot, for example the radius of its wheels.', 'E4.6'],
      ['Fingerprint', 'A short text that is calculated from a file. The smallest change of the file changes it. Also called hash.', 'E4.6'],
      ['Staged rollout', 'An update goes to one robot first, then to a few, then to all.', 'E4.6'],
      ['Rollback', 'The way back to the old version, if possible without a person.', 'E4.6'],
    ],
    `WORDS (for reading)
All words in bold from the main part. The number after the word is the topic where it is explained. The Turkish terms are in the glossary of the book.`,
  );

  D.sources(
    [
      { head: 'Good places to continue', ids: [['nasa_rcm2008', 'Free. How things fail, and when to replace them'], ['rausand2020', 'A complete textbook on reliability'], ['ott2009', 'Cables, ground and noise']] },
      { head: 'Accidents, faults and costs', ids: ['ariane1996', 'stecklein2004', 'carlson2004', 'backblaze2026q3', 'klutke2003', 'intel2012usb3'] },
      { head: 'Methods', ids: ['nasa_margins', 'kelley1959', 'forsberg1991', 'barlow1960', 'bowles2003', 'fmea2019', 'mosleh1998', 'hanley1983', 'clopper1934', 'atreya2025', 'nist_responserobots'] },
      { head: 'Standards and law', ids: ['iec60812-2018', 'iec61025-2006', 'eu2024-2847', ['eu_cra_page', 'Dates'], 'nist2015sha', 'spdx_overview'] },
      { head: 'Software and licences', ids: ['git_bisect', 'git_describe', 'swupdate', 'apache2', 'osi_mit', 'osi_bsd3', 'gnu_gplfaq', 'choosealicense_none', 'webots_github'] },
      {
        head: 'Made for this course',
        lines: [
          'The courier, its hospital, the student team and all pictures: own models and drawings, programs in the folder source/E4.',
          'Prices, masses, powers, part numbers and probabilities of the courier: example values, December 2026.',
          'Budgets: budget.py of the exercise. Measured: own runs in Webots R2027a.',
          'Icons, recoloured: Material Design icons (Google, Apache 2.0).',
        ],
      },
    ],
    `SOURCES
Every number on the slides has its source here, or is our own calculation. The programs are in the folder source/E4; the numbers are printed by E4_numbers.py.
Web pages were read in December 2026. The FMEA handbook of 2019 is protected: we name its idea and copy no table.`,
  );
};
