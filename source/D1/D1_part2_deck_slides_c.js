// D1, part 2: exercise, summary, questions, words, sources. Loaded by D1_part2_deck.js
module.exports = async (H, M, N) => {
  const { D, X, A, G, src, fig, takeaway, cites } = H;
  let s;
  // ════════════════════════════════════════════════ EXERCISE
  D.section('Exercise and summary', '');
  s = D.slide(
    'Text left',
    'This week in simulation: hold it',
    [
      'A hand with two fingers takes six flat things, one after the other: it closes, lifts, and shakes. What is still in its place in the hand afterwards counts as **held**.',
      '**1. Guess first**, because the first run starts by itself: the first random grasp wins. How many of the six things does it hold?',
      '**2.** Unzip **D1_2_hold_it.zip**, open **worlds/hold_it.wbt** in Webots and press play.',
      '**3.** Look at the window at the top: where did the fingers take each thing?',
      '**4.** A **control panel** opens in your browser. Decide there what costs marks. Can you hold all six?',
    ],
    `THE EXERCISE (2 min)
Folder: D1_2_hold_it. Simulator: Webots R2027a, free. The program is controllers/hold/hold.py and needs only Python itself. If the panel does not open by itself, copy the address behind “Control panel:” from the Webots console into the browser.

The things: a book, a puck, a hammer (wooden handle, steel head), an angle iron, a slice of cake and a nut.

THE GUESS: write the numbers of the class on the board, 0 to 6, before anybody opens the world. The answer is on the slide “What we measured”.

FOR EACH THING the program looks at 400 random grasps, calculates four numbers for each one, gives a mark, and tries the winner. As delivered, every grasp gets the mark 0, so the first random grasp wins.

HELD MEANS HERE: the thing is in the air at the end, and in the hand it moved less than 15 mm and turned less than 20 degrees. If an open finger would come down on the thing, or too near to it, the hand does not even try, and the thing counts as lost. A finger is 10 mm thick and opens 8 mm beside the thing, so it needs the space from 8 to 18 mm; the program asks for free space from 5 to 20 mm. This is its reserve. The thing also counts as lost if the hand does not reach its place or does not lift. The other tests of this lecture count something else: the calculation about room only asks whether the open fingers find free space (with the same reserve) and press inside their cones.

LIMITS OF THE MODEL: the program knows the outline, the friction and the heavy middle exactly. A robot must measure or guess them. The hand always comes from above. The simulated pads resist twisting more than real rubber of the same size (D1.G13).

Not collected, not graded.`,
  );
  await fig(s, G + 'D1_part2_slide30_simulation_ex2.gif', 'Recording of the exercise: a hand with two fingers lifts a hammer from a table with six things and shakes it', {
    key: 'Six things, 400 guesses for each, three numbers from you.',
    src: 'Recorded in Webots R2027a',
  });

  // picture: D1_shared_panel_pictures.py D1_2
  s = D.slide(
    'Text left wide',
    'The control panel: what costs marks?',
    [
      'You decide how many marks a crooked finger, a long arm and the room to the next corner cost or bring.',
      'With a pencil, first: where would **you** hold a hammer and a slice of cake?',
      'Then open an experiment, choose what you expect, and press **Run**.',
    ],
    `THE PANEL (3 min)
Show it once live: open experiment 1, choose an answer, press Run, wait for the result line. The slide shows no result, so that everybody can still guess.

THE MAP in the panel shows the six things from above. As delivered every grasp gets 0 marks, so the first random grasp wins. Black dot: the heavy middle. Orange line: the planned grasp. Small boxes: the two fingers when they press. If the hand finds no space, the boxes show the open fingers, 8 mm further outside. Thin lines: 40 of the 400 random grasps.

THE NUMBERS are the ones of today: angle, arm, room. With ANGLE = 1 and ARM = 1, one degree costs as much as one millimetre. ROOM = 2 brings two marks for each millimetre, up to 20 mm.

FRICTION = 0.5 is about rubber on wood. FORCE is the push that the program plans for each finger. It adds a part that keeps the two fingers in the middle and a part that brakes them, so while the fingers move, the two pushes are not equal. The real force at the contact is not measured. ERROR says how many millimetres beside the plan the hand arrives, at a right angle to the line between the fingers. The panel has two more sliders: NUMBER, how many random grasps, and SET, which ones.

THE PROGRAM: controllers/hold/hold.py. Whoever prefers the program changes the values at the top, saves the file and reloads the world. The rule is one line in the function score:
    return -ANGLE * g.angle - ARM * g.arm + ROOM * min(g.room, 20)`,
  );
  D.table(
    s,
    [
      ['In hold.py', 'Start value', 'What it is'],
      ['**ANGLE**', '0', 'Marks lost for each degree'],
      ['**ARM**', '0', 'Marks lost for each mm of arm'],
      ['**ROOM**', '0', 'Marks won for each mm, up to 20 mm'],
      ['**FRICTION**', '0.5', 'Between finger and thing'],
      ['**FORCE**', '15 N', 'Planned push of each finger'],
      ['**ERROR**', '0 mm', 'The hand arrives beside the plan'],
    ],
    { x: 0.6, y: 3.7, w: 6.1, colW: [1.5, 1.2, 3.4], fs: 14, rowH: 0.4 },
  );
  await D.fit(s, A + 'D1_part2_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser, before a run: experiment 1 asks for a prediction with four answers, and below are two buttons to run it.');

  s = D.slide(
    'Title only',
    'Seven experiments: predict first, then run',
    null,
    `EXPERIMENTS (3 min)
The numbers 1 to 7 are the numbers in the panel. Choose or write the prediction before you press Run. The results are on the next slides. If students work alone, tell them to stop here first.

EXPERIMENT 2: the panel also has a button for ARM alone. Then you see that one number alone is not reliable.
EXPERIMENT 3: ANGLE and ARM are 1 in all three runs. First ERROR = 8 with ROOM = 0, then ERROR = 8 with ROOM = 2, then ERROR = -8 with ROOM = 0. With 8 the hand arrives 8 mm nearer to you than planned, with -8 so far on the other side. More room than 20 mm brings no more marks.
EXPERIMENT 4: here we want to see whether force can replace a good place. When is this a bad idea?
EXPERIMENT 5: without ROOM the result is another one: try both if you have time. Calculate the angle of the friction cone for 0.35 and for 0.2 before you run it.
EXPERIMENT 6: SET chooses other random grasps. With only one set you see one lucky or unlucky case.
EXPERIMENT 7 has its own slide, “The slippery slice of cake”.

IN THE PROGRAM set all values back after each experiment: ANGLE, ARM and ROOM 0, FRICTION 0.5, FORCE 15, ERROR 0, NUMBER 400, SET 0. The panel does this by itself.`,
  );
  D.table(
    s,
    [
      ['Experiment in the panel', 'The same in hold.py', 'Your prediction'],
      ['**1  Only the angle**', 'ANGLE = 1', 'Which thing is still lost?'],
      ['**2  Also the arm**', 'ANGLE = 1, ARM = 1', 'Will all six be held?'],
      ['**3  A hand with an error**', 'as in 2, with ERROR and ROOM = 8 and 0, 8 and 2, -8 and 0', 'Which things are lost? Does room help?'],
      ['**4  More force**', 'as in 1 with FORCE = 8, 30, 60', 'Can force replace a good place?'],
      ['**5  Slippery things**', 'ANGLE = 1, ARM = 1, ROOM = 2, FRICTION = 0.35, 0.2', 'Which thing is lost first, and why?'],
      ['**6  Other random grasps**', 'as in 1 with SET = 1, 2, 3, 9', 'Always 5 of 6?'],
      ['**7  The slippery cake**', 'ANGLE = 1, ARM = 0.1, FRICTION = 0.35, 0.3, FORCE = 15, 60', 'When does more force help?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 5.3, 3.73], fs: 16, rowH: [0.44, 0.5, 0.5, 0.6, 0.6, 0.66, 0.6, 0.66] },
  );
  D.txt(s, 'Every experiment starts again from the values of the file: marks 0, FRICTION = 0.5, FORCE = 15, ERROR = 0, SET = 0.', { x: 0.6, y: 6.15, w: 12.1, h: 0.5, fontSize: 17 });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min), better in the week after the exercise
All runs were repeated in December 2026 in Webots R2027a. Small differences on your computer are possible.

AS DELIVERED: hammer, slice of cake and nut are lost.
1: the hammer is taken far out on its handle, 102 mm from its heavy middle, and the head sinks. With the arm alone it is also 5 of 6: the angle iron is taken 31 degrees crooked near a corner, and it twists.
3: without marks for room, a finger would come down on the head of the hammer and on the angle iron. At the slice of cake no finger would touch, but only 2 mm would be free, and this is less than the reserve of the program. So the hand does not try these three. With marks for room, only the cake is lost, again because of the reserve: it becomes wider to this side, and it has no corner near the fingers that could warn the program. With the same error to the other side (ERROR = -8) all six are held, also without room. So one run with an error is not enough to judge a grasp.
4: with 60 N even the hammer is held far out on its handle. But 60 N is the weight of 6 kg on the area of a finger tip. A real slice of cake does not survive this. And real rubber pads would need more force than the simulated ones (D1.G13).
5: with room, 0.35 loses the hammer and the slice of cake. With 0.2 only the puck remains. Without room (the marks of experiment 2) and 0.35 only the cake is lost: the hammer is then taken nearer to its heavy middle. So the room costs a little of the arm, and with little friction this counts. The slice of cake has its own slide.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Settings', 'Held', 'What happened'],
      ['**As delivered**', 'no marks', '**3 of 6**', 'hammer, cake and nut are lost'],
      ['**1  Angle**', 'ANGLE = 1', '**5 of 6**', 'the head of the hammer sinks'],
      ['**2  Angle and arm**', 'ANGLE = 1, ARM = 1', '[[k|6 of 6]]', 'every thing is taken near its heavy middle'],
      ['**3  Error 8 mm**', 'as in 2 with ERROR = 8, then also ROOM = 2', '**3**, then **5**', 'too little space at hammer, iron and cake; with ROOM only at the cake'],
      ['**4  Force**', 'ANGLE = 1: 8, 30, 60 N', '**3, 5, 6**', 'force holds the hammer, and would crush the cake'],
      ['**5  Friction**', 'ANGLE 1, ARM 1, ROOM 2: friction 0.35, then 0.2', '**4**, then **1**', 'first cake and hammer, then all but the puck'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.75, 3.1, 1.75, 4.53], fs: 16.5, rowH: [0.46, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68], align: ['left', 'left', 'center', 'left'] },
  );
  D.txt(s, 'Three numbers together hold all six things: angle, arm and room.', { x: 0.6, y: 6.05, w: 12.1, h: 0.5, fontSize: 18 });
  src(s, 'Measured in Webots R2027a, December 2026, friction 0.5 and force 15 N if nothing else is written');

  s = D.slide(
    'Text left',
    'Was it only a lucky set of guesses?',
    [
      '**Experiment 6.** The program always uses the same random numbers. So we repeated the first runs with **ten other sets** of 400 guesses.',
      'Every dot is one set. The first random grasp holds between 1 and 5 things. This depends on luck.',
      'Angle and arm together hold all six in 9 of 10 sets. With room it is 10 of 10.',
      'Our “5 of 6” for the angle alone was a lucky set: the mean is 4.0.',
    ],
    `TEN SETS (2 min)
Each dot is one run of the exercise in Webots with other random numbers, without an error of the hand. Mean values: first random grasp 3.1, only the angle 4.0, only the arm 5.4, both 5.9, both and room 6.0.

WITH AN ERROR OF 8 MM: both 4.3, both and room 5.7 of 6. With the same error to the other side: 5.4 and 5.6. So room helps, but it does not make the hand safe against every error.

WHAT DO WE LEARN ABOUT EXPERIMENTS? One run shows that something is possible. Ten runs show whether it is usual. How many runs are needed to say that one method is better? D2.G23 calculates it. C2.G19 shows what one success rate proves.

IN THE PANEL: SET = 1 to 10 are the ten sets of this slide. With only the angle they hold 5, 4, 4, 5, 4, 4, 4, 4, 3 and 3 things.`,
  );
  await fig(s, A + 'D1_part2_ex_sets.png', 'Dots for ten sets of guesses. First random grasp: 1 to 5 of six things, mean 3.1. Straight: mean 4.0. Near the middle: 5.4. Both: 5.9. Both and room: 6.0', {
    key: 'One run shows that it is possible. Ten runs show that it is usual.',
    src: 'Measured in Webots R2027a, December 2026',
  });

  s = D.slide(
    'Text left',
    'The slippery slice of cake',
    [
      'The sides of the cake are not parallel. Even the straightest grasp is **18°** crooked on both sides.',
      '**Friction 0.35:** the cone has 19°. With 15 N the cake is lost, with 60 N it is held.',
      '**Friction 0.3:** the cone has 17°. Now the cake is lost with 15 N and also with 60 N.',
      'So for fingers that stay where they are: first the angle must be inside the cone. **Then** force helps.',
      '**Experiment 7** uses ANGLE = 1 and ARM = 0.1. This finds the grasp with 18° on both sides.',
    ],
    `EXPERIMENTS 5 AND 7, EXPLAINED (3 min)
THE NUMBERS: the tip of the slice has 36 degrees, so each side leans by 18. It needs a friction of tan 18 degrees = 0.325.

FRICTION 0.35: the push of 15 N uses most of the friction for the crooked side. What is left can carry 3.7 N. The cake weighs 3.4 N, and lifting and shaking need more. With 60 N, 14.8 N are left: enough.
THE CALCULATION: one finger pushes with F. Into the surface go F cos 18°, along the surface, horizontally, F sin 18°. Friction may be μ F cos 18° in all. The two directions, horizontal and upwards, are at a right angle, so upwards the root of (μ cos 18°)² - (sin 18°)² is left, times F. Two fingers: 2 times 15 N times 0.124 = 3.7 N. This is another case than the finger on the slope in D1.2: there the extra load pulled in the direction of the slope.
FRICTION 0.3: nothing is left, for any push. Pressing harder pushes the cake out harder.

WHY THE CAKE IS LOST IN EXPERIMENT 5: the winner is 15 degrees crooked on one side and 21 on the other. The marks do not know the friction.

THE CALCULATION IS FOR FINGERS THAT DO NOT MOVE on the cake. In the simulation the cake can also turn between the pads: with the marks of experiment 5 and 40 N or more it is held too, although one finger begins outside the cone.

A TASK FOR FAST STUDENTS: change the function score in hold.py. It may use FRICTION and takes 1,000 marks from every grasp outside the cone. Run it with ANGLE 1, ARM 1, ROOM 2, friction 0.35 and 60 N before and after the change: the cake is then taken 18 degrees crooked and not 21.

60 N on a real slice of cake gives crumbs. The better answer is another tool: a flat shovel under the cake.`,
  );
  await fig(s, A + 'D1_part2_ex_cake.png', 'The slice of cake between two fingers. Friction 0.35: the cone of 19.3 degrees is wider than the 18.0 degrees of the cake. Friction 0.3: the cone of 16.7 degrees is too narrow', {
    key: 'Same cake, same fingers. 0.05 of friction decides.',
    src: 'Own calculation, and four runs in Webots R2027a, December 2026',
  });

  // ════════════════════════════════════════════════ CLOSING
  s = D.slide(
    'Title only',
    'Three sentences to take home',
    null,
    `SUMMARY (2 min)
Let three students read the sentences, and ask for one example each.

THE ANSWER TO THE QUESTION OF TODAY: “Where should the fingers go, and how sure is it that the cup does not slip?” At a place where both fingers press straight, near the heavy middle, with room for the error. How sure it is, one finds out with many tries, not with one.

WHERE IT COMES BACK: feeling a slip, pushing and turning things in the hand: B3. Learning whole movements from people: D2. Robots that understand “hand me the cup”: D3.`,
  );
  takeaway(
    s,
    [
      ['D1.2', 'Press straight, take it near the heavy middle, and leave room for the error of the hand.', X.A],
      ['D1.3', 'If you know the thing, remember a grasp. If it is new, make many guesses and give marks. A success rate belongs to a test.', X.T],
      ['D1.7', 'Take the free one and look again. Depth cameras often miss glass, and a towel must first be brought into a known shape.', X.S],
    ],
    1.35,
    1.55,
  );

  H.quiz(
    [
      {
        name: 'fingers and friction',
        ask: [
          'A bottle has a mass of 0.6 kg, and the friction is 0.4. The arm speeds up upwards with 4 m/s². How hard must each of two fingers push?',
          'The friction is 0.4. A finger presses 25° crooked. Does it hold? Does it help to press twice as hard?',
          'A robot takes a pan of 0.9 kg at the end of its handle, 200 mm from the heavy middle. How large is the twist? Name two things that help.',
          'Grasp A: 0°, arm 5 mm, room 9 mm. Grasp B: 6°, arm 15 mm, room 20 mm. A finger is 12 mm wide, and the usual error is 7 mm. Which one do you choose?',
        ],
      },
      {
        name: 'choosing, seeing, testing',
        ask: [
          'The cup stands at (300, 200) mm and is turned by 90°. The grasp is stored 50 mm from its middle, on its x axis. Where does the hand go?',
          'The drawing of the cup fits the picture very well, but the pose is wrong. How is this possible?',
          'A company writes: “Our robot has a success rate of 95%”. Which three questions do you ask?',
          'A depth camera looks at a glass on a table. Why does it report the table?',
        ],
      },
    ],
    [
      '0.6 × (9.81 + 4) / (2 × 0.4) = 10.4 N. In practice more, as a reserve.',
      'No. tan 25° = 0.47 is larger than 0.4, so the push is outside the cone. More force does not help.',
      '0.9 × 9.81 × 0.2 = 1.8 Nm. Take it nearer to the heavy middle. Press harder, or use larger pads.',
      'B. At A only 9 − 6 = 3 mm are free beside the finger, less than the usual error. At B it is 14 mm.',
      'To (300, 250): the x axis of the cup points along the y axis of the base.',
      'The handle is hidden. Every turn that hides it gives the same picture.',
      'Which things? How many tries? Who counted, and what is a success? Also: which hand, which place.',
      'Only about 8% of the light comes back from one wall of glass. The rest goes through to the table.',
    ],
    `ANSWERS, with the way to them
1. Mass times (gravity + acceleration) = 8.3 N, shared by two fingers, divided by the friction (A4.7). If the arm stands still or moves with an even speed, 7.4 N are enough.
2. The cone of 0.4 has 21.8 degrees. Both sides of the comparison grow with the push.
3. The weight is 8.8 N, times 0.2 m. This is 14 times more than two pads of our size hold with 15 N (0.13 Nm). Also possible: a third contact, or a hand that supports the pan from below.
4. The rule of the lecture, minus angle minus arm plus 2 times room, gives A: 0 - 5 + 18 = 13, and B: -6 - 15 + 40 = 19. Room is counted from the middle of the finger to the next corner, and half of the finger, 6 mm, needs a part of it.
5. A turn by 90 degrees moves (50, 0) to (0, 50).
6. In our 100 views this happened 7 times. The robot can move the camera, or choose a grasp that does not depend on the turn.
7. With 19 of 20 tries, 95% can also be 76 or 99%.
8. The camera measures correctly, but it measures the wrong thing. At the edges of the glass it often gets no answer.`,
  );

  D.terms(
    [
      ['Grasp', 'A place, a turn and an opening of the hand. For two parallel fingers: seven numbers.', 'D1.2'],
      ['Friction coefficient (μ)', 'Say “mu”. The largest friction force divided by the push into the surface. It belongs to a pair of materials.', 'D1.2'],
      ['Friction cone', 'All directions in which a finger can push without slipping. Its angle depends only on μ.', 'D1.2'],
      ['Antipodal grasp', 'Two fingers opposite each other, so that the line between them lies inside both cones.', 'D1.2'],
      ['Soft pad', 'A finger tip of rubber. It touches with an area, so it also resists twisting.', 'D1.2'],
      ['Suction cup', 'Air is pumped out, and the air outside presses the thing against the cup. It can also pull.', 'D1.2'],
      ['Force closure', 'The fingers can answer a push or a twist from every direction. How strong it may be is another question.', 'D1.2'],
      ['Centre of mass', 'The heavy middle: the point where a thing would balance on one finger.', 'D1.2'],
      ['Torque (twist)', 'Force times the length of the lever. It turns a thing in the hand.', 'D1.2'],
      ['Robust', 'It still works if the hand arrives a little beside the plan.', 'D1.2'],
      ['Render and compare', 'Guess a pose, draw the model in this pose, compare the drawing with the picture, and improve the guess.', 'D1.3'],
      ['Benchmark', 'A test with fixed pictures or tasks, the same for everybody.', 'D1.3'],
      ['Success rate', 'Successful tries divided by all tries. It belongs to one test with certain things.', 'D1.3'],
      ['Weights', 'The numbers inside a network that it has learned from examples.', 'D1.3'],
      ['Licence', 'The rules for the use of a program or of weights by other people.', 'D1.3'],
      ['Bin picking', 'Taking things out of a full box, one after the other.', 'D1.7'],
      ['Transparent', 'Light goes through it, like through glass. Depth cameras then see what is behind.', 'D1.7'],
      ['Deformable', 'It changes its shape when it is touched: towels, cables, dough.', 'D1.7'],
    ],
    `WORDS OF THIS LECTURE
For readers who look something up. In class, let the students explain a word before you show the slide.

Turkish terms: kavrama (grasp), sürtünme katsayısı (friction coefficient), sürtünme konisi (friction cone), zıt noktalı kavrama (antipodal grasp), yumuşak parmak ucu (soft pad), vantuz (suction cup), kuvvet kapanışı (force closure), kütle merkezi (centre of mass), tork (torque), gürbüz (robust), çiz ve karşılaştır (render and compare), kıyaslama testi (benchmark), başarı oranı (success rate), ağırlıklar (weights), lisans (licence), kutudan parça alma (bin picking), saydam (transparent), şekil değiştirebilen (deformable).`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: ['nguyen1988', 'prattichizzo2016', 'tenpas2017', 'wen2024', 'nguyen2025', 'eppner2021', 'fang2023', 'han2026', 'mahler2019', 'sajjan2020', 'hu2026transgrasp', 'maitinshepard2010', 'avigal2022', 'robotiq_manual'],
      },
      { head: 'Licences and programs, read on 27 December 2026', ids: ['anygrasp_sdk', 'graspgenx_code', 'foundationpose_code', 'isaacros_pose', 'gpd_code'] },
      { head: 'Models and programs by others', ids: [['todorov2012', 'MuJoCo, pictures and shaking test'], ['webots_github', 'exercise'], ['material_icons', 'icons, Apache 2.0']] },
      { head: 'Made for this course', lines: ['All pictures, animations, charts and the small networks. The hand, the breakfast table and the towel are our own models'] },
      {
        head: 'Go deeper',
        ids: ['markenscoff1990', 'ferrari1992', 'roa2015', 'howe1996', 'mahler2018', 'mahler2017', 'weisz2012', 'hinterstoisser2013', 'hodan2020', 'bop2019', 'newbury2023', 'yin2021', 'takamatsu2006', 'peirce1930', 'bergou2008', 'navarro2013', 'berenson2013', 'virtanen2020'],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or on the website of the maker.

HOW THE NUMBERS WERE MADE: D1_part2_numbers.py repeats every experiment many times and writes D1_part2_measured.json (the shaking test is in D1_part2_shake.py). The numbers of the Go deeper part come from D1_part2_numbers_deeper.py. The charts of this deck read these files. The runs of the exercise are in D1_part2_webots_measurements.json.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );
};
