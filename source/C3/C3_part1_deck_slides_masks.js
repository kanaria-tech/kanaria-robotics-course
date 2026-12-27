// second half of C3.5 in deck C3_1: masks for a robot. Called by C3_part1_deck_slides_b.js.
// Numbers: C3/C3_part1_masks_training.py -> C3_part1_masks_numbers.json (part "table" adds the summary that is used here).
// Pictures: C3/C3_part1_masks_figures.py
const ALL = require('./C3_part1_masks_numbers.json'),
  N = ALL.summary,
  FREE = require('./C3_part1_object_detection.json').free;

module.exports = async (H) => {
  const { D, X, A, src, big, fig, cites } = H;
  let s;
  const pc = (v) => `${Math.round(100 * v)}%`;
  const pp = (v) => (v < 0.01 ? 'less than 1 percent' : `${Math.round(100 * v)} percent`);
  const f2 = (q) => q.median.toFixed(2);
  const rng = (q, n = 2, k = 1) => `${(k * q.median).toFixed(n)} (${(k * q.low).toFixed(n)} to ${(k * q.high).toFixed(n)})`;
  const ms = (v) => `${Math.round(v)} ms`;
  const n0 = (v) => v.toLocaleString('en-US');
  const cm = (v) => `${(100 * v).toFixed(1)} cm`;
  const p3 = (v) => `p = ${v < 0.1 ? v.toFixed(3) : v.toFixed(2)}`;
  const wins = (a, b) => a.all.filter((v, i) => v > b.all[i]).length; // how many of the eight pairs with the same start
  const W = (k) => N['weights/' + k];
  const pixelsAll = Object.keys(N).filter((k) => k.startsWith('weights/')).map((k) => N[k].pixels);

  s = D.slide(
    'Title only',
    'Where can I drive? Ask for the floor',
    null,
    `FREE SPACE FROM A MASK (3 min)
FROM HERE TO THE END OF THE TOPIC the robot uses masks. This slide shows what a perfect mask is good for. The next slides ask how a robot gets one, and how good it has to be.

Two ideas from today work together.
1. Segmentation: every pixel is "floor" or "not floor" (green).
2. The floor as a ruler (C3.1): the last floor pixel in each column has a distance.

So we go through the picture column by column, from the bottom up, until the floor ends (orange line). Each column becomes one ray, and the picture becomes a fan of distances. This is the same data format as a 2D laser scanner.

ONE STEP MORE for the ray: the row gives the distance straight ahead (C3.1). In a direction to the side the way is longer. Straight ahead x root of (1 + (column - middle)² / f²) is the way along the ray, as a laser measures it.

HOW WE MEASURED: 159 columns, camera height 0.62 m. For each column we compared the way along the ray with the exact one that the simulator gives a little above this line (eight rows higher), on the thing that stands there. Half of the distances are right to within ${cm(FREE.med)}, 9 of 10 to within ${cm(FREE.p90)}. The mask comes from the simulator, which knows for every pixel whether it is floor. So the mask is perfect. A mask of a real network has its own mistakes: if it ends only 5 rows too high, the way is typically ${Math.round(100 * FREE['5 rows too high'])} cm too long. We measure a real one in a few minutes.

THIS VIEW PROTECTS NOBODY. It says nothing about the width and the height of the robot, and it is wrong whenever the mask is wrong. Where people are, a device that is made and checked for safety stops the robot (E3).

THE ADVANTAGE over naming things: the robot does not need to know what stands there. The question "where is floor?" has no list of 80 names.

Find the thin rays between the legs of the chairs. A laser at the right height sees the same.

WHERE IT FAILS: a stone in the same colour as the floor. A picture painted on the floor. A table top: the floor under it is free, but the robot may be taller. The same trap as with the flat laser in A3.`,
  );
  await D.fit(s, A + 'C3_part1_slide42_topic5_free.jpg', 0.6, 1.3, 12.13, 4.05, 'Left the picture with green floor and an orange line where the floor ends, right the same as a fan of free space seen from above');
  D.txt(
    s,
    [
      '**1** Which pixels are floor?   **2** Where does the floor end in each column?   **3** The row gives the distance (C3.1).',
      'A box, a cat or a sculpture: it is not floor, so the robot does not drive there. With a perfect mask, half of the distances were right to within 2 cm. A real mask has mistakes: **this view protects nobody**.',
    ],
    { x: 0.6, y: 5.5, w: 12.13, h: 1.15, fontSize: 18, paraSpaceAfter: 5 },
  );

  // ──────────────── what for
  s = D.slide(
    'Title only',
    'What does a robot do with a mask?',
    null,
    `FIVE JOBS (4 min)
Cover the text and show only the pictures. Ask for each one: "What does the robot want to know here?" The mask is never the goal. The robot calculates something from it.

DRIVE: the mask of the floor gives the free way in every direction, as on the slide before. The labels can even come from a depth camera, without any person: this was done for robotic wheelchairs (2019).
PICK UP: a suction cup needs a flat place that is larger than the cup. The white circle is the largest one that fits into the mask, and the orange point is its middle. The mistake: two parcels of the same colour side by side become one mask, and the cup lands on the gap.
CLEAN: a published cleaning robot (2022) uses boxes for solid waste and masks for wet stains. The reason: the box of a stain is mostly clean floor. In our picture the stain fills 16 percent of its box.
FOLLOW: the white points are the middle line of the cable. A gripper takes the cable there. At the crossing the line alone does not say which end goes on where.
MAP: things that walk away must not become landmarks (C4). The crosses are corners that the robot throws away: 46 of 170 in this picture. A parked trolley is the harder case: it stands still today and is gone tomorrow.

All five pictures are our own simulation, and all masks are the perfect ones of the simulator.

Ask: "What is the mask of what, if a robot closes boxes with tape?" The gap between the two flaps: long and thin, like the cable.`,
  );
  {
    const L = [
      ['floor', 'Drive', 'The **floor** gives the free way in each direction.', 'A room with green floor and white rays that end in orange points at the furniture'],
      ['cup', 'Pick up', '**One parcel** gives the place for the suction cup.', 'A heap of parcels from above, one is green with a circle and a point in its middle'],
      ['stain', 'Clean', 'The **wet place** gives the way of the mop. Its box is six times as large.', 'A long stain on the floor in orange, with a white box around it that is mostly clean floor'],
      ['cable', 'Follow', 'The **cable** gives a middle line to grasp or to drive around.', 'An orange cable on the floor with white points along its middle'],
      ['people', 'Make a map', 'Points on **people** are thrown away, because people leave.', 'Two mannequins in a room in violet with crosses on them, small points on the furniture'],
    ];
    for (const [i, r] of L.entries()) {
      const x = 0.6 + i * 2.46,
        w = 2.29;
      await D.fit(s, A + `C3_part1_topic5_job_${r[0]}.jpg`, x, 1.35, w, 1.72, r[3]);
      D.txt(s, r[1], { x, y: 3.2, w, h: 0.42, fontSize: 20, bold: true });
      D.txt(s, r[2], { x, y: 3.65, w, h: 1.75, fontSize: 16.5 });
    }
  }
  D.txt(s, 'The mask is a step on the way. **First ask what the robot calculates from it.** Then you know which mistakes matter: two parcels that become one, or a gap in the cable.', { x: 0.6, y: 5.5, w: 12.13, h: 0.95, fontSize: 18.5 });
  src(s, `Such robots: ${cites('wang2019drivable', 'zeng2018suction', 'yun2022', 'caporali2022', 'bescos2018')}`);

  s = D.slide(
    'Title only',
    'Do you need a mask at all?',
    null,
    `THE CHEAPEST ANSWER THAT IS GOOD ENOUGH (3 min)
Read the first column aloud and let the class vote: threshold, box, distance, mask? Then show the row.

BELT: a threshold compares the brightness of each pixel with one number. No network, no training, less than a millisecond. It works because we choose the belt and the lamp. In a living room it fails with the first shadow. Lecture C0 shows how far you get without a network.
CUPS: one box per cup is enough to count. A mask would cost much more work for the labels and give the same number.
FURNITURE: for driving around things their name does not matter. A depth camera or a laser measures the distance directly, also to things that no network knows.
CHAIR: the box contains the plant too. See the slide "When something stands in front".
CABLE AND PUDDLE: a cable is 1 cm high. Many depth cameras for robots are wrong by about as much at two metres, so the cable can disappear in the noise. This depends on the camera and on the distance: some measure much more exactly. Test yours at the distance at which the robot has to decide. The normal picture shows colour and shape, so a mask is a second measurement that does not need the height.

THE RULE works for every sensor and every network: start with the action, take the cheapest answer that is good enough, and go one row down only if a test shows that it fails.

Ask: "A robot sorts screws and nuts on a white table. What do you take?" Try a threshold and the shape of the outline first.`,
  );
  D.table(
    s,
    [
      ['The job', 'Good enough', 'Why'],
      ['White parts on a black belt, always the same lamp', '**A threshold**', 'Brightness separates them. No network, no training (C0)'],
      ['Count the cups on a shelf', '**A box**', 'One box per cup is one number per cup'],
      ['Do not touch the furniture', '**A distance**', 'Depth camera or laser. The name does not matter'],
      ['Take the chair behind the plant', '**A mask**', 'The box contains the plant too'],
      ['Stay away from a cable or a puddle', '**A mask**', 'The depth camera of the robot may miss flat things. Colour and shape still show them'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 2.1, 5.33], fs: 18, rowH: [0.48, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  D.txt(s, 'Labels for masks are expensive. So start with the action and take **the cheapest answer that is good enough for it**.', { x: 0.6, y: 5.6, w: 12.13, h: 0.8, fontSize: 19 });

  // ──────────────── teach
  s = D.slide(
    'Title only',
    'Few names, each with a meaning for the robot',
    null,
    `CHOOSE THE NAMES (3 min)
Before anybody labels a picture, write this table. Every name needs a row "what does the robot do?". Two names with the same action become one name, with one exception: we want to count their mistakes separately.

HERE: the robot drives around chairs, tables and walls in the same way, so they are all "something else". It goes around the cable too. The cable has its own name because it is thin and flat, and a network misses it easily. With a name of its own we can count these mistakes, and we can give them more weight in the training. The next slides do both.

"I DO NOT KNOW" is a label for people who label. In the right picture it is the yellow band where the floor meets other things. Two persons would draw this border differently. The training leaves these pixels out, so the network is not punished for them. The technical word is void or ignore.
In our own training we left it out, because the simulator knows every border exactly.

WHEN THE ROBOT DRIVES, "I do not know" has to be an action too: a network always answers with one of its names, also for a thing that it has never seen. So treat everything that is not clearly floor as an obstacle.

Ask: "Your robot mops the floor. Which names does it need?" Dry floor, wet floor, carpet, something else. Carpet, because it must not become wet.

MORE NAMES cost more labels, and each name has fewer pixels to learn from.`,
  );
  await D.fit(s, A + 'C3_part1_topic5_mask_names.png', 0.6, 1.3, 7.6, 2.35, 'Left a room with a cable on the floor, right the same picture as names: green floor, orange cable, grey everything else, and a yellow band along the borders');
  D.table(
    s,
    [
      ['Name', 'What the robot does'],
      ['[[k|Floor]]', 'drives there'],
      ['[[a|Cable]]', 'goes around it. Its own name: easy to miss'],
      ['**Something else**', 'goes around it: chair, wall, cat'],
      ['[[p|I do not know]]', 'left out of the training'],
    ],
    { x: 8.45, y: 1.3, w: 4.28, colW: [1.75, 2.53], fs: 16, rowH: [0.42, 0.42, 0.62, 0.62, 0.42] },
  );
  D.txt(
    s,
    [
      'A name is useful if the robot **acts differently** because of it, or if we must **count its mistakes separately**, as for the cable. Chair, table and cupboard need no names here.',
      'Where exactly does the floor end? Two people draw this border differently. So there is a label **“I do not know”**: these pixels do not count in the training.',
      'For driving the rule is stricter: everything that is not clearly floor is an obstacle.',
    ],
    { x: 0.6, y: 4.1, w: 12.13, h: 2.3, fontSize: 19, paraSpaceAfter: 9 },
  );

  s = D.slide(
    'Title only',
    'What does a label cost?',
    null,
    `WHAT LABELS COST (3 min)
Let the class guess first: "How long does a person need to give a name to every pixel of one picture of a street?" Then show the numbers.

90 MINUTES: Cityscapes (2016), 5,000 pictures of streets. On average more than one and a half hours for each picture, with the check. A coarse version of the same labels took less than 7 minutes.
80 SECONDS: COCO (2014), 22 hours of work for 1,000 outlines, so 79 seconds for each.
14 SECONDS: Segment Anything (2023). A large network proposes a mask, a person corrects it with a few clicks. At the start of the project this took 34 seconds, at the end 14. The network had learned from the corrections.

PEOPLE DO NOT AGREE: 30 pictures of Cityscapes were labelled twice by different people. 96 percent of the pixels got the same label. So a label is no perfect truth: some of the mistakes that we count can come from the labels, above all at the borders.

HOW TO SAVE: the four ways on the slide. In our simulation the labels are free and exact. That is why we can measure the next slides at all.

CALCULATE: 320 pictures with 3 outlines each: by hand 320 x 3 x 79 s = 21 hours. With proposals 320 x 3 x 14 s = 3.7 hours.`,
  );
  big(s, 0.6, 1.35, 3.9, 'over 90 min', 'a name for every pixel of one street picture, by hand and checked', X.A, 1.55);
  big(s, 4.72, 1.35, 3.9, '79 s', 'the outline of one thing, by hand', X.P, 1.55);
  big(s, 8.83, 1.35, 3.9, '14 s', 'one thing: a large network proposes, a person corrects', X.OK, 1.55);
  D.txt(
    s,
    [
      'Four ways to pay less:',
      '**1** Few names. Every name that you leave out saves time in every picture.',
      '**2** Let a large network propose the masks, and correct its mistakes.',
      '**3** Start from a network that has already learned from other pictures. It needs fewer of yours.',
      '**4** Take pictures from a simulator: its labels are free. Test with real ones.',
      'Even people do not agree: when two people labelled the same street pictures, 96 of 100 pixels got the same name.',
    ],
    { x: 0.6, y: 3.2, w: 12.13, h: 3.2, fontSize: 19, paraSpaceAfter: 7 },
  );
  src(s, `Times: ${cites('cordts2016', 'lin2014', 'kirillov2023')}`);

  s = D.slide(
    'Text left',
    'Guess first: more pictures, or more rooms?',
    [
      'We teach a small network three names: floor, cable, something else. Then it has to find the floor in **four rooms that it has never seen**.',
      'Which training is best for that? Write down an order.',
      '**A**  5 pictures from 5 rooms',
      '**B**  20 pictures from 8 rooms',
      '**C**  80 pictures from 8 rooms',
      '**D**  320 pictures from 1 room',
    ],
    `A QUESTION BEFORE THE RESULT (2 min)
Everybody writes down an order with one reason. Collect two or three on the board. The result is on the next slide.

THE SET-UP: our own simulation. A generator makes rooms with other furniture, floors, colours and light. The camera is 0.62 m above the floor. In every picture an extension lead lies in another way. The simulator gives the labels.

THE NETWORK is a small U-Net with 0.9 million numbers. It starts from zero, looks at 1,000 small packets of 8 pictures, and is finished after ${Math.round(N.seconds.small)} seconds on the graphics unit of a laptop. The number of steps is the same for A to D. Only the pictures differ.

ONE OF THE FOUR NEW ROOMS is the living room of this lecture. The network has never seen it.

Do not tell yet that D is the most work: 64 times as many labels as A.`,
  );
  await fig(s, A + 'C3_part1_topic5_mask_rooms.jpg', 'Above four pictures from one room, below one picture from each of eight rooms with other floors, walls and furniture');

  // ──────────────── measure
  s = D.slide(
    'Text left',
    'More rooms help more than more pictures',
    [
      'Each point is one training. The lines go through the middle value of eight.',
      `**One room:** in this room the network is excellent, ${f2(N['rooms/one/320'].same)}. In new rooms it is anywhere between ${N['rooms/one/320'].new.low.toFixed(1)} and ${N['rooms/one/320'].new.high.toFixed(1)}. 64 times as many pictures do not help.`,
      `**Several rooms:** 5 pictures from five rooms give ${f2(N['rooms/eight/5'].new)}, 20 from eight rooms ${f2(N['rooms/eight/20'].new)}.`,
      'So the order was **C, B, A, D**. The most work gave the worst result.',
    ],
    `THE RESULT (3 min)
Compare with the guesses. Then ask: "Why does the test in the same room not warn us?" Because the test pictures show the same floor and the same furniture (see "Keep the test pictures apart").

THE NUMBERS, IoU of the floor in the four new rooms, middle value of eight trainings (smallest to largest):
A, 5 pictures from 5 rooms: ${rng(N['rooms/eight/5'].new)}
B, 20 pictures from 8 rooms: ${rng(N['rooms/eight/20'].new)}
C, 80 pictures from 8 rooms: ${rng(N['rooms/eight/80'].new)}
D, 320 pictures from 1 room: ${rng(N['rooms/one/320'].new)}

IS THE DIFFERENCE REAL? Every training of B has a partner in D with the same random start. B is better in ${wins(N['rooms/eight/20'].new, N['rooms/one/320'].new)} of 8 pairs (${p3(N['tests rooms']['20 of eight against 320 of one'])}). If both ways were equally good, each of the eight differences could just as well have the other sign. There are 256 combinations of signs, and only 2 of them are as clear as this one (C3.G20).
A is better than D in ${wins(N['rooms/eight/5'].new, N['rooms/one/320'].new)} of 8 pairs (${p3(N['tests rooms']['5 of five against 320 of one'])}).
C is better than B in ${wins(N['rooms/eight/80'].new, N['rooms/eight/20'].new)} of 8 pairs (${p3(N['tests rooms']['80 of eight against 20 of eight'])}). We made about a dozen comparisons, so this is only a hint: the order of C and B is not sure. Between 80 and 320 pictures from eight rooms we see no clear difference (${p3(N['tests rooms']['320 of eight against 80 of eight'])}).

EIGHT TRAININGS, eight random starts: other first numbers in the network and other pictures. For the orange points the room changes too, so every orange point at 320 pictures is another room. Is it the room or the start? We trained the eight single rooms once more with another start. The same three rooms were weak again (below 0.25), and two starts in the same room differed by ${Math.max(...N.cross.first.map((v, i) => Math.abs(v - N.cross.second[i]))).toFixed(2)} at most. So the room matters more than the start: with a single room you need luck.

THE GREEN LINE: 5 pictures come from five rooms, one from each. 20 and more come from all eight.

WHAT THIS DOES NOT PROVE: these are simulated rooms, one small network that starts from zero, and one kind of camera. A network that has already learned from millions of pictures may start higher. Whether it does has to be measured for your task. The advice can be tested on every robot: change the room before you take more pictures.

WHAT HAPPENS WITH A FEW PICTURES OF YOUR OWN ROOM? We gave the network of the eight rooms 5 pictures of the living room and trained 5 seconds more. Its floor there rose from ${f2(N['own/eight rooms/0'].floor)} to ${f2(N['own/eight rooms/5'].floor)}. From zero, with the same 5 pictures: ${f2(N['own/zero/5'].floor)}.`,
  );
  await fig(s, A + 'C3_part1_topic5_mask_curves.png', `Chart: IoU of the floor against the number of pictures. Trained in one room, tested there: up to ${f2(N['rooms/one/320'].same)}. Several rooms, tested in new rooms: from ${f2(N['rooms/eight/5'].new)} to ${f2(N['rooms/eight/320'].new)}. One room, tested in new rooms: middle value about ${f2(N['rooms/one/320'].new)}, the single trainings between ${N['rooms/one/320'].new.low.toFixed(1)} and ${N['rooms/one/320'].new.high.toFixed(1)}`, {
    key: 'New floor, new light, new furniture: **change the room before you take more pictures**.',
    src: 'Own simulation, 64 trainings. Several rooms: five rooms for 5 pictures, eight for more',
  });

  s = D.slide(
    'Text left',
    'How good is a mask? Count for each name',
    [
      'A small picture with 40 squares. Three of them have the wrong name: 37 of 40 are right. That is 93%, and it sounds good.',
      'Now count for **each name** alone, as for the boxes: common squares, divided by all squares that have this name in the truth or in the answer.',
      '**Floor:** 23 / (23 + 1 + 2) = **0.88**',
      '**Cable:** 2 / (2 + 2 + 1) = **0.40**',
      'The rare name is the bad one, and the 93% hide it.',
    ],
    `COUNT BY HAND (4 min)
Give the class one minute for the cable before you show the formula. Two squares are cable in both pictures. Two are cable only in the truth: missed. One is cable only in the answer: made up.

THE FORMULA is the IoU of the boxes, now with pixels. IoU = right / (right + missed + made up).

FOUND AND RIGHT: found = 2 of 4 (recall). Right = 2 of 3 (precision). The IoU punishes both mistakes.

MEAN IoU (mIoU) is the average over all names. Tables in papers use it. Here: floor 0.88, cable 0.40, something else 12 / 12 = 1.00, the mean is 0.76. For a robot the mean is not enough: ask for the name that matters.

WE COUNT over all test pictures together and divide once at the end. The average of the IoU of each picture would be another number, because many pictures have almost no cable.

Pixels with the label "I do not know" are not counted.`,
  );
  await fig(s, A + 'C3_part1_topic5_mask_count.png', 'Two grids with 8 by 5 squares: truth and answer. Floor green, cable orange, something else grey. Three squares with a black border are wrong');
  D.card(s, 5.7, 5.0, 7.03, 1.15);
  D.eq(s, 'C3_part1_eq_iouname', 5.85, 5.0, { fs: 19, w: 6.73, h: 1.15 });

  s = D.slide(
    'Title only',
    '97% right, and no cable',
    null,
    `THE TRAP OF THE LARGE NUMBER (3 min)
Show the picture and ask: "This network gives the right name to 97 of 100 pixels. Would you let your robot drive with it?" Then: "Where is the cable?"

THE REASON: the training makes the average mistake small. The cable covers ${pp(N.shares.cable)} of all pixels, the floor ${pp(N.shares.floor)}. If the network says "floor" for every pixel of the cable, the average mistake is still tiny. So it has learned what we asked for.

THE PICTURE is one example: one training, one picture of the living room. In this picture the network has found ${N.examples.plain_small.cable_pixels_found} of the ${N.examples.cable_pixels} pixels of the cable. ${pc(N.examples.plain_small.pixels)} of its pixels are right, and the IoU of the floor is ${N.examples.plain_small.floor.iou.toFixed(2)}.

THE LARGE NUMBERS below are the middle value of eight trainings, each tested with 400 pictures of the four new rooms. Pixels right: ${rng(N['weights/plain/small'].pixels, 3)}. IoU of the floor: ${rng(N['weights/plain/small'].floor)}. IoU of the cable: ${rng(N['weights/plain/small'].iou)}.

THE SAME WITH PEOPLE: a network that says "nobody there" for every picture is right in 99 of 100 pictures, if somebody is in the picture only once in a hundred.

Ask for other rare names that matter: a glass door, a step down, a finger between two parts.

THE LABELS decide too: if people forget the cable in every tenth picture, the network learns to forget it.`,
  );
  await D.fit(s, A + 'C3_part1_topic5_mask_trap.png', 0.6, 1.3, 12.13, 3.45, 'Three pictures of a room with a blue cable on the floor: the picture, the true names with an orange cable, and the answer of the network, which shows green floor without a cable');
  big(s, 0.6, 4.95, 2.85, `${Math.round(100 * N['weights/plain/small'].pixels.median)}%`, 'pixels with the right name', X.OK, 1.35);
  big(s, 3.62, 4.95, 2.85, f2(N['weights/plain/small'].floor), 'IoU of the floor', X.OK, 1.35);
  big(s, 6.64, 4.95, 2.85, f2(N['weights/plain/small'].iou), 'IoU of the cable', X.A, 1.35);
  D.txt(s, 'The cable covers less than 1 of 100 pixels. **Who asks only for the 97% never hears about it.**', { x: 9.66, y: 4.95, w: 3.07, h: 1.35, fontSize: 17, valign: 'middle' });
  D.txt(s, 'Above: one picture, one training. Below: middle value of 8 trainings, 400 pictures of the new rooms.', { x: 0.6, y: 6.38, w: 12.13, h: 0.34, fontSize: 14, color: X.G });

  s = D.slide(
    'Text left',
    'What helps against a rare name?',
    [
      '**1 Larger pictures.** At 1.5 m the cable is 0.7 pixels wide in the small picture and 1.4 in the large one.',
      '**2 Another loss.** The loss is the number that the training makes small. It can count a mistake at the cable three times, or it can ask for the **overlap** of each name.',
      '**3 More pictures with a cable.** A robot can collect them: keep each picture in which it got stuck.',
      `In all these trainings ${Math.round(100 * Math.min(...pixelsAll.map((q) => q.low)))} to ${Math.round(100 * Math.max(...pixelsAll.map((q) => q.high)))}% of the pixels were right. This number hardly shows the progress.`,
    ],
    `HELP FOR A RARE NAME (3 min)
Let the class guess first which of the two helps more, larger pictures or another loss.

THE TABLE: IoU of the cable in the four new rooms, middle value of eight trainings. With the spread:
Every pixel counts the same: small ${rng(N['weights/plain/small'].iou)}, large ${rng(N['weights/plain/large'].iou)}
A mistake at the cable counts three times: small ${rng(N['weights/weight/small'].iou)}, large ${rng(N['weights/weight/large'].iou)}
Plus the overlap loss: small ${rng(N['weights/overlap/small'].iou)}, large ${rng(N['weights/overlap/large'].iou)}
IN PAIRS with the same random start: the overlap loss is better than the plain loss in ${wins(W('overlap/large').iou, W('plain/large').iou)} of 8 pairs with large pictures (${p3(N['tests cable']['plain/large against overlap/large'])}) and in ${wins(W('overlap/small').iou, W('plain/small').iou)} of 8 with small ones (${p3(N['tests cable']['plain/small against overlap/small'])}). Large pictures are better than small ones in ${wins(W('plain/large').iou, W('plain/small').iou)} of 8 pairs with the plain loss (${p3(N['tests cable']['plain/small against plain/large'])}) and in ${wins(W('overlap/large').iou, W('overlap/small').iou)} of 8 with the overlap loss (${p3(N['tests cable']['overlap/small against overlap/large'])}).
All eight trainings of one way learn from the same 320 pictures. Other pictures could give other numbers.

WHY THREE TIMES and not a hundred times? We tried 1, 3, 10, 30 and 100 with other pictures of the training rooms. With 100 the network finds more of the cable, and it makes up much more: too many wrong pixels.

WHAT IT COSTS: a large picture needs ${ms(N.time.large)} on one processor core of our laptop, a small one ${ms(N.time.small)}. The loss costs nothing while driving, it is used only in the training.

${W('plain/large').iou.all.filter((v) => v < 0.02).length} OF THE EIGHT plain trainings with large pictures found almost no cable. With the overlap loss none of ours failed. Eight trainings are no proof that it never happens.

THE OLD WAY of choosing the weights: the rarer a name, the larger its weight (C3.G20).`,
  );
  await D.fit(s, A + 'C3_part1_topic5_mask_help.png', 5.7, 1.35, 7.03, 3.05, 'Four answers for the same floor. Small picture: no cable. Large picture: a cable with gaps. Small with overlap loss: a cable with gaps. Large with overlap loss: an almost complete cable');
  D.table(
    s,
    [
      ['IoU of the cable, new rooms', 'Small picture', 'Large picture'],
      ['Every pixel counts the same', f2(N['weights/plain/small'].iou), f2(N['weights/plain/large'].iou)],
      ['A mistake at the cable counts 3 times', f2(N['weights/weight/small'].iou), f2(N['weights/weight/large'].iou)],
      ['With the overlap loss', f2(N['weights/overlap/small'].iou), `[[k|${f2(N['weights/overlap/large'].iou)}]]`],
    ],
    { x: 5.7, y: 4.55, w: 7.03, colW: [3.83, 1.6, 1.6], fs: 16, rowH: [0.44, 0.44, 0.44, 0.44] },
  );
  src(s, 'Small: 160 × 120, large: 320 × 240 pixels. Above: one example. Table: middle value of 8 trainings', 5.7, 6.45, 7.03);
  D.deeper(s, 'C3.G20', 'Two losses, a training');

  const [both, bothB] = ['use/plain/small', 'use/overlap/large'].map((k) => pc(N[k].pixels.median));
  if (both !== bothB) throw new Error('slide "The number that counts": the two shares are different, change the sentence');
  s = D.slide(
    'Text left',
    'The number that counts: the free distance',
    [
      `Both networks give the right name to **${both}** of the pixels in this room. The robot calculates the free way from their masks.`,
      'Green: the free way with a perfect mask. Orange: the network says that the way is more than 20 cm longer.',
      'Network A does not see the cable. The robot would drive over it.',
      'So measure what the robot **uses**: metres. And count the two mistakes apart. Too long is dangerous, too short only costs time.',
    ],
    `METRES INSTEAD OF PIXELS (3 min)
Point to the orange lines on the left: in these directions the robot believes that it can drive on, until 4 m or until the wall.

HOW WE MEASURED: all 100 pictures of the living room, which neither network had seen. 53 directions in each picture, together ${n0(N.directions.all)}. The truth is the way along the direction until the perfect mask of the floor ends, 4 m at most. The table counts the directions in which this end can be seen well: ${n0(N.directions.cable)} at the cable and ${n0(N.directions.thing)} at furniture or a wall. We left out ${n0(N.directions.beyond_4_m)} directions that are free for 4 m and more, and ${n0(N.directions.near_cable + N.directions.near_thing)} directions in which the end lies at the lower edge of the picture, with fewer than three rows of floor below it.
All values are the middle value of eight trainings. The two pictures are one example: one picture, one training.
Network A is the plain one with the small picture. Network B sees the large picture and was trained with the overlap loss. Right pixels in this room: A ${(100 * N['use/plain/small'].pixels.median).toFixed(1)} percent, B ${(100 * N['use/overlap/large'].pixels.median).toFixed(1)} percent.

MORE THAN 20 CM TOO LONG, at the cable: A ${rng(N['use/plain/small'].cable.too_far, 0, 100)} percent of the directions, B ${rng(N['use/overlap/large'].cable.too_far, 0, 100)} percent. B is better in ${wins(N['use/plain/small'].cable.too_far, N['use/overlap/large'].cable.too_far)} of 8 pairs with the same start (${p3(N['tests use']['plain/small against overlap/large, cable, too_far'])}).
AT THE LOWER EDGE, about 1.1 m in front of the camera, only ${N.directions.near_cable} directions end at a cable. There A is wrong in ${Math.round(100 * N['use/plain/small'].near_cable.too_far.median)} percent and B in ${Math.round(100 * N['use/overlap/large'].near_cable.too_far.median)} percent, so B is weaker there than farther away. Nearer than 1.1 m this camera sees no floor at all: the robot needs its memory or another sensor.
MORE THAN 20 CM TOO SHORT, at furniture and walls: A ${rng(N['use/plain/small'].thing.too_short, 0, 100)}, B ${rng(N['use/overlap/large'].thing.too_short, 0, 100)} percent. Here we see no clear difference (${p3(N['tests use']['plain/small against overlap/large, thing, too_short'])}).

In the picture that you see: A ${N.examples.plain_small.directions_too_far} of 53 directions too long, B ${N.examples.overlap_large.directions_too_far} of 53.

ASK: "Which of the two mistakes would you rather have on a robot that carries soup?" There is no general answer. It is the threshold question of the detector again.

${Math.round(100 * N['use/overlap/large'].cable.too_far.median)} PERCENT ARE STILL TOO MANY for a robot that must not damage a cable. Several pictures from different places and a slower approach help. The best help is outside the robot: keep cables out of the area where it drives. Where a cable has to cross the way, put it under a cable bridge that is made for this load. A wheel that rolls over a bare cable can damage it.

THIS IS NO PROTECTION. Where people are, a separate, tested safety function stops the robot (E3).`,
  );
  await D.fit(s, A + 'C3_part1_topic5_mask_distance.png', 5.7, 1.25, 7.03, 3.55, 'Two networks look at the same room with a cable. Above the line where they see the end of the floor, below the free way from above. Network A has many orange rays that go through the cable, network B has none');
  D.table(
    s,
    [
      ['More than 20 cm wrong in ...', 'Network A', 'Network B'],
      ['Cable in the way: distance too long', `[[a|${pc(N['use/plain/small'].cable.too_far.median)}]]`, `[[k|${pc(N['use/overlap/large'].cable.too_far.median)}]]`],
      ['Furniture or wall: distance too long', pc(N['use/plain/small'].thing.too_far.median), pc(N['use/overlap/large'].thing.too_far.median)],
      ['Furniture or wall: distance too short', pc(N['use/plain/small'].thing.too_short.median), pc(N['use/overlap/large'].thing.too_short.median)],
    ],
    { x: 5.7, y: 4.9, w: 7.03, colW: [3.83, 1.6, 1.6], fs: 15, rowH: [0.37, 0.37, 0.37, 0.37] },
  );
  src(s, 'Above: one picture, one training. Table: middle value of 8 trainings, 100 pictures', 5.7, 6.45, 7.03);

  s = D.slide(
    'Title only',
    'From the mask to the action',
    null,
    `FOUR STEPS BEFORE THE WHEELS (3 min)
Show only the four pictures first. Ask: "What does the network call floor in the third picture?" The yellow box.

LIGHT: the computer multiplied the pixel values by one half, one quarter and one eighth and added the noise of a camera. A real dark room has more noise, so this is a friendly test. The network got exactly the pictures that you see. The numbers under them belong to these four pictures and to one training. Over all 100 pictures of the living room, middle value of eight trainings, the IoU of the floor is: full light ${f2(N['light/1.0'])}, one half ${f2(N['light/0.5'])}, one quarter ${f2(N['light/0.25'])}, one eighth ${f2(N['light/0.125'])}. (In our one picture the value with half the light is even a little higher than with full light. One picture can do this by chance.) In the training the light went down to 60 percent only. The network does not say that it is too dark. The robot has to notice this itself: the average brightness of the picture is one line of code.

METRES: a mask has no distance. Either the floor is the ruler (first slide of this block), or a depth camera gives a distance for every pixel of the mask, and we take the median ("From a box to a place").

TIME: our small network needs ${ms(N.time.small)} on one core for one picture, with the large picture ${ms(N.time.large)}. At 1 m/s that is 1 cm and 3 cm of driving, and the camera needs time too. Use the place where the robot was when the picture was taken.

FLICKER: every picture is answered alone, so a pixel can change its name 20 times per second. A simple rule: the way counts as free only if three pictures in a row say so. If a single picture says "something is there", drive more slowly at once.

NO PROTECTION: whatever the mask says, a separate, tested safety function stops the robot in front of people (E3).

NEXT: the exercise of this week.`,
  );
  await D.fit(s, A + 'C3_part1_topic5_mask_light.png', 0.6, 1.3, 12.13, 2.56, 'The same room with full light, one half, one quarter and one eighth of the light. With one half the green mask of the floor is almost the same. With one quarter it covers the yellow box and loses pieces. With one eighth it is gone');
  ['1.0', '0.5', '0.25', '0.125'].forEach((g, i) => D.txt(s, `${i ? '' : 'IoU of the floor in this picture: '}**${N.examples['light_' + g].floor.iou.toFixed(2)}**`, { x: 0.6 + i * 3.07, y: 3.9, w: 2.95, h: 0.36, fontSize: 14.5 }));
  [
    ['Metres', 'The floor as a ruler, or the median of the depth inside the mask.', X.S],
    ['Time', `${ms(N.time.small)} for a small picture, ${ms(N.time.large)} for a large one. The robot drives on meanwhile.`, X.P],
    ['Flicker', '“Free” only after three pictures in a row. “Something is there” counts at once.', X.T],
    ['Light', 'The network does not say that it is too dark. Measure the brightness first.', X.A],
  ].forEach((q, i) => {
    const x = 0.6 + i * 3.07;
    D.card(s, x, 4.4, 2.92, 1.5);
    D.txt(s, q[0], { x: x + 0.18, y: 4.46, w: 2.6, h: 0.4, fontSize: 18, bold: true, color: q[2] });
    D.txt(s, q[1], { x: x + 0.18, y: 4.86, w: 2.6, h: 1.0, fontSize: 15 });
  });
  D.txt(s, 'A mask protects nobody. In front of people a separate, tested safety function stops the robot (E3).', { x: 0.6, y: 6.05, w: 12.13, h: 0.4, fontSize: 17.5 });
};
