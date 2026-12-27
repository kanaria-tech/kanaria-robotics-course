// Lecture A3, part 2: Can you trust a number?
// Main part for newcomers, "Go deeper" (A3.G11 to A3.G19) at the end; A3.G1 to A3.G10 are in part 1.
// One number goes through the whole lecture: distance = 0.59. The model behind it is A3/A3_part2_model.py.
// Every number is computed in A3/A3_part2_numbers.py, in the script of the picture, or comes from the source on the slide.
// Pictures: A3/A3_part2_running_example_figures.py, A3_part2_bus_calibration_time_figures.py, A3_part2_animations_2d.py,
//           A3_part2_camera_calibration_pictures.py, A3_part2_go_deeper_figures.py. Exercise: A3_part2_webots_experiments.py
const fs = require('fs'),
  path = require('path');
const NAME = 'Can you trust a number?';
const H = require('../lib/head.js')('A3', NAME, 2, 'A3_part2_title_picture.jpg');
const { D, pres, X, A, G, S, md, fa, tb, src, cap, opener, big, box, lines, HX, cites, formula, fig } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'A3_part2_chart_data.json'), 'utf8'));
const EQ = 'A3_part2_eq_';
const text = (s, t, x, y, w, h, fontSize, o = {}) => D.txt(s, t, { x, y, w, h, fontSize, ...o });
// one key sentence in a card over the full width
const key = (s, t, y = 5.75, h = 0.85, fs = 19) => (D.card(s, 0.6, y, 12.13, h), text(s, t, 0.85, y, 11.6, h, fs, { valign: 'middle' }));
// the bar with the parts of the missing nine centimetres
const balance = (s, file, alt, y = 2.45) => D.img(s, A + file, 0.6, y, 12.13, (12.13 * 390) / 1860, alt);

// Before saving: f_x becomes f with a small x below the line, and a number stays on one line with its unit.
const UNIT = /(\d) (?=(?:mm|cm|m|ms|µs|s|Hz|g|V|mV|km\/h|m\/s²?|°C|ppm|bits?|bytes?)(?![\wµ]))/g;
const SUB = /(?<![\w/])([A-Za-zω])_([A-Za-z]+|\d)(?!\w|\.\w)/g;
const polish = (v) => {
  if (Array.isArray(v)) {
    const isRun = (r) => r && typeof r === 'object' && typeof r.text === 'string' && !/Cour|Consol|Mono/i.test((r.options || {}).fontFace || '');
    return v.flatMap((r) => {
      if (!isRun(r)) return [r && typeof r === 'object' && Array.isArray(r.text) ? Object.assign(r, { text: polish(r.text) }) : r];
      const t = r.text.replace(UNIT, '$1\u00a0'),
        parts = [];
      let i = 0;
      for (const m of t.matchAll(SUB)) {
        parts.push([t.slice(i, m.index) + m[1], false], [m[2], true]);
        i = m.index + m[0].length;
      }
      if (i < t.length || !parts.length) parts.push([t.slice(i), false]);
      return parts.map(([text, sub], k) => {
        const options = { ...r.options };
        if (sub) options.baseline = -400; // times 50: 20% below the line
        if (k < parts.length - 1) delete options.breakLine;
        return { ...r, text, options };
      });
    });
  }
  return v;
};
const polishAll = () =>
  pres.slides.forEach((sl) =>
    sl._slideObjects.forEach((o) => {
      if (Array.isArray(o.text) && o._type !== 'notes') o.text = polish(o.text);
      if (o.arrTabRows) o.arrTabRows.forEach((row) => row.forEach((c) => Array.isArray(c.text) && (c.text = polish(c.text))));
    }),
  );

(async () => {
  let s;
  // ════════════════ opening
  D.section('Opening', '');

  D.slide(
    'Opening',
    NAME,
    ['Introduction to Robotics, lecture A3, part 2', 'Sampling, buses, calibration, time, data sheets', 'Adana Alparslan Türkeş Science and Technology University'],
    `WELCOME (2 min)
The picture shows what this lecture is about: on the left a noisy voltage from the real world, on the right steps with neat numbers. The numbers look trustworthy. They are not more trustworthy than the voltage.

Ask: "What was lost on the way from left to right?" Some of the noise. But also everything that happened between two dots, and everything smaller than one step.

HOW A3 IS DIVIDED
Part 1: which senses a robot has and how each of them is fooled (A3.1, A3.2, A3.7, A3.8).
Part 2, this deck: how a signal becomes a number, and what to check before the robot acts on it (A3.3 to A3.6, and A3.9).

TWO LAYERS
The slides up to "Sources" are for everybody. The slides after "Go deeper" (A3.G11 to A3.G19) are for readers who want the formulas, the limits and the literature. A violet button at the bottom of a slide jumps there, and a violet button brings you back.

Every topic is a separate PowerPoint section and can be hidden or moved.`,
  );

  s = D.slide(
    'Title only',
    'Five questions for part 2',
    null,
    `ROADMAP (2 min)
Total: about 240 minutes: 200 for the five topics and 40 for the opening, the exercise and the questions at the end. Suggested split over two sessions of two hours: first the opening, A3.3 and A3.4, then the rest.

SHORT VERSION (100 minutes): the opening; A3.3 without the slides on steps; from A3.4 the two CAN slides about waiting, the table and the two bytes; from A3.5 the targets, the offset of our sensor and the two degrees; A3.6 up to the time stamp, then the last slide; from A3.9 the task and the chair leg. This is enough for the exercise.

THE RED THREAD: one number, 0.59. It is 9 cm too large. Each topic explains a part of the 9 cm or shows where the number could have been spoiled. The bar with the four parts comes back after A3.3, A3.5 and A3.6. The exercise has the same sensor with the same mistakes.

FOR LATER LECTURES: A6 (feedback) and C3 (estimation) need three things from today: noise and the square root of N, the delay of a filter, and error = speed x delay.`,
  );
  H.roadmap(s, [
    ['A3.3', 'What happens between two measurements?', 'Sampling, steps, noise, and filters that cost time', '55 min', X.A],
    ['A3.4', 'How does the number reach the computer?', 'Wires, waiting times, bytes, and the driver', '40 min', X.S],
    ['A3.5', 'Is it the right number?', 'Offset and scale, lenses, where a sensor sits', '35 min', X.T],
    ['A3.6', 'When was it true?', 'Delay, time stamps, clocks', '40 min', X.G],
    ['A3.9', 'What does the data sheet say, and what is missing?', 'Reading a data sheet and defending a choice', '30 min', X.INK],
  ]);

  D.courseMap(
    'A3',
    `COURSE MAP (1 min)
A3 is the "sense" in sense, think, act. Part 1 introduced the sensors. Today we follow the number from the sensor into the program.

Later lectures build on it: A6 asks how much delay a controller can bear, C3 combines a movement model with noisy measurements, C4 builds maps in which a wrong time stamp bends a wall.`,
  );

  s = D.slide(
    'Text left',
    'The program says 0.59, the tape measure says 0.50',
    [
      'The **meal robot** from part 1 rolls to the serving counter at 0.5 m/s. It should stop 10 cm before it.',
      'In its program there is one line: **distance = 0.59**. We hold a tape measure beside it in the same moment: 0.50 m.',
      'The sensor is not broken. Nothing in the program is misspelt. Still the number is 9 cm too large.',
      'The robot acts on it and stops 1 cm before the counter.',
    ],
    `THE STORY OF THE LECTURE (3 min)
Let the animation run once without words. The number in the red field is what the program calculates, the number in the yellow field is the truth.

Ask: "How would you repair this?" Many will say: subtract 9 cm. Good first idea. Write it on the board and come back to it at the end: with half the speed the error is another one, and the correction is wrong again. The same mistake is an experiment in the exercise.

THE NUMBERS: the robot brakes with 2 m/s², so it needs 6.25 cm to stop from 0.5 m/s. The program starts to brake when it believes that 10 cm + 6.25 cm are left. In reality 9 cm less are left. So the robot stops 1 cm before the counter.

This is a simulation. The sensor in it is the one of the exercise: noise 15 mm, now and then a speck of dust, 60 thousandths of a second late, and it shows 35 mm too much. We chose one drive that stops at 1 cm. Other drives with the same sensor stop at other places, because 85 mm of the error are always there at this speed and the rest is chance: on average 16 mm before the counter, and about 3 of 100 hit it (2,000 drives calculated).`,
  );
  await fig(s, G + 'A3_part2_opening_counter.gif', 'Animation: a robot with a shelf of trays drives to a counter; the program reports 0.59 m while the tape measure shows 0.50 m, and the robot stops one centimetre before the counter', {
    key: 'Which of the two numbers do you trust, and **where do the 9 cm come from?**',
  });

  s = D.slide(
    'Text top',
    'Eight stations between the counter and the program',
    ['Behind “distance = 0.59” lies a chain. At each station the number can become **a little wrong** or **a little old**. Today we walk along this chain.'],
    `THE CHAIN (4 min)
Follow one measurement.

COUNTER: at the moment of the measurement the counter is a certain distance away.
SENSOR: light comes back and becomes a voltage. Noise, dust and an offset enter here.
CONVERTER: the voltage becomes a whole number. What lies between two samples is lost, and everything smaller than one step.
WIRE: the number travels as two bytes, here 4E and 02. It may have to wait.
DRIVER: a small program turns the bytes into metres. Wrong order of the bytes, wrong sign, wrong unit.
FILTER: the program takes the middle one of nine values. Calmer, but older.
CALIBRATION: subtract what the sensor always shows too much. In our robot this step is missing.
VARIABLE: 0.59, and it describes the past.

Orange stations are hardware, violet ones are software. We can improve the violet ones without buying anything.

Ask: "At which station could a neural network help?" At the last ones, for filtering and correcting. It cannot bring back what the converter never measured.`,
  );
  {
    const st = [
      ['Counter', 'the truth', X.DK, ''],
      ['Sensor', 'light becomes a voltage', X.A, 'noise, offset'],
      ['Converter', '590 steps', X.A, 'A3.3'],
      ['Wire', 'two bytes: 4E 02', X.A, 'A3.4'],
      ['Driver', '0.590 m', X.T, 'A3.4'],
      ['Filter', 'the middle one of nine', X.T, 'A3.3'],
      ['Calibration', 'missing!', X.T, 'A3.5'],
      ['Variable', '0.59', X.DK, 'how old?  A3.6'],
    ];
    st.forEach((r, i) => {
      const row = Math.floor(i / 4),
        x = 0.6 + (row ? 3 - (i % 4) : i % 4) * 3.14,
        y = 2.4 + row * 2.15;
      box(s, r[0], r[1], x, y, 2.71, 1.05, r[2], { fs: 19, fs2: 15 });
      if (r[3]) text(s, r[3], x, y + 1.12, 2.71, 0.32, 15, { color: X.G, align: 'center' });
      if (i % 4 < 3)
        row
          ? D.line(s, x - 0.05, y + 0.52, x - 0.39, y + 0.52, { arrow: true, w: 2.5, color: X.INK })
          : D.line(s, x + 2.75, y + 0.52, x + 3.09, y + 0.52, { arrow: true, w: 2.5, color: X.INK });
    });
    D.line(s, 0.6 + 3 * 3.14 + 2.55, 3.5, 0.6 + 3 * 3.14 + 2.55, 4.5, { arrow: true, w: 2.5, color: X.INK });
  }
  text(s, 'Orange: hardware. Violet: software, which we can improve without buying anything.', 0.6, 6.2, 12.1, 0.4, 17);

  s = D.slide(
    'Text top',
    'Nine centimetres, and we want to explain all of them',
    ['The number is 90 mm too large. The error has **four parts**, and each part has another cause. By the end of the lecture every field of this bar has a name.'],
    `THE BAR (2 min)
Black is the truth, 500 mm. It is drawn shorter than it should be, so that the four parts are large enough to see. The four parts are drawn to scale among themselves.

Let the students guess: which of the stations of the last slide could be the largest part? Write the guesses on the board. The bar comes back three times.

Why not correct the 90 mm in one step? Because two of the four parts change with the speed of the robot, one changes with every measurement, and only one always stays the same. Each cause needs its own correction.`,
  );
  balance(s, 'A3_part2_opening_balance.png', 'A bar: the truth of 500 mm and four fields with question marks, together 90 mm too much, the program says 590');
  key(s, 'Some parts change with the speed, one changes with every measurement, one always stays the same. **So one single correction cannot work.**', 5.35, 1.1);

  // ════════════════ A3.3
  D.section('A3.3 Signals', 'A3.3');

  s = opener(
    'A3.3',
    'What happens between two measurements?',
    ['The world changes all the time. A computer looks only now and then, and it knows only whole numbers.'],
    'About 55 minutes',
    `OPENER (1 min)
The fast teal wave is reality. The orange dots are the moments when the computer looks. The orange curve is what the computer sees. All dots lie on both curves. No single measurement is wrong, and the result is completely wrong.

Ask: "How could the computer notice it?" From the dots alone it cannot.`,
  );
  await D.fit(s, G + 'A3_part2_slide04_topic3_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a fast wave is sampled at orange dots, which form a slow wave');

  s = D.slide(
    'Text left',
    'Why wheels turn backwards in films',
    [
      'You have seen it in films: the car drives forwards, and its wheels turn slowly backwards.',
      'Here the wheel turns 9 times per second to the left. The camera takes 10 pictures per second. From one picture to the next the wheel makes nine tenths of a turn.',
      'In the pictures this looks the same as **one tenth of a turn to the right**.',
      'This is called **aliasing**: a fast movement appears as a slow one that does not exist.',
    ],
    `ALIASING (3 min)
Let the animation run. First look only at the left wheel, then only at the right one. The orange spoke is the reference.

Calculation: 9 turns/s divided by 10 pictures/s = 0.9 turns per picture = 324 degrees to the left = 36 degrees to the right.

DEMONSTRATION: point a phone camera at a fan, or at a cheap LED lamp. Some of these lamps flicker 100 times per second (twice the 50 of the mains). The camera reads the picture line by line, so the flicker makes stripes, and with 30 or 60 pictures per second they seem to move slowly. Lamps with better electronics show nothing.

WHERE ROBOTS MEET IT
- An encoder that makes more than half a turn between two looks: the direction or the number of turns can be read wrongly (part 1). Between half a turn and a full one it seems to go backwards. After one turn and a bit it seems to have made only the bit.
- A propeller vibrates 200 times per second and the program looks 180 times: it sees a swinging of 20 per second, and the controller fights something that does not exist.
- The thin pole in the exercise of part 1: at 2 m/s the cart moved 32 mm between two measurements, and the laser missed it.

Can software repair it afterwards? No. Both movements give exactly the same pictures.`,
  );
  await fig(s, G + 'A3_part2_slide05_topic3_wheel.gif', 'Animation: a wheel turns quickly to the left, the pictures of the camera show it turning slowly to the right', {
    key: '324° to the left and 36° to the right give **the same picture**. No software can tell them apart afterwards.',
  });

  s = D.slide(
    'Text left',
    'The rule: look more than twice as often',
    [
      'A wave has a hill and a valley. Whoever wants to recognise it needs more than two looks per wave.',
      'This is the **sampling theorem**. One look is a **sample**. The number of samples per second is the **sampling rate**, f_sample, in hertz (Hz).',
      'In the picture the wave comes 9 times per second and we look 10 times. The rule asks for more than 18.',
      'The samples (black) lie on a wave that comes once per second.',
    ],
    `SAMPLING THEOREM (3 min)
The picture is the case of the wheel: 9 Hz, sampled at 10 Hz. The false frequency is the distance to the nearest multiple of the sampling rate: |9 - 10| = 1 Hz.

THE FORMULA: f_signal is the fastest wave in the signal, f_sample is how often we look. Both in hertz, that is "per second". Shannon published the theorem in 1949; Nyquist and others had the idea before.

Let the class calculate: "A drone vibrates 190 times per second. The program reads the sensor 200 times per second. What does it see?" 10 per second. "Is that dangerous?" Yes, because the real movements of a drone are in this range too, and the controller reacts to them.

"More than twice" is the limit of the mathematics. EXACTLY twice is not enough: if all looks fall on the moments when the wave passes through zero, every sample is 0, and the wave is gone. How much one takes in practice comes in two slides.`,
  );
  await fig(s, A + 'A3_part2_slide06_topic3_alias.png', 'A wave of 9 per second sampled 10 times per second: the samples lie on a wave of 1 per second', {});
  formula(s, EQ + 'nyq', ['[[s|f_sample]]: how often we look', '[[a|f_signal]]: the fastest wave in the signal'], 5.7, 4.75, 7.03, 1.4, { fs: 26, size: 16 });
  src(s, `${cites('shannon1949')}.`, 5.7, 6.4, 7.03);
  D.deeper(s, 'A3.G11', 'The folded spectrum');

  s = D.slide(
    'Text left',
    'Filter before sampling, afterwards it is too late',
    [
      'A drone moves slowly, and its motors make it vibrate 190 times per second. We only want the slow movement.',
      'We look 200 times per second. The vibration comes back as a **false swing**, ten times per second.',
      'A filter in the program cannot help much: it cannot tell the false swing from a real one.',
      'A small electric filter **in front of** the converter removes the vibration while it is still fast.',
    ],
    `THE FILTER BEFORE THE CONVERTER (3 min)
Go through the three rows from top to bottom. The dashed line is the real, slow movement in all three.

Row 1: no filter. Row 2: a mean of nine values, calculated in the program after sampling. 70% of the false swing is left. Row 3: a filter in front of the converter. The vibration is reduced to a fifth of a percent before the computer sees it. The curve is a little late; that is the subject of the second half of this topic.

This filter is called an anti-aliasing filter. In modern sensors it is on the chip, and it has a setting in a register. If one sets it to "off" to get faster data, the first row is what one gets.

IN OUR ROBOT the distance changes slowly: 5 mm between two measurements at 0.5 m/s. Nothing is folded here. So sampling is not one of the four parts of our 9 cm. We had to check it.

LINK TO MACHINE LEARNING: a network that makes a picture smaller by leaving out every second pixel samples too. Without smoothing before it, small shifts of the picture change the answer (Zhang, 2019).`,
  );
  await fig(s, A + 'A3_part2_topic3_filter_before.png', 'Three curves: without a filter a false swing, with a filter in software most of the swing remains, with a filter in front of the converter the slow movement remains', {});
  src(s, `Our simulation: vibration 190 Hz, 200 samples per second. Networks: ${cites('zhang2019')}.`, 5.7, 6.05, 7.03);
  D.deeper(s, 'A3.G11', 'How strong a filter?');

  s = D.slide(
    'Text left',
    'How often is often enough?',
    [
      'First ask: **what is the fastest change that matters here?** Then look about **ten times** as often.',
      'Our sensor measures 100 times per second. At 0.5 m/s the robot moves **5 mm** between two measurements. That is fine for stopping at a counter.',
      'Each sensor has its own rhythm. A3.6 brings them together.',
    ],
    `CHOOSING A RATE (3 min)
"Ten times" is a rule of thumb for control and for looking at curves, not a law. With exactly two samples per wave one can prove things, but one cannot see the shape.

Work out one row with the class. A joint of an arm changes its speed within some hundredths of a second. 1,000 samples per second give some dozens of samples during the change.

The battery does not change within a second. Reading it 1,000 times per second would only fill the wire (A3.4).

More is not free: more data on the wire, more work for the computer, and each single value may be noisier because the sensor had less time to collect light.

The rates in the table are typical values, an own selection. The laser scanner is the LDS-03 of the TurtleBot3, 10 turns per second.`,
  );
  D.table(
    s,
    [
      ['What is measured', 'Samples per second', 'Because'],
      ['**Motor current**', '10,000', 'changes within 0.001 s'],
      ['**Joint angle**', '1,000', 'changes within some 0.01 s'],
      ['**Our distance sensor**', '100', '5 mm of driving in between'],
      ['**Laser scanner**', '10 turns', 'it has to turn once'],
      ['**Battery voltage**', '1', 'falls over hours'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 1.75, 3.08], fs: 16, rowH: [0.5, 0.65, 0.65, 0.65, 0.65, 0.65] },
  );
  D.card(s, 5.7, 5.4, 7.03, 0.95);
  text(s, '**Rule of thumb:** ten samples during the fastest change that matters.', 5.95, 5.4, 6.55, 0.95, 18, { valign: 'middle' });
  src(s, `Typical values. Laser scanner: ${cites('lds03_manual')}.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'A computer only knows steps',
    [
      'The **converter** measures a voltage and gives a whole number. (Its short name is ADC, analogue-to-digital converter.)',
      'A **bit** is 0 or 1. With 3 bits there are 2 × 2 × 2 = 8 different numbers. In the chart the smooth voltage becomes a staircase with 8 steps.',
      'Two voltages on the same step give the same number. The difference between them is lost.',
      'Each additional bit makes the steps **half as high**.',
    ],
    `QUANTISATION (3 min)
The chart: 3 bits, 5 volts, 8 steps of 0.625 volts. Follow the curve with a finger: where the voltage is steep, the number jumps often; at the hill it stays on one step for a long time, although the voltage changes.

A real converter has 10, 12 or 16 bits: 1,024, 4,096 or 65,536 steps.

EXAMPLE to calculate together: 10 bits and 5 volts give steps of 4.9 thousandths of a volt. The common temperature sensor LM35 gives 10 thousandths of a volt per degree. So one step is half a degree. If the program prints 21.48 degrees, the last digits come from the calculation.

A better choice for this sensor: its voltage never goes above 0.5 V in a room, so set the converter to a range of 1 V. The same 1,024 steps are then five times as fine.`,
  );
  lines(
    s,
    J.adc.t,
    [
      ['Voltage', J.adc.v, 's'],
      ['What the computer gets, 3 bits', J.adc.q, 'a'],
    ],
    5.7,
    1.35,
    7.03,
    3.9,
    { title: 'Volts', xt: 'Time (s)', xu: 0.2, lo: 0, hi: 5, unit: 1, alt: 'Line chart: a smooth voltage and its staircase version with eight steps' },
  );
  D.card(s, 5.7, 5.4, 7.03, 0.95);
  text(s, 'Example: 10 bits on 5 V are steps of 4.9 mV. For a common temperature sensor that is **half a degree**.', 5.95, 5.4, 6.55, 0.95, 17, { valign: 'middle' });
  src(s, `Temperature sensor with 10 mV per degree: ${cites('lm35_datasheet')}.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Text left',
    'Our sensor counts millimetres',
    [
      'The converter of our distance sensor has 12 bits, so it can give 4,096 different numbers. They are spread over 4,096 mm.',
      'One step is **1 mm**. The number 590 means 590 mm.',
      'Would a better converter help our robot? The noise of the sensor is **15 mm**, fifteen steps. The steps are not the problem.',
    ],
    `STEPS OF OUR SENSOR (3 min)
The formula: range divided by 2 to the power of the number of bits.

Let the students fill in the table before you show it: every two bits make the step four times smaller.

The table answers a question that one meets in every catalogue: "16 bits" sounds better than "12 bits". It helps only if the noise is not larger than the step. Here the noise is 15 times larger than the step, so the additional bits would count noise.

So the steps are not one of the four parts of our 9 cm either. The rounding is half a millimetre at most.

The sensor of this lecture is a model. Its range of trust is 0.02 to 3 m (its data sheet comes in A3.9); the converter goes a little further.`,
  );
  formula(s, EQ + 'step', '', 5.7, 1.35, 7.03, 1.35, { fs: 24 });
  D.table(
    s,
    [
      ['Converter', 'Different numbers', 'One step', 'Compared with 15 mm of noise'],
      ['8 bits', '256', '16 mm', '[[a|as large as the noise]]'],
      ['10 bits', '1,024', '4 mm', 'smaller'],
      ['**12 bits**', '**4,096**', '**1 mm**', '[[k|does not matter any more]]'],
      ['16 bits', '65,536', '0.06 mm', 'counts noise'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [1.25, 1.75, 1.2, 2.83], fs: 16, rowH: [0.68, 0.48, 0.48, 0.48, 0.48] },
  );
  D.card(s, 5.7, 5.75, 7.03, 0.85);
  text(s, 'Finer steps help only as long as the step is **larger than the noise**.', 5.95, 5.75, 6.55, 0.85, 18, { valign: 'middle' });
  D.deeper(s, 'A3.G12', 'When noise helps');

  s = D.slide(
    'Text left',
    'How many digits can you believe?',
    [
      'A colleague prints the mean of some measurements: **0.590312 m**. That looks very exact.',
      'The noise of one measurement is 15 mm. In a mean of nine values 5 mm are left. So already the third digit after the point changes from one mean to the next.',
      'The digits after it come from a division in the computer. Nothing measured them.',
      'So write **0.59 m**. If somebody needs more, write the uncertainty with it.',
    ],
    `DIGITS (2 min)
Ask: "How many of these digits did the sensor really measure?" In a mean of nine values two after the point, and the third one is unsure by 5. In a single measurement, with 15 mm of noise, already the second digit is unsure.

A number of digits is a statement about precision. In reports: as many digits as the noise allows, and one more at most.

A calculation with 0.590312 is fine, the computer does not mind. The rule is for numbers that people read and decide on.

How to write the uncertainty is in A3.G19, at the end of the lecture: 505 mm with 16 mm of uncertainty.`,
  );
  await fig(s, A + 'A3_part2_topic3_digits.png', 'The number 0.590312 m: the digits 0.59 come from the sensor, the next digit is decided by noise, the last three are made by the arithmetic', {});
  big(s, 5.7, 3.85, 3.4, '0.59 m', 'this fits a noise of 5 mm', X.OK, 1.45);
  big(s, 9.33, 3.85, 3.4, '0.590312 m', 'this promises too much', X.A, 1.45);

  s = D.slide(
    'Text top',
    'Four ways to be wrong',
    ['The true value is 50 in all four charts. **Averaging helps only against the first error.** So look at the data before you choose a filter.'],
    `KINDS OF ERRORS (4 min)
Ask for each chart: "Does averaging help?"

NOISE: random, up and down. Averaging helps.
OFFSET: always the same amount too much. The mean of many values is wrong by the same amount. Calibration helps (A3.5).
DRIFT: an offset that wanders, often with the temperature. Calibrate again and again, or use a second sensor. This was the gyroscope of part 1.
OUTLIERS: single values that have nothing to do with the truth: dust, a reflection, a loose contact. The mean suffers, the median does not.

OUR NUMBER 0.59: its sensor has noise, an offset and outliers. It has no drift.

LINK TO MACHINE LEARNING: the mean belongs to the squared error, the median to the absolute error. A network that is trained with the squared error is pulled by outliers in the same way.`,
  );
  {
    const nz = [
      ['white', 'Noise', 'averaging helps', 'a', X.A],
      ['off', 'Offset', 'calibrate', 't', X.T],
      ['drift', 'Drift', 'calibrate again and again', 's', X.S],
      ['spike', 'Outliers', 'use the median', 'p', X.INK],
    ];
    nz.forEach((r, i) => {
      const x = 0.6 + (i % 2) * 6.18,
        y = 2.15 + Math.floor(i / 2) * 2.33;
      D.card(s, x, y, 5.95, 2.2);
      text(s, r[1], x + 0.2, y + 0.15, 1.5, 0.4, 19, { bold: true, color: r[4] });
      text(s, r[2], x + 0.2, y + 0.62, 1.5, 1.2, 16);
      lines(
        s,
        J.noise.t,
        [
          ['measured', J.noise[r[0]], r[3]],
          ['true', J.noise.true, 'i'],
        ],
        x + 1.7,
        y + 0.04,
        4.2,
        2.12,
        { bare: true, xu: 0.5, x1: 1.2, lo: 35, hi: 60, unit: 5, ls: 2, alt: r[1] + ': measured values around the true value of 50' },
      );
    });
  }

  s = D.slide(
    'Text left',
    'Look first: the robot stands still for ten seconds',
    [
      'Before we write any filter, we put the robot exactly 500 mm before a wall and record 1,000 values.',
      '**The hill:** most values lie close together. Their spread, the **standard deviation** σ (say “sigma”), is 15 mm: about two of three values are closer to the middle than this.',
      '**The hill is too high.** It lies around 535 mm.',
      '**The dust:** 35 of the 1,000 values are far too short. Light came back from a speck of dust.',
    ],
    `RAW DATA (4 min)
On the left the values over time, on the right the same values as a histogram: how many values fall into each range.

Give the students 30 seconds to say what they see. Three of the four errors of the last slide are here: noise (the width of the hill), an offset (the hill is not at 500), outliers (the red dots).

STANDARD DEVIATION: subtract the middle from each value, square, take the mean, take the root. For a bell-shaped hill 68% of the values lie within one sigma and 95% within two. Without the dust it is 15 mm here. With the dust values in the calculation it would be 67 mm. This is why one looks at the picture first.

ADVICE FOR EVERY PROJECT: let the robot stand still, record, and draw. It takes five minutes. In C3 the same recording gives a number for the Kalman filter: how much it may trust the sensor.

Our simulation, with the same sensor as in the exercise. The students make the same recording there with one switch, "calibrate".`,
  );
  await fig(s, A + 'A3_part2_topic3_standing_still.png', '1,000 distances over ten seconds at a true distance of 500 mm: most lie in a band around 535 mm, a few red ones between 50 and 400 mm; beside it a histogram', {
    key: 'Noise, an offset and dust: **three errors in one picture**.',
  });

  s = D.slide(
    'Text left',
    'The mean makes the noise smaller',
    [
      'Noise goes up and down by chance. In a **mean** of several values the ups and downs partly cancel.',
      'With 4 values the noise is half as large, with 9 values a third, with 100 values a tenth. It falls with the **square root** of the number of values.',
      'So the first values help most. From 9 to 41 values the noise falls only from 5 to 2.3 mm.',
      'This works only if each value has its own, new noise.',
    ],
    `THE SQUARE ROOT OF N (3 min)
The formula: sigma is the noise of one value, N the number of values, sigma_mean the noise of the mean.

Let the class calculate for 25 values: 15 / 5 = 3 mm.

WHY A ROOT? The errors are added. Random errors partly cancel, so their sum grows with the root of N and not with N. Divided by N, 1 over root N is left. Throw 9 coins and count the heads: the result is seldom far away from half.

THE CONDITION: the values must be independent. If a lamp flickers slowly and disturbs 50 values in the same way, their mean has the same error. A3.G13 shows the difference.

The mean over the last N values that moves along with the data is called a moving average.

This law comes back: in C3, and in D3, when one counts how often a robot succeeds.`,
  );
  lines(s, J.avg.n, [['Noise of the mean', J.avg.s, 'a']], 5.7, 1.35, 7.03, 3.75, {
    title: 'Noise of the mean, in mm',
    xt: 'Number of values in the mean',
    x0: 0,
    x1: 50,
    xu: 10,
    lo: 0,
    hi: 16,
    unit: 4,
    alt: 'Curve: the noise of the mean falls from 15 mm with one value to 5 mm with nine and 2 mm with fifty values',
  });
  formula(s, EQ + 'avg', ['[[a|N]]: number of values', '**σ**: noise of one value'], 5.7, 5.25, 7.03, 1.35, { fs: 22, size: 16, split: 4.6 });
  D.deeper(s, 'A3.G13', 'When √N fails');

  s = D.slide(
    'Text left',
    'The median ignores a speck of dust',
    [
      'These are the last nine values of our sensor. One of them hit a speck of dust: **241 mm**.',
      'The mean adds all nine values and is pulled down to 551 mm.',
      'The **median** sorts the values and takes the one in the middle: **590 mm**. The dust value goes to the end of the row, and its size does not matter.',
      'This is where our number comes from: 0.59 is a median of nine values.',
    ],
    `THE MEDIAN BY HAND (4 min)
The robot was driving while these nine values were measured, one every 10 ms, at 0.5 m/s. So the true distance fell by 5 mm from one value to the next. When the program prints its number, the counter is 500 mm away.

Let the students do it on paper before the animation sorts the bars: 597, 612, 590, 241, 603, 566, 592, 574, 581.
Sorted: 241, 566, 574, 581, 590, 592, 597, 603, 612. The fifth is 590.
Mean: 4956 / 9 = 551.

Ask: "What if the dust value were 100 and not 241?" The median stays at 590, the mean falls to 535.

LIMIT: with five or more dust values among nine the median fails, too. So a median works against single wrong values, not against a dirty window in front of the sensor.

Against pure noise the median is a little worse than the mean: with nine values 6 mm are left, the mean leaves 5 mm. That is what the safety against dust costs.

"The middle of nine" is also a majority vote. For a contact that is only 0 or 1 the median is exactly that.`,
  );
  await fig(s, G + 'A3_part2_topic3_median_of_nine.gif', 'Animation: nine bars, one of them short because of dust; the bars are sorted, and the fifth, 590, is the median, while the mean is 551', {
    key: 'One wrong value moves the mean by **39 mm** and the median by 1 mm.',
  });

  s = D.slide(
    'Text left',
    'Mean and median, seen over time',
    [
      'Now the filter moves along with the data: at each moment it uses the **last nine values**.',
      'The object stands still at 20 cm. The grey curve has noise and two specks of dust.',
      'The mean gets a **dent** at each speck. The dent lasts nine measurements, until the wrong value has left the window.',
      'The median shows no dent.',
    ],
    `MOVING FILTERS (3 min)
The nine values are called the window. With each new measurement the oldest value leaves the window and the new one comes in.

Ask: "How long is the dent?" Exactly as long as the window.

Ask: "Which of the two is smoother where there is no dust?" The mean, a little.

IN PRACTICE: often a short median first (three or five values) against single wrong values, then a mean or a low-pass against the noise.

The curves are simulated: noise 1.5 cm, that is our sensor, two specks of dust.`,
  );
  {
    const z = (a) => a.slice(190);
    lines(
      s,
      z(J.filt.t),
      [
        ['Measured', z(J.filt.raw), 'B4BFC8'],
        ['Mean of 9', z(J.filt.mean), 'a'],
        ['Median of 9', z(J.filt.med), 's'],
      ],
      5.7,
      1.35,
      7.03,
      4.1,
      { title: 'Distance in cm. The object stands still at 20 cm', xu: 0.1, x0: 1.9, x1: 2.5, lo: 0, hi: 30, unit: 5, alt: 'Line chart: the measured distance has two outliers, the mean has a dent at each of them, the median has none' },
    );
  }
  D.card(s, 5.7, 5.6, 7.03, 1.0);
  text(s, '**Order in practice:** first a short median against dust, then a mean against noise.', 5.95, 5.6, 6.55, 1.0, 18, { valign: 'middle' });

  s = D.slide(
    'Text left',
    'The low-pass filter: one line of code',
    [
      'A mean of 100 values must store 100 values. The **low-pass filter** stores only its last result, y.',
      'With each new measurement x the result moves a small part of the way towards it. The part is called **α** (alpha).',
      'Example: the result is 600, the measurement 500, α = 0.2. The new result is 600 − 0.2 × 100 = **580**.',
      'Slow changes pass, fast ones are weakened. That gives the filter its name.',
    ],
    `LOW-PASS (3 min)
The formula, read aloud: the new y is the old y plus alpha times the difference between measurement and old y. The arrow means "becomes".

Let the students continue the example by hand: 580, 564, 551, 541, 533. The steps become smaller and smaller.

SMALL ALPHA: calm and slow. LARGE ALPHA: quick and noisy. With alpha = 0.2 the noise is reduced as with a mean of nine values, and the result is late by about the same time, four measurements.

You have met this line in part 1: the complementary filter mixes 99% of the gyroscope with 1% of the accelerometer. The accelerometer goes through a low-pass there.

It is everywhere: in motor controllers, in the coil of a motor (A4), and in machine learning, where it is called exponential moving average.

It has no protection against dust: a wrong value pulls the result by alpha times its error, and the pull fades slowly.`,
  );
  {
    const n = [...Array(31).keys()],
      f = (a) => n.map((i) => +(500 + 100 * (1 - a) ** i).toFixed(1));
    lines(
      s,
      n,
      [
        ['Measurement', n.map((i) => (i ? 500 : 600)), 'B4BFC8'],
        ['α = 0.2', f(0.2), 't'],
        ['α = 0.05', f(0.05), 'p'],
      ],
      5.7,
      1.35,
      7.03,
      3.75,
      { title: 'The distance jumps from 600 to 500 mm', xt: 'Measurements after the jump', x1: 30, xu: 5, lo: 480, hi: 620, unit: 20, alt: 'Line chart: after a jump of the measurement, the result with alpha 0.2 follows within about ten measurements, with alpha 0.05 it is still far away after thirty' },
    );
  }
  formula(s, EQ + 'ema', ['[[s|x]]: new measurement', '[[k|y]]: result, [[a|α]]: between 0 and 1'], 5.7, 5.25, 7.03, 1.35, { fs: 24, size: 16, split: 3.6 });
  D.deeper(s, 'A3.G13', 'Which α for which N?');

  s = D.slide(
    'Text left',
    'A filter costs time',
    [
      'If nine values are good, why not take 41? The curve becomes smoother.',
      'Look at the violet curve. The object moves nearer and then stops. The mean of 41 values follows **0.2 seconds late**.',
      'A robot at 0.5 m/s has rolled 10 cm in this time. In the exercise the cart with 41 values hits the wall in **10 of 10** drives, with the smoothest signal of all.',
    ],
    `DELAY OF FILTERS (3 min)
This is the most important slide of A3.3. A smoother curve looks better, and it is older.

Let a student show with a pencil: take a time, for example 1.0 s, and read all three curves.

WHERE DOES THE DELAY COME FROM? The mean uses old values. Half of the 41 values are older than 0.2 s.

In the exercise the sensor itself is 60 ms late, too. Together 260 ms, that is 13 cm at 0.5 m/s, and the sensor shows 3.5 cm too much. The cart wants to stop 10 cm before the wall.

CONTROL: a controller that acts on old values pushes in the wrong direction and starts to swing. This is a main topic of A6.

Good question for an exam: "A colleague shows you a wonderfully smooth sensor signal. What do you ask?"`,
  );
  lines(
    s,
    J.filt.t,
    [
      ['Truth', J.filt.true, 'i'],
      ['Mean of 9', J.filt.mean, 'a'],
      ['Mean of 41', J.filt.m41, 't'],
    ],
    5.7,
    1.35,
    7.03,
    4.1,
    { title: 'Distance in cm', xu: 0.5, x1: 2.6, lo: 0, hi: 70, unit: 10, alt: 'Line chart: the mean of 41 values follows the true distance 0.2 seconds late, the mean of 9 values 0.04 seconds late' },
  );
  D.card(s, 5.7, 5.6, 7.03, 1.0);
  text(s, '**Calm costs time.** Every filter that looks back delivers an older number.', 5.95, 5.6, 6.55, 1.0, 18, { valign: 'middle' });

  s = D.slide(
    'Text left',
    'How late is a filter?',
    [
      'A mean, or a median, of nine values is on average as old as the value in the **middle of the time**: four measurements.',
      'Our sensor measures every 10 ms. So the result is **40 ms** late.',
      'At 0.5 m/s the robot rolls 20 mm in 40 ms. It comes nearer, so the old number is **20 mm too large**.',
      'This is the first part of our nine centimetres.',
    ],
    `THE DELAY OF A MEAN (3 min)
The formula: N values, Delta t between two of them. (N - 1) / 2 is the number of steps from the newest value back to the middle one.

Check with nine fingers: the middle finger is the fifth, four steps from the newest.

Let the class calculate for 41 values: 40 / 2 = 20 steps = 200 ms = 100 mm. And for the exam question at the end of the lecture: 21 values, one every 5 ms: 50 ms.

THE CONDITION: the robot moves with constant speed during the window. If it brakes, the delay is not exactly (N - 1) / 2, but the formula stays a good estimate.

THE MEDIAN takes one of the nine values, and the noise decides which one. Here it took 590, the third value, which is six steps old. If one repeats this very often, the chosen value is four steps old on average (our simulation: 40 ms, sometimes 20 more or less). So we calculate with 40 ms for the median, too, and count the rest as noise. The condition is that the distance falls steadily.

THE 5 mm IN THE BAR: the third value is 120 ms old together with the 60 ms of the sensor, not 100. That makes 10 mm more than we calculate with. Its own noise is -5 mm (it was measured at 560 mm, plus 35 is 595, and it shows 590). Together +5 mm. Next time it is another amount.

THE LOW-PASS: its delay is (1 - alpha) / alpha measurements. For alpha = 0.2 also four. A3.G13 shows what a delay means for a swinging signal.

PART OF THE BAR: 0.5 m/s x 40 ms = 20 mm.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 1.95);
    const x0 = 6.0,
      dx = 0.735;
    [597, 612, 590, 241, 603, 566, 592, 574, 581].forEach((v, i) =>
      s.addText(String(v), { shape: S.roundRect, rectRadius: 0.05, x: x0 + i * dx, y: 1.8, w: 0.65, h: 0.55, fill: { color: i === 4 ? X.T : i === 8 ? X.S : 'C9D2DA' }, color: i === 4 || i === 8 ? X.W : X.INK, fontSize: 16, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: `value ${i + 1}` }),
    );
    text(s, 'the middle in time', x0 + 4 * dx - 0.8, 1.43, 2.25, 0.32, 15, { bold: true, color: X.T, align: 'center' });
    text(s, 'the newest', x0 + 8 * dx - 0.75, 1.43, 1.4, 0.32, 15, { bold: true, color: X.S, align: 'right' });
    D.line(s, x0 + 4 * dx + 0.33, 2.62, x0 + 8 * dx + 0.33, 2.62, { both: true, w: 2.5, color: X.INK });
    text(s, '4 × 10 ms = 40 ms', x0 + 4 * dx + 0.2, 2.72, 3.2, 0.4, 17, { bold: true, align: 'center' });
  }
  formula(s, EQ + 'del', '', 5.7, 3.45, 7.03, 1.2, { fs: 22 });
  D.table(
    s,
    [
      ['Values in the filter', 'Noise left (mean)', 'Delay', 'Too large at 0.5 m/s'],
      ['**9**', '5 mm', '40 ms', '20 mm'],
      ['**21**', '3.3 mm', '100 ms', '50 mm'],
      ['**41**', '2.3 mm', '200 ms', '[[a|100 mm]]'],
    ],
    { x: 5.7, y: 4.8, w: 7.03, colW: [1.95, 1.8, 1.15, 2.13], fs: 15.5, rowH: [0.45, 0.45, 0.45, 0.45] },
  );
  D.deeper(s, 'A3.G13', 'Noise against delay');

  s = D.slide(
    'Title only',
    'Three ways to less noise without a long delay',
    null,
    `WAYS OUT (3 min)
1. MEASURE MORE OFTEN. Nine values in 9 ms instead of 90 ms: the same noise, a tenth of the delay. The new values must be independent, and the sensor must be able to do it.

2. FILTER ONLY WHERE IT IS NEEDED. Far away from the counter 5 cm more or less do no harm. Near the counter the robot is slow, so an old number is only a little wrong. Many programs change the filter with the situation.

3. USE WHAT YOU KNOW ABOUT THE MOVEMENT. The robot knows its own speed from the wheels. So it can calculate where the counter must be now, and use each measurement only for a small correction. This is the idea of the Kalman filter. It is calm with hardly any delay, as long as the model of the movement is right.

And if a delay cannot be avoided, one can measure it and subtract its effect. That is the way of the exercise and of topic A3.6.

Ask: "Which of the three needs new hardware?" Only the first, sometimes.`,
  );
  [
    ['1', 'Measure more often', 'Nine values at 1,000 measurements per second: the same noise, and a delay of 4 ms instead of 40.', X.S],
    ['2', 'Filter less where it does not matter', 'Two metres before the counter, 5 cm of noise do no harm. Filter strongly only when the robot is near and slow.', X.A],
    ['3', 'Use what you know about the movement', 'The wheels say how far the robot rolled. Predict the distance, and correct it a little with each measurement. This is the idea of the **Kalman filter** (lecture C3).', X.T],
  ].forEach((r, i) => {
    const y = 1.4 + i * 1.55;
    D.card(s, 0.6, y, 12.13, 1.4);
    D.dot(s, 0.9, y + 0.35, 0.7, r[3], r[0], { fs: 22 });
    text(s, r[1], 1.95, y, 3.75, 1.4, 20, { bold: true, color: r[3], valign: 'middle' });
    text(s, r[2], 5.85, y, 6.65, 1.4, 18, { valign: 'middle' });
  });
  text(s, 'If a delay cannot be avoided, **measure it and correct its effect**. That is topic A3.6.', 0.6, 6.15, 12.1, 0.45, 18);

  s = D.slide(
    'Text top',
    'What we know about 0.59 now',
    ['The median removed the dust and most of the noise. About 7 mm up or down are left while driving, this time **5 mm**. The filter made the number 40 ms older, which is **20 mm** at our speed. Two fields still have a question mark.'],
    `FIRST LOOK BACK (2 min)
Go back to the bar. Two fields have names now.

The noise is different each time: with a median of nine it lies mostly between -15 and +15 mm (two standard deviations of 7.4 mm). At rest it would be 6 mm. While the robot drives, the median sometimes takes an older and sometimes a younger value, and this comes on top.

SAY IT TO THE CLASS: at this point we can only say "about 7 mm up or down". That it is +5 in this one measurement can be calculated only when the two other fields are known, at the end of A3.6. The bar shows it already, so that the fields have their right sizes.

The 20 mm are always there as long as the robot drives at 0.5 m/s towards the counter. At 1 m/s they are 40 mm. When it drives away from the counter, the number is 20 mm too small.

WHAT WE CHECKED AND RULED OUT: aliasing (the robot moves only 5 mm between two measurements) and the steps of the converter (1 mm).

This is a way of working: list what could be wrong, calculate the size of each, and care about the large ones.`,
  );
  balance(s, 'A3_part2_topic3_balance.png', 'The bar of the error: noise 5 mm, filter 40 ms late 20 mm, two fields with question marks, together 90 mm');
  key(s, 'Not guilty: the sampling rate (5 mm between two measurements) and the steps of the converter (1 mm).', 5.35, 1.0);

  // ════════════════ A3.4
  D.section('A3.4 Buses and drivers', 'A3.4');

  s = opener(
    'A3.4',
    'How does the number reach the computer?',
    ['A robot has dozens of sensors and motors, and one or two computers. They share wires, take turns, and must agree on what the bytes mean.'],
    'About 40 minutes',
    `OPENER (1 min)
Each symbol is a device, each dot a message. Some devices send often and little (motors), some seldom and much (camera).

A common wire with rules is called a bus. Compare it with a conversation in a group. Who may speak? What if two begin at the same time? How does one know that the other has understood? Every bus answers these questions in its own way.

You may never build a bus. But you will have a sensor that does not answer, and then you need the words of this topic.`,
  );
  await D.fit(s, G + 'A3_part2_slide11_topic4_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: six devices exchange messages with a computer in the middle');

  s = D.slide(
    'Text left',
    'UART: two devices agree on a speed',
    [
      'A wire is either high or low. That is one **bit**, 1 or 0. Eight bits are one **byte**.',
      '**UART** connects two devices. They have no common clock, so both must know the speed before: often 115,200 bits per second.',
      'A **start bit** says: now! Then the receiver looks at the wire once per bit. After the byte comes a **stop bit**.',
      'If the two speeds differ, the receiver looks at the wrong moments. You see strange characters on the screen.',
    ],
    `UART (3 min)
UART means universal asynchronous receiver and transmitter.

The byte in the picture is 01010011, the letter S. UART sends the smallest bit first, so on the wire it is written backwards. That is the rule, not a mistake in the drawing.

"8N1 at 115200" in a manual means: 8 data bits, no check bit, 1 stop bit, 115,200 bits per second. One byte needs 10 bits on the wire (start, 8, stop), so 11,520 bytes per second.

HOW MUCH MAY THE SPEEDS DIFFER? The last look is 9.5 bits after the start edge. It must not slip by more than half a bit: 0.5 / 9.5 = about 5% for both together.

The servo motors of the TurtleBot3 use a relative of UART: many motors on one wire, each has a number, and only the one that is asked answers. Up to 4.5 million bits per second.`,
  );
  await fig(s, A + 'A3_part2_topic4_uart.png', 'The voltage on the wire for one byte sent by UART with start bit, eight data bits and stop bit; below, the moments when the receiver looks', {
    key: 'One byte needs ten bits on the wire: start, eight bits, stop.',
  });

  s = D.slide(
    'Text left',
    'I²C and SPI: a wire for the clock',
    [
      'On a circuit board a second wire carries the **clock**. At each beat of the clock the receiver reads one bit. No agreement on the speed is needed.',
      '**I²C** (say “I squared C”): two wires for all devices. Each device has an **address**. The controller calls it, and it answers “got it”.',
      '**SPI:** the controller selects one device with an extra wire. More wires, and ten or more times as fast.',
    ],
    `I2C AND SPI (3 min)
The byte is 01010011 again. In both curves it is read from left to right, at the moments when the clock goes up.

The I2C curve shows one byte of data from the middle of a message. Before it the controller has sent a start signal and the address of the device (7 bits, and one bit for reading or writing), and the device has answered "got it". After the last byte comes a stop signal.

I2C: 100 or 400 thousand bits per second, newer versions 1 million and more. A classical problem: two identical sensors have the same address. Many sensors have a pin that changes the last bit of the address.

SPI: the inertial sensor BMI088 allows 10 million clock beats per second.

NAMES: the device that gives the clock is called controller, the other one target. In older documents you find "master" and "slave".

A TOOL that ends many discussions: a logic analyser. Simple ones are cheap, and it draws exactly these curves on the screen.

OUR DISTANCE SENSOR hangs on the I2C bus of the robot.`,
  );
  await fig(s, A + 'A3_part2_topic4_i2c_spi.png', 'One byte sent by I²C with clock and data wire, and by SPI with select, clock and data wire', { cap: 'The same byte as before: 01010011.' });
  src(s, `Speeds: ${cites('nxp2021', 'bmi088_datasheet')}.`, 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'CAN: the smaller number goes on',
    [
      '**CAN** was made for cars and is common in robots: two wires for many devices. What if two of them start at the same moment?',
      'Each message begins with a number, its **identifier**. While a device sends, it listens. On this wire a 0 covers a 1.',
      'A device that sends 1 and hears 0 stops, and tries again right after the message.',
      'The device with the smaller number goes on, as if nothing had happened. So the number is the **priority**.',
    ],
    `CAN ARBITRATION (4 min)
Play it with three students. Each gets a card with a number of bits. On your clap everybody shows the next bit: 0 = hand up, 1 = hand down. Rule: if your hand is down and you see a hand up, you sit down.

The identifiers in the animation: brake 0x0C5, motor speed 0x0D2, temperature 0x164.

This way of deciding is called arbitration. The nice property: the message of the winner is not disturbed, so no time is lost.

CAN was developed by Bosch in the 1980s for cars. The two wires carry opposite signals, which makes it robust against disturbances. Each message has a checksum. Classical CAN: up to 1 million bits per second and 8 bytes per message. CAN FD: up to 64 bytes, and faster.

BE CAREFUL WITH THE WORD PRIORITY: it decides only between messages that want to start at the same moment. What happens if the wire is already in use? Next slide.`,
  );
  await fig(s, G + 'A3_part2_slide13_topic4_can.gif', 'Animation: three devices send their identifiers bit by bit, two of them stop, the brake goes on', {
    key: '**Priority** decides between messages that want to start at the same moment.',
    src: `${cites('can_cia', 'cia_arbitration2025')}.`,
  });

  s = D.slide(
    'Text left',
    'The most urgent message still waits',
    [
      'The message “brake!” has the smallest number of all. But a message about the battery is already on the wire.',
      'On CAN a message that has started is **never interrupted**. So the brake waits until the battery has finished.',
      'Then the brake goes first, before the motor speed.',
      'The brake had the highest priority, and it was still late. How late can it be?',
    ],
    `PRIORITY IS NOT SPEED (3 min)
Watch the brake message: it becomes ready 25 millionths of a second after the battery has started. The battery message takes 135. So the brake waits 110.

Compare it with an ambulance at a narrow bridge. It may go first, but the lorry that is already on the bridge must leave it before.

Ask: "What is the worst moment for the brake message to become ready?" Directly after the start of a long message. Then it waits the whole length of that message.

This is a general idea for all shared things in a robot, also for programs on a processor (D4.4): a high priority shortens the queue. It does not stop what is already running, unless it can be interrupted.`,
  );
  await fig(s, G + 'A3_part2_topic4_can_waits.gif', 'Animation: a battery message occupies the wire; the brake message becomes ready and waits until the battery message has ended, then it is sent before the motor message', {
    key: 'High priority means **first in the queue**. The wire may still be busy.',
  });

  s = D.slide(
    'Text left',
    'The longest wait can be calculated',
    [
      '**Priority** says who goes next. A **bounded response time** says when a message has arrived **at the latest**.',
      'A message has at most 135 bits (8 data bytes, 11-bit number). At 1 million bits per second these are **135 µs** (millionths of a second).',
      'Worst case: a long message has just started.',
    ],
    `A BOUND, WITH NUMBERS (4 min)
The calculation: longest message of the others + own length = 135 + 135 = 270 microseconds. At 500,000 bits per second everything takes twice as long: 540.

135 BITS: 8 bytes are 64 bits. To these come the identifier with 11 bits, the checksum, the end, the pause after the message, and "stuff bits" that the rules of CAN insert, at most 24. A3.G14 counts them. This is a safe upper limit: some bits at the start are the same in every message, and with them there is room for only 23, so a real message is a little shorter. There is also a longer form with an identifier of 29 bits. Then one calculates with 160 bits, if such messages are on the wire.

IS THAT FAST? At 2 m/s a robot moves half a millimetre in 270 microseconds. The wire is not the problem of the brake. But we know it only after the calculation.

FOR THE OTHER MESSAGES: a message with a lower priority waits for the running one and for all more urgent ones that become ready meanwhile. This can also be calculated. In our example in A3.G14, with an emergency stop, six motors and a battery on one wire, even the last message has arrived after 1.15 thousandths of a second.

THE CONDITIONS: no transmission errors (after an error a message is sent again), and we must know how often each message is sent.

In real-time systems this is the main question: not "is it fast on average" but "when is it there at the latest" (D4.4).`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 2.6);
    const x0 = 6.05,
      w = 3.15;
    text(s, 'worst moment: brake! becomes ready', x0, 1.45, 5.5, 0.35, 16, { bold: true, color: X.A });
    D.line(s, x0 + 0.04, 1.82, x0 + 0.04, 2.15, { arrow: true, w: 3, color: X.A });
    box(s, 'a long message', '', x0, 2.2, w - 0.04, 0.7, X.G, { fs: 17 });
    box(s, 'brake!', '', x0 + w, 2.2, w - 0.04, 0.7, X.A, { fs: 17 });
    text(s, 'waits: 135 µs', x0, 3.0, w, 0.35, 16, { align: 'center' });
    text(s, 'sends: 135 µs', x0 + w, 3.0, w, 0.35, 16, { align: 'center' });
    text(s, '**arrived after 270 µs at the latest**', x0, 3.42, 2 * w, 0.4, 18, { align: 'center', color: X.A });
  }
  D.table(
    s,
    [
      ['Speed of the wire', 'Waits at most', 'Arrives at the latest'],
      ['1,000,000 bits/s', '135 µs', '**after 270 µs**'],
      ['500,000 bits/s', '270 µs', '**after 540 µs**'],
    ],
    { x: 5.7, y: 4.15, w: 7.03, colW: [2.75, 1.78, 2.5], fs: 16.5, rowH: [0.48, 0.5, 0.5] },
  );
  text(s, 'For the **highest** priority, without transmission errors.', 5.7, 5.8, 7.03, 0.55, 16);
  src(s, `Method and longest frame: ${cites('davis2007')}. Numbers: our calculation.`, 5.7, 6.45, 7.03);
  D.deeper(s, 'A3.G14', 'A bound for each message');

  s = D.slide(
    'Text left',
    'Six motors: does it all fit on one wire?',
    [
      'An arm has six motors. In each round every motor gets a command and sends its angle: **12 messages**.',
      '12 × 135 bits × 500 rounds per second are at most 810,000 bits per second. The wire carries 1,000,000: it is busy for up to **81%** of the time.',
      '1,000 rounds would need up to 162%. Then the messages with the lowest priority hardly ever get through.',
      'Two wires with three motors each: 81% again.',
    ],
    `LOAD OF A BUS (3 min)
Let the class calculate for 250 rounds: 12 x 135 x 250 = 405,000 bits per second, 41%.

135 bits is an upper limit. On average a message is shorter, because fewer stuff bits are needed. For a promise one calculates with the limit. Even without any stuff bits 1,000 rounds need 12 x 111 x 1,000 = 1,332,000 bits per second, so they never fit.

HOW FULL MAY A BUS BE? There is no fixed percentage. At 81% every message of our example still arrives before the next one of its kind is due (we calculated and simulated it, A3.G14). At more than 100% it cannot work. What one needs is the calculation, and a reserve for errors and for later wishes.

The sum is the first test, the longest wait is the second. A bus can pass the first and fail the second: one very long message in front of a very urgent one is enough.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.9);
    text(s, 'How busy the wire is, 12 messages per round', 5.95, 1.45, 6.5, 0.38, 17, { bold: true });
    const x0 = 7.75,
      k = 2.75;
    [
      ['250 rounds/s', 0.405, '41%', X.OK],
      ['500 rounds/s', 0.81, '81%', X.OK],
      ['1,000 rounds/s', 1.62, '162%', X.A],
    ].forEach((r, i) => {
      const y = 2.1 + i * 0.95;
      text(s, r[0], 5.95, y, 1.75, 0.62, 16, { valign: 'middle' });
      s.addText(r[2], { shape: S.rect, x: x0, y, w: r[1] * k, h: 0.62, fill: { color: r[3] }, color: X.W, bold: true, fontSize: 18, align: 'center', valign: 'middle', margin: 0, objectName: r[0] });
    });
    D.line(s, x0 + k, 1.95, x0 + k, 4.75, { w: 2.5, color: X.INK, dash: 'dash' });
    text(s, '100%: the wire is full', x0 + k - 2.2, 4.8, 3.6, 0.35, 15, { align: 'center' });
  }
  D.card(s, 5.7, 5.4, 7.03, 1.0);
  text(s, 'Before you connect six motors to one wire, **multiply**: messages × bits × rounds.', 5.95, 5.4, 6.55, 1.0, 18, { valign: 'middle' });
  src(s, '1 Mbit/s, 8 data bytes in each message. Our calculation.', 5.7, 6.5, 7.03);
  D.deeper(s, 'A3.G14', 'Load is not enough');

  s = D.slide(
    'Text left',
    'EtherCAT: one message for all motors',
    [
      'An arm needs new commands for all joints **at the same moment**. If the computer visits them one after the other, the last one waits.',
      '**EtherCAT** sends one message through all devices, like a train. Each device takes its command out of its wagon and puts its measured value in, while the train drives through.',
      'The last device sends the train back with all answers.',
      'Many industrial arms and humanoids work with it.',
    ],
    `ETHERCAT (3 min)
Watch one wagon: it is orange (command) before its device and teal (measured value) behind it.

WHY IS THIS QUICK? With ordinary Ethernet each device receives a message of its own and answers with another one. Each of them has dozens of bytes of address and checksum around perhaps four bytes of content. Here all devices share one message, and a special chip reads and writes while it passes.

All devices also have a common clock with an error far below one microsecond. So all motors start at the same moment. How clocks are compared comes in A3.6.

The cable is an ordinary network cable, 100 million bits per second.

Ask: "What if the cable breaks between two devices?" The train cannot come through. If the line is closed to a ring, it can be reached from both sides, and the others go on working.

The times are the ones that the EtherCAT Technology Group gives. They hold for short messages; a long line of devices with much data needs longer. They describe what the wire can do. The program in the computer must also be ready in time for every round (D4.4).`,
  );
  await fig(s, G + 'A3_part2_slide14_topic4_ecat.gif', 'Animation: a train of four wagons drives past four devices and returns, each wagon changes its colour when it passes its device', {});
  big(s, 5.7, 4.75, 3.4, '≤ 0.1 ms', 'for one round through all devices', X.S, 1.45);
  big(s, 9.33, 4.75, 3.4, '≤ 0.001 ms', 'jitter: how well all keep in step', X.A, 1.45);
  src(s, `Values of the organisation behind it: ${cites('ethercat_page')}.`, 5.7, 6.4, 7.03);

  s = D.slide(
    'Text left',
    'How much data does a sensor make?',
    [
      'Multiply: **values × bits × times per second**.',
      'Our distance sensor: 1 value × 16 bits × 100 = 1,600 bits per second. A colour camera makes over **400,000 times** as much.',
      'The chart has a logarithmic scale: each step to the right is a factor. Otherwise the first three bars would be invisible.',
      'So a robot has at least two networks: a small one with known waiting times for the motors, and a wide one for pictures.',
    ],
    `DATA RATES (4 min)
Let the students calculate before you show the chart:
Joint angle: 16 bits x 1,000 per second = 16 kbit/s.
IMU: 6 values x 16 bits x 1,000 = 96 kbit/s.
2D laser scanner LDS-03: 4,000 measurements x 24 bits (distance 16, brightness 8) = 96 kbit/s.
3D laser scanner Mid-360: 200,000 points x 14 bytes (three coordinates of 4 bytes, brightness, label) = 22,400 kbit/s.
Depth camera: 1280 x 720 x 16 bits x 30 = 442,000 kbit/s.
Colour camera: 1280 x 720 x 24 bits x 30 = 664,000 kbit/s.
664,000 / 1.6 = 415,000 times our distance sensor, 41,500 times one joint.

CONSEQUENCES
- Two such cameras do not fit on one gigabit cable without compression. Compression costs time and quality.
- A raw picture stream over Wi-Fi works beside the router and fails in the corridor.
- The computer must also process all this.

The numbers of measurements are from the data sheets. The 14 bytes per point are the usual format of the manufacturer; the 24 bits of the 2D scanner are our assumption. Addresses and checksums of the network come on top.`,
  );
  s.addChart(
    pres.charts.BAR,
    [
      {
        name: 'Data rate',
        labels: ['Joint angle', 'IMU', '2D laser scanner', '3D laser scanner', 'Depth camera', 'Colour camera'],
        values: [16, 96, 96, 22400, 442000, 664000],
      },
    ],
    {
      x: 5.7,
      y: 1.35,
      w: 7.03,
      h: 4.1,
      barDir: 'bar',
      chartColors: [HX.s],
      barGapWidthPct: 40,
      ...D.chartFonts,
      catAxisLabelFontSize: 15,
      catAxisLabelColor: X.INK,
      catAxisOrientation: 'maxMin',
      valAxisHidden: true,
      valGridLine: { style: 'none' },
      showValue: true,
      dataLabelPosition: 'outEnd',
      dataLabelFormatCode: '#,##0',
      dataLabelFontSize: 15,
      dataLabelFontBold: true,
      valAxisLogScaleBase: 10,
      valAxisMinVal: 1,
      valAxisMaxVal: 20000000,
      showLegend: false,
      showTitle: true,
      title: 'Thousand bits per second (logarithmic scale)',
      titleFontSize: 15,
      titleColor: X.INK,
      altText: 'Bar chart: joint angle 16, inertial sensor 96, 2D laser scanner 96, 3D laser scanner 22,400, depth camera 442,000, colour camera 664,000 kilobits per second',
      objectName: 'Data rates',
    },
  );
  D.card(s, 5.7, 5.6, 7.03, 0.8);
  text(s, 'One colour camera sends as much as **41,500 joint angles**.', 5.95, 5.6, 6.55, 0.8, 18, { valign: 'middle' });
  src(s, `Pictures of 1280 × 720, 30 per second. Laser scanners: ${cites('lds03_manual', 'livox_mid360', 'livox_mid360_protocol')}.`, 5.7, 6.5, 7.03);

  s = D.slide(
    'Title only',
    'Which connection for what',
    null,
    `REFERENCE TABLE (3 min)
Not to be learned by heart. Use it for a question: "A humanoid has 30 motors, a force sensor in each foot, an IMU, two cameras and a 3D laser scanner. Draw the wires."

One sensible answer: motors and force sensors on EtherCAT or on several CAN wires; the IMU by SPI; cameras by USB 3 or fast Ethernet; the laser scanner by Ethernet; the battery electronics by I2C or CAN.

THE THIRD COLUMN is the one that people forget. "Can we say when it has arrived at the latest?" No wire promises it alone; each needs a condition. UART and RS-485: one computer asks, and the data sheet says how long a device needs for its answer. I2C: the same, and a device may hold the clock back for a while ("clock stretching"), so one needs a limit for that. SPI: the controller sets the clock, so the time on the wire is fixed; the program must start in time. CAN: by the calculation of four slides ago. EtherCAT: one round after the other in a fixed rhythm, if the program of the computer keeps it. On USB and ordinary Ethernet not without additions: other traffic and the operating system come in between. There are additions for Ethernet (time-sensitive networking).

RS-485 is the electrically robust relative of UART.

Mbit/s means million bits per second. The speeds are the usual ones; faster versions exist for almost every row.`,
  );
  D.table(
    s,
    [
      ['Connection', 'Mbit/s', 'Latest arrival time known, if …', 'Typical in a robot'],
      ['**UART, RS-485**', '0.1 to 4.5', 'one computer asks, answers in a known time', 'servo motors in a chain, GPS'],
      ['**I²C**', '0.1 to 1', 'one controller asks, no device slows the clock', 'small sensors, battery'],
      ['**SPI**', 'about 10', 'the program asks in time', 'inertial sensor, encoder chips'],
      ['**CAN**', '1', 'all messages are known: calculate', 'motors, battery, cars'],
      ['**EtherCAT**', '100', 'the program keeps the rhythm', 'industrial arms, humanoids'],
      ['**USB 3, Ethernet**', '1,000 and more', '[[a|not without additions]]', 'cameras, 3D laser scanners'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 1.75, 4.85, 3.43], fs: 17, rowH: [0.5, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, '**Rule of thumb:** motors on a wire with a known latest arrival time, pictures on another one.', 5.6, 0.85, 18);
  src(s, `Speeds: ${cites('xl430_manual', 'nxp2021', 'bmi088_datasheet', 'can_cia', 'ethercat_page')}. USB and Ethernet: usual values.`);

  s = D.slide(
    'Text left',
    'Two bytes become 0.590 m',
    [
      'One byte holds a number from 0 to 255. Our 590 does not fit, so the sensor sends **two bytes**.',
      'On the wire we see 4E and 02. This is **hexadecimal**, a short way to write bytes: 4E is 78, 02 is 2.',
      'The data sheet says: the small byte (the ones) comes first. So the number is 2 × 256 + 78 = **590**.',
      'The program that does this is called a **driver**. It also turns millimetres into metres.',
    ],
    `FROM BYTES TO METRES (3 min)
Hexadecimal digits go from 0 to 9 and then A to F for 10 to 15. 4E = 4 x 16 + 14 = 78. In programs one writes 0x4E.

Let the students decode a second pair: 58, 02 gives 0x58 = 88, and 2 x 256 + 88 = 600 mm.

"Small byte first" is called little endian, "large byte first" big endian. Both exist. The data sheet tells which one is used.

Our number has now travelled from the sensor to the program without damage: 590 steps, two bytes, 0.590 m. The wire is not one of the four parts of the 9 cm. The next slide shows what would have happened with one mistake in the driver.`,
  );
  await fig(s, A + 'A3_part2_topic4_two_bytes.png', 'The two bytes 0x4E and 0x02 as bits; 2 times 256 plus 78 is 590; 590 mm are 0.590 m', {
    key: 'The meaning of the bytes stands **only in the data sheet**. The wire does not tell.',
  });

  s = D.slide(
    'Title only',
    'Four mistakes that a driver can make',
    null,
    `MISTAKES IN DRIVERS (3 min)
Cover the third column and let the students guess.

BYTES SWAPPED: 0x4E02 = 78 x 256 + 2 = 19,970. The nasty part: if the distance changes by 1 mm, the swapped number jumps by 256. A calm sensor becomes wild noise.

SIGN: negative numbers are stored as large ones. In 16 bits, -5 is stored as 65,536 - 5 = 65,531. For a temperature or an acceleration the driver must know that values from 32,768 on mean negative numbers.

UNIT: 590 m is easy to notice. Degrees and radians, or g and m/s², are harder, because the numbers look possible. In 1999 the Mars Climate Orbiter was lost: one program delivered impulse in pound-force seconds, the other expected newton-seconds.

AXIS: the sensor was mounted turned by 90 degrees. All numbers are right, for the wrong axis. Frames are the subject of A2.1.

Ask: "Which of the four would you notice while the robot stands still?" The first and the third at once. The second only with negative values. The fourth only when one tilts the robot.`,
  );
  D.table(
    s,
    [
      ['Mistake', 'It should read', 'It reads', 'Why'],
      ['**Bytes swapped**', '0.590 m', '[[a|19.970 m]]', 'the bytes are read in the wrong order'],
      ['**Sign forgotten**', '−5 °C', '[[a|65,531 °C]]', '−5 is stored as 65,536 − 5'],
      ['**Wrong unit**', '0.590 m', '[[a|590 m]]', 'millimetres taken for metres'],
      ['**Wrong axis**', '9.8 m/s² on z', '[[a|9.8 m/s² on x]]', 'the chip is mounted turned'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.7, 2.4, 2.6, 4.43], fs: 18, rowH: [0.52, 0.72, 0.72, 0.72, 0.72] },
  );
  D.card(s, 0.6, 5.0, 12.13, 1.35);
  text(s, '**In 1999 a spacecraft was lost through a unit.** One program delivered pound-force seconds, the other expected newton-seconds. The Mars Climate Orbiter came too close to the planet.', 0.85, 5.0, 11.6, 1.35, 18, { valign: 'middle' });
  src(s, `${cites('nasa_mco')}. Our calculation for the numbers in the table.`);

  s = D.slide(
    'Text left',
    'Test a driver in one minute',
    [
      'An **accelerometer** at rest feels the push of the table: 9.8 m/s² upwards (part 1).',
      'So we know what it must show in three positions: flat, upside down, on its side.',
      'If all three are right, then the order of the bytes, the sign, the unit and these two axes are right, too. Turn it once more for y.',
      'A test needs **something that you know** better than the sensor does.',
    ],
    `THE ONE-MINUTE TEST (2 min)
Flat: z = +9.8, x and y near 0. Upside down: z = -9.8. On the side with x pointing down: x = -9.8.

Which mistake would each position find? Flat: byte order, unit, axis. Upside down: sign. On the side: axis and its direction.

THE THIRD AXIS: these three positions say nothing about y. Stand the board on its other side: y must show 9.8, plus or minus. The complete test has six positions, one for each direction of each axis. Accept a difference of some hundredths of g: that is the offset, not a mistake of the driver.

Example of a failed test: bytes 0x55 and 0x05 of the BMI088 in the range of 24 g. Right: 0x0555 = 1365 = 1.0 g. Swapped: 0x5505 = 21,765 = 15.9 g, although the sensor lies on the table.

If you have an IMU board in the laboratory, do it now, live.

For our distance sensor the test is: 0.20 m, 0.50 m and 1.00 m with the tape measure. It would have shown the offset at once.`,
  );
  await fig(s, A + 'A3_part2_topic4_one_minute_test.png', 'An accelerometer flat on a table shows plus 9.8 on z, upside down minus 9.8 on z, on its side minus 9.8 on x', {
    key: 'A few positions, one minute, and the **usual mistakes** of a driver are found. For a distance sensor take three distances and a tape measure.',
  });

  s = D.slide(
    'Text left',
    'What a good driver delivers',
    [
      'The program behind the driver should never have to think about bytes. A good driver delivers four things:',
      '- the value in **standard units** (metres, seconds, radians)',
      '- the **time of the measurement**',
      '- whether the value is **valid**',
      '- the name of the **frame**: where the sensor sits',
      'Our robot threw the second one away. A3.6 shows what that costs.',
    ],
    `A GOOD DRIVER (3 min)
Go through the code line by line.

i2c.read: ask the device at this address for two bytes from the register "distance".
raw: hi << 8 is the same as hi x 256. The line "|" adds the small byte.
ok: the data sheet promises a range of 20 to 3,000 mm. Outside it the value is marked. Do not replace it by 0: a distance of 0 is a wrong statement, "not valid" is a right one.
publish: value, time, valid, frame.

t_measured: the time at which the light was measured. Best: the sensor sends it together with the value. Second best: the sensor gives a signal when a new value is ready; the driver notes the time of this signal and subtracts the 60 ms. The time at which the program happens to ask is not enough: our sensor has a new value every 10 ms, so the value may have been ready for up to 10 ms, 5 mm at 0.5 m/s.

ROS 2 has standard messages for sensors with exactly these parts: fixed units, a header with time stamp and frame (C1).

The code is a sketch: i2c.read and publish stand for the functions of your system. A real driver must also report a sensor that does not answer.`,
  );
  D.code(
    s,
    `lo, hi = i2c.read(ADDRESS, DISTANCE, 2)

raw = hi << 8 | lo       # 0x024E = 590
ok = 20 <= raw <= 3000   # range: data sheet

publish(raw / 1000,      # mm to m
        stamp=t_measured,
        valid=ok,
        frame="front_sensor")`,
    5.7,
    1.35,
    7.03,
    3.9,
    16,
  );
  D.card(s, 5.7, 5.4, 7.03, 1.2);
  text(s, 'A distance of 0 is a wrong statement. **“Not valid” is a right one.**', 5.95, 5.4, 6.55, 1.2, 19, { valign: 'middle' });

  // ════════════════ A3.5
  D.section('A3.5 Calibration', 'A3.5');

  s = opener(
    'A3.5',
    'Is it the right number?',
    ['A filter makes a number calm. Calibration makes it right. For this you need something that you know better than the sensor does.'],
    'About 35 minutes',
    `OPENER (1 min)
The checkerboard is the most used tool of robot vision. It is printed on paper, and we know two things about it with great certainty: all its squares have the same size, and all its lines are straight. The coloured circles are the corners that a program finds by itself.

The idea of every calibration: show the sensor something that is known. Compare. Correct. Then test with something else.

Ask: "With what do you calibrate a kitchen scale?" With a known weight. "And who checks the known weight?" A better scale. At the end of this chain stands a national institute.`,
  );
  await D.fit(s, G + 'A3_part2_slide18_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a checkerboard turns in space, its inner corners are marked with coloured circles');

  s = D.slide(
    'Text top',
    'Precise is not the same as right',
    ['**Precise:** the shots lie close together. **Right on average:** their middle is the centre of the target. One of the two can be there without the other.'],
    `PRECISION AND OFFSET (3 min)
Ask: "Everybody wants the first one. If you can only choose between the second and the third: which one?" The second one. It always misses in the same way. Shift the aim a little, and it hits. That is calibration. The third one can only be improved by averaging, and that costs time.

WORDS: "accurate" is used in two ways. In everyday language, and in many data sheets, it means "right on average". In the international vocabulary of measurement (VIM) accuracy covers both, and "right on average" is called trueness. When you read "accuracy", check what was measured.

INDUSTRIAL ARMS are like the second picture. One arm was measured with a laser: it returned to the same point within 0.04 mm, but along straight lines it was up to 0.65 mm away from the place that the program had asked for (Slamani and others, 2012). This is why "teaching by showing" works so well: one shows the arm the real point once, and it comes back to it.

LINK TO MACHINE LEARNING: variance and bias.

OUR SENSOR: picture 2 with some shots far outside (dust).`,
  );
  await D.fit(s, A + 'A3_part2_slide19_topic5_targets.png', 1.6, 2.2, 10.1, 3.55, 'Four targets with fourteen shots each: precise and right; precise but wrong; right on average but not precise; neither');
  text(s, '**Picture 2** needs calibration. **Picture 3** needs averaging, or a better sensor.', 0.6, 5.85, 12.1, 0.5, 19, { align: 'center' });
  src(s, `Words: ${cites('jcgm200-2012')}. Arms: ${cites('slamani2012')}.`);

  s = D.slide(
    'Text left',
    'Our sensor shows 35 mm too much',
    [
      'The robot stands exactly 500 mm before a wall. We know this from a tape measure.',
      'The middle of 1,000 values is **535 mm**. So the sensor shows 35 mm too much. This constant error is called the **offset**.',
      'We take the median. The mean is 523 mm, because the dust pulls it down, and it would hide a third of the offset.',
      'From now on the program subtracts 0.035 m.',
    ],
    `THE OFFSET (3 min)
This is the recording from A3.3 again, seen from the side: how often does each value occur?

Ask: "Would 100,000 values help?" No. We calculated it, without rounding to whole millimetres: the median is then 534.5. More values remove noise, and an offset is not noise. (Why 534.5 and not 535? The dust is always on the same side, so it pulls the median down by half a millimetre, too, however many values one takes.)

Ask: "What if we had used the mean?" 523 - 500 = 23 mm. The robot would stop 12 mm too near.

A CONDITION: the robot must really stand at 500 mm. If the tape measure is wrong by 2 mm, the offset is wrong by 2 mm. This shows up again in A3.G19.

And one known place is only enough if the offset is the same everywhere. The next slides use two and then more places.

IN THE EXERCISE this is experiment 4: calibrate, then set the offset. Set OFFSET = 0.035 in the program or in the control panel.`,
  );
  await fig(s, A + 'A3_part2_topic5_offset.png', 'Histogram of 1,000 values at a true distance of 500 mm: median 535, mean 523, an arrow of 35 mm between truth and median', {
    key: 'More values make a number **calmer**. They do not make it **right**.',
  });

  s = D.slide(
    'Text left',
    'Offset and scale: two known values',
    [
      'Many sensors have a second error: they stretch or shrink everything by a few per cent. This is the **scale factor**.',
      'Two unknown numbers need **two known values**. For an accelerometer they are free: gravity upwards and gravity downwards.',
      'In our example the sensor shows 1.03 g where 1 g is right, and −0.99 g where −1 g is right.',
      'If the error were only an offset, both would be wrong by the same amount.',
    ],
    `OFFSET AND SCALE (3 min)
Let the students look at the table and say what they see. Upwards 0.03 too much, downwards 0.01 too much. Not the same, so there must be a scale error in addition to the offset.

g is the pull of gravity on Earth, 9.81 m/s².

An offset of 20 thousandths of g, as in this example, is a typical value in the data sheet of the BMI088. In part 1 we saw what it does if one calculates a position from it: ten metres of error after ten seconds.

GYROSCOPE: even easier. Let the robot stand still. Everything the sensor shows is offset. Many drones do this directly after switching on, so they must not move in that moment. Put the drone on the floor first, switch it on, and step back. Nobody touches or holds a drone that is switched on, because its propellers can start.

The next slide calculates the two numbers.`,
  );
  D.table(
    s,
    [
      ['Position of the sensor', 'It should show', 'It shows', 'Error'],
      ['Flat on the table', '+1.00 g', '+1.03 g', '+0.03 g'],
      ['Upside down', '−1.00 g', '−0.99 g', '+0.01 g'],
    ],
    { x: 5.7, y: 1.35, w: 7.03, colW: [2.5, 1.65, 1.44, 1.44], fs: 17, rowH: [0.5, 0.6, 0.6] },
  );
  {
    D.card(s, 5.7, 3.35, 7.03, 3.0);
    // a line with offset and scale, drawn larger than it is
    const cx = 9.2,
      cy = 4.95,
      k = 1.15;
    D.line(s, cx - 2.6, cy, cx + 2.6, cy, { w: 1.5, color: X.G });
    D.line(s, cx, 6.2, cx, 3.5, { w: 1.5, color: X.G });
    D.line(s, cx - 1.15 * k, cy + 1.15 * k, cx + 1.15 * k, cy - 1.15 * k, { w: 2, color: X.G, dash: 'dash' });
    D.line(s, cx - 1.05 * k, cy + (1.05 * 1.25 - 0.22) * k, cx + 0.82 * k, cy - (0.82 * 1.25 + 0.22) * k, { w: 3.5, color: X.A });
    text(s, 'should', cx + 1.42, 3.62, 1.0, 0.35, 16, { color: X.G, bold: true });
    text(s, 'shows', cx - 0.02, 3.5, 0.9, 0.35, 16, { color: X.A, bold: true, align: 'center' });
    text(s, 'acceleration', cx + 1.35, cy + 0.06, 1.4, 0.32, 14, { color: X.G });
    text(s, ['**Offset:** the line is shifted', '**Scale:** the line is steeper'], 5.95, 3.55, 2.6, 0.95, 16);
    text(s, 'errors drawn much larger', 5.95, 5.9, 2.8, 0.32, 14, { color: X.G });
  }

  s = D.slide(
    'Text left',
    'The calculation, and a test',
    [
      'The **offset b** is the middle of the two values: 0.02 g. The **scale s** is half their distance: 1.01.',
      'To correct a measurement m, subtract the offset and divide by the scale.',
      'Now the important step: test with a position that was **not used**. On its side the sensor should show 0 on this axis. It shows 0.02, corrected 0.00.',
      'If the test fails, the sensor has a third error, or we made a mistake.',
    ],
    `TWO EQUATIONS (3 min)
m = s x a + b: measured = scale times truth plus offset.
1.03 = s + b and -0.99 = -s + b. Add: 0.04 = 2b. Subtract: 2.02 = 2s.

Check: (1.03 - 0.02) / 1.01 = 1.00. (-0.99 - 0.02) / 1.01 = -1.00.

WHY A THIRD POSITION? With two values and two unknowns the correction always fits the two values perfectly, even if they were typed in wrongly. Only a value that was not used can show a mistake. It is the same with training data and test data in machine learning.

For all three axes one uses six positions, each side of a cube once.

TEMPERATURE: offset and scale change when the chip becomes warm or cold. Good systems estimate the offset all the time, as one more unknown (C3).`,
  );
  D.card(s, 5.7, 1.35, 3.43, 1.45);
  D.eq(s, EQ + 'calb', 5.8, 1.35, { fs: 18, w: 3.23, h: 1.45 });
  D.card(s, 9.3, 1.35, 3.43, 1.45);
  D.eq(s, EQ + 'cals', 9.4, 1.35, { fs: 18, w: 3.23, h: 1.45 });
  formula(s, EQ + 'cal', ['[[s|m]]: measured, [[k|a]]: corrected', '[[a|b]]: offset, [[t|s]]: scale'], 5.7, 2.95, 7.03, 1.3, { fs: 24, size: 17, split: 2.8 });
  D.table(
    s,
    [
      ['Position', 'It shows', 'Corrected', ''],
      ['Flat', '1.03 g', '1.00 g', 'used'],
      ['Upside down', '−0.99 g', '−1.00 g', 'used'],
      ['**On its side**', '0.02 g', '**0.00 g**', '[[k|the test]]'],
    ],
    { x: 5.7, y: 4.45, w: 7.03, colW: [2.1, 1.6, 1.7, 1.63], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52] },
  );

  s = D.slide(
    'Text left',
    'More points show whether it is a line',
    [
      'A second distance sensor of the same type. We measure at 11 places from 0.25 to 2.75 m, 1,000 values at each.',
      'A line fits all points well: scale 1.010, offset 40 mm. On the left everything looks perfect.',
      'On the right we subtract the line. A **hill** is left, up to 6 mm. So the sensor bends a little, and no line can remove that.',
      'With two points we would never have seen it.',
    ],
    `LOOK AT WHAT IS LEFT (3 min)
What is left after subtracting the fitted line is called the residual. Always draw it. If the residuals are scattered at random, the line is good. If they have a shape, the model is missing something.

HOW DOES ONE FIT A LINE THROUGH 11 POINTS? One takes the line for which the sum of the squared distances to all points is smallest: least squares. A3.G15 shows how it is calculated, and where one should put the points.

DO WE CARE ABOUT 6 mm? For stopping at the counter with 15 mm of noise: no. For a robot that measures a part: yes. Then one uses a table with a correction for each distance.

OTHER NUMBERS THAN BEFORE: this is another device of the same type. The data sheet says that the offset is different for each device. It also has a scale error and a small bend. The offset of a fitted line is its value at distance 0. At 500 mm the line gives 45 mm too much, because the scale adds 5 mm.

Simulated.`,
  );
  await fig(s, A + 'A3_part2_topic5_many_points.png', 'Left: eleven measured points on a line. Right: the differences to the line form a hill between minus 6 and plus 4 mm', {
    key: '**Draw what is left.** A shape in it means: the model is not complete.',
  });
  D.deeper(s, 'A3.G15', 'The best line, calculated');

  s = D.slide(
    'Text left',
    'What does one pixel mean?',
    [
      'A camera turns a point in space into a pixel (u, v). **Four numbers** describe how: f_x and f_y (the focal length, in pixels) and c_x and c_y (the pixel straight in front of the lens).',
      'The formula says: how far to the side, divided by how far away. Then stretch and shift.',
      'If a program finds a cup at pixel 800, the formula gives the **direction** to the cup. With a depth camera one also knows the point in space.',
    ],
    `THE CAMERA MODEL (4 min)
The four numbers are called the intrinsics, the "inner" numbers of the camera.

EXAMPLE with the camera of the next slides: f_x = 656, c_x = 494, pixel u = 800. (800 - 494) / 656 = 0.47. So the cup is 0.47 m to the right for every metre of distance, 25 degrees. At a depth of 1.2 m it is 0.56 m to the right.

FOCAL LENGTH IN PIXELS: an object of 1 m at a distance of 1 m is f pixels wide. If the pixels are square, f_x and f_y are equal, as here. Some cameras have pixels that are not square.

RESIZING THE PICTURE changes all four numbers. At half the size f_x = 328 and c_x = 247. A classical mistake: make the picture smaller for the neural network and go on using the old numbers. If one cuts off a border, only the centre changes.

The formula is one division for each direction. The complete model with lens and position is in C3.G1.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 2.6);
    const ox = 6.4,
      oy = 2.75;
    s.addShape(S.rect, { x: 7.75, y: 1.75, w: 0.08, h: 1.95, fill: { color: X.T }, line: { type: 'none' }, objectName: 'Picture plane' });
    D.line(s, ox, oy, 12.4, oy, { w: 1.5, color: X.G, dash: 'dash' });
    D.dot(s, ox - 0.13, oy - 0.13, 0.26, X.INK, '');
    D.line(s, ox, oy, 11.6, 1.75, { w: 2.5, color: X.A });
    D.dot(s, 11.48, 1.62, 0.26, X.P, '');
    D.dot(s, 7.71, 2.42, 0.16, X.A, '');
    D.line(s, 11.6, 1.9, 11.6, oy, { w: 2, color: X.S, both: true });
    text(s, 'X', 11.75, 2.1, 0.4, 0.35, 18, { bold: true, color: X.S });
    D.line(s, ox, 3.35, 11.6, 3.35, { w: 2, color: X.S, both: true });
    text(s, 'Z', 9.5, 3.4, 0.5, 0.35, 18, { bold: true, color: X.S });
    text(s, 'lens', 6.0, 2.92, 0.8, 0.3, 14, { align: 'center' });
    text(s, 'picture', 7.35, 1.42, 0.9, 0.3, 14, { color: X.T, bold: true, align: 'center' });
    text(s, 'cup', 11.8, 1.52, 0.7, 0.35, 15, { bold: true });
    text(s, 'u', 7.95, 2.13, 0.4, 0.3, 17, { bold: true, color: X.A });
  }
  D.card(s, 5.7, 4.1, 7.03, 1.1);
  D.eq(s, EQ + 'pin', 5.85, 4.1, { fs: 20, w: 6.73, h: 1.1 });
  text(s, 'Example: f_x = 656, c_x = 494, pixel 800. (800 − 494) / 656 = 0.47: the cup stands **0.47 m to the side for each metre of distance**.', 5.7, 5.35, 7.03, 0.75, 16);
  text(s, 'Smaller picture, other numbers: all four change.', 5.7, 6.2, 7.03, 0.4, 16, { bold: true, color: X.A });

  s = D.slide(
    'Title only',
    'Real lenses bend straight lines',
    null,
    `DISTORTION (3 min)
Left: the picture of a wide-angle lens. Hold a ruler to the upper edge of the back wall: it is bent. In reality it is straight.
Right: the same picture after the correction, with the numbers from the calibration on the next slides.

Points far away from the centre are pulled inwards, the more the farther out. Two or three additional numbers (k1, k2 …) describe this. The formula is in C3.G1.

WHAT DOES IT MATTER? At the edge of the picture the direction would be wrong by several degrees. A cup there would be missed by centimetres.

Corrected pictures lose something at the border. For very wide lenses (fisheye) one needs another formula.

Ask: "Do we need the correction for recognising a chair?" Usually not. A network recognises a bent chair, too. "And for measuring?" Yes.`,
  );
  D.img(s, A + 'A3_part2_slide22_topic5_dist_raw.jpg', 0.6, 1.35, 5.95, (5.95 * 640) / 960, 'Room seen through a wide-angle lens: the straight edges of the wall and floor are bent');
  D.img(s, A + 'A3_part2_slide22_topic5_dist_ok.jpg', 6.78, 1.35, 5.95, (5.95 * 640) / 960, 'The same picture after correction: straight edges are straight');
  text(s, 'As the camera delivers it: the wall is bent', 0.6, 5.42, 5.95, 0.35, 17, { bold: true, color: X.A });
  text(s, 'After the correction: straight is straight', 6.78, 5.42, 5.95, 0.35, 17, { bold: true, color: X.OK });
  key(s, 'The farther a point is from the centre, the more it is shifted. **For recognising** objects this hardly matters. **For measuring** it does.', 5.9, 0.85, 18);

  s = D.slide(
    'Text left',
    'Sixteen pictures of a checkerboard',
    [
      'How does one find the four numbers and the bending? With something known: a **checkerboard**, printed and glued on a flat plate.',
      'A program finds the corners in each picture. We know where they are on the board.',
      'Then the computer searches for the numbers with which **all corners of all pictures** fit best.',
      'Tilt the board, and go into the corners of the picture. Otherwise the pictures say little about f and the bending.',
    ],
    `HOW TO DO IT (3 min)
The method is from Zhengyou Zhang, 2000. Before that one needed expensive objects that were made to a hundredth of a millimetre. Today it is a function in OpenCV, and one can do it with a phone and 20 lines of Python.

RECIPE: board on a flat plate, not on loose paper. 15 to 20 pictures (the documentation of OpenCV asks for at least 10). Tilt the board by 30 to 45 degrees in different directions. Fill the whole picture area, corners too. Keep focus and zoom fixed. Light it well, no motion blur.

WHY TILT? If the board is always parallel to the camera, a larger f and a larger distance give the same picture. The program cannot separate them.

The robot arm can do the same with a camera on its hand; then one also gets the position of the camera on the hand (hand-eye calibration, A2.G3).`,
  );
  await fig(s, A + 'A3_part2_slide23_topic5_cb.jpg', 'Several pictures of a checkerboard from different sides, the corners are marked with coloured circles', {
    key: 'Known: all squares are 30 mm wide, and the board is flat. **Everything else is calculated from that.**',
    src: `Method: ${cites('zhang2000')}. Program: ${cites('opencv_calib')}.`,
  });
  D.deeper(s, 'A3.G16', 'What is minimised');

  s = D.slide(
    'Title only',
    'What the calibration found',
    null,
    `RESULT (3 min)
We did this with OpenCV on 16 pictures from our own simulated camera. In a simulation the true numbers are known, so we can compare. With a real camera one cannot, and one needs another test.

THE REMAINING ERROR: put the found numbers into the formula, calculate where each corner should be, and compare with the picture. On average (root mean square) 0.07 pixels are left. For a real camera with a real board some tenths of a pixel are good.

THE LAST ROW is the interesting one. If the model does not know that a lens bends, the program still delivers four numbers, without any warning. The remaining error is 2.6 pixels, 38 times larger, and f is wrong by one per cent. The large remaining error is the warning.

A small remaining error alone is no proof. It says that the model fits THESE pictures. So keep a few pictures for the test. With twelve pictures for the calibration and four for the test we got 0.07 and 0.05 pixels.`,
  );
  {
    const a = J.resid1,
      b = J.resid0;
    D.table(
      s,
      [
        ['Number', 'Truth', 'Found', 'Found without a model of the bending'],
        ['**f_x**, focal length sideways', '656.1', a.fx.toFixed(1), `[[a|${b.fx.toFixed(1)}]]`],
        ['**f_y**, focal length up and down', '656.1', a.fy.toFixed(1), `[[a|${b.fy.toFixed(1)}]]`],
        ['**c_x**, centre sideways', '493.5', a.cx.toFixed(1), `[[a|${b.cx.toFixed(1)}]]`],
        ['**c_y**, centre up and down', '310.5', a.cy.toFixed(1), `[[a|${b.cy.toFixed(1)}]]`],
        ['**Error that is left**, in pixels', '', `[[k|${a.err.toFixed(2)}]]`, `[[a|${b.err.toFixed(2)}]]`],
      ],
      { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 1.9, 1.9, 4.33], fs: 19, rowH: [0.55, 0.6, 0.6, 0.6, 0.6, 0.65] },
    );
  }
  key(s, 'A model that is too simple also delivers numbers, without a warning. **The error that is left shows it.**', 5.35, 1.0);
  src(s, 'Our calculation with OpenCV on 16 pictures of a simulated camera, 960 × 640 pixels.');
  D.deeper(s, 'A3.G16', 'Reading what is left');

  s = D.slide(
    'Title only',
    'Two degrees between laser and camera',
    null,
    `WHERE DOES THE SENSOR SIT? (3 min)
A laser scanner and a camera are mounted on the same robot. Each coloured dot is a distance from the laser, drawn into the picture of the camera. Orange is near, blue is far.

Left: we know exactly how the laser is mounted relative to the camera. All dots of the chair lie on the chair.
Right: the angle in the program is wrong by 2 degrees. That can happen when somebody bumps against the sensor. The dots are shifted by about 22 pixels in the middle of the picture and by about 30 near its edge. The gap beside the chair now seems to be as near as the chair.

2 degrees sound harmless. At 3 m they are 10 cm: 300 cm x tan(2 degrees) = 10.5 cm.

Turned by how much (three angles), shifted by how much (three distances): these six numbers are called the extrinsics. It is the chain of frames of A2.1. One finds them by showing a board to both sensors at the same time.

THIS PICTURE IS ALSO THE BEST TEST. Every robot with camera and laser should have a program that draws it. One look per day is enough.`,
  );
  D.img(s, A + 'A3_part2_slide24_topic5_ext_ok.jpg', 0.6, 1.35, 5.95, (5.95 * 560) / 960, 'Laser points drawn into the camera picture: they lie on the objects');
  D.img(s, A + 'A3_part2_slide24_topic5_ext_bad.jpg', 6.78, 1.35, 5.95, (5.95 * 560) / 960, 'The same points with a mounting angle wrong by two degrees: they lie next to the objects');
  text(s, 'Mounting angle right: laser and camera agree', 0.6, 4.92, 5.95, 0.35, 17, { bold: true, color: X.OK });
  text(s, 'Wrong by 2°: the points lie beside the chair', 6.78, 4.92, 5.95, 0.35, 17, { bold: true, color: X.A });
  D.card(s, 0.6, 5.45, 12.13, 1.15);
  text(
    s,
    ['How is the laser turned and shifted relative to the camera? These six numbers are the **extrinsics**, the four of the lens the **intrinsics**.', 'At a distance of 3 m, 2° become **10 cm**.'],
    0.85, 5.45, 11.6, 1.15, 17, { valign: 'middle', paraSpaceAfter: 4 },
  );
  D.deeper(s, 'A3.G17', 'Angle, place and time');

  s = D.slide(
    'Title only',
    'When to calibrate, and how to test it',
    null,
    `SUMMARY OF A3.5 (3 min)
The last column is the important one. Every test uses something that was not used for the calibration.

Let the students suggest the test before you show the column.

WRITE DOWN date, temperature and serial number with the calibration file. "Which file belongs to which camera?" is a question that costs laboratories whole days.

DISCUSSION: "Should a robot calibrate itself while it is working?" It is attractive and more and more common. The danger: if a sensor slowly fails, the robot calibrates the fault away until it is too large.`,
  );
  D.table(
    s,
    [
      ['Sensor', 'What you need', 'Do it again', 'How to test it'],
      ['**Distance sensor**', 'wall and tape measure', 'when it is replaced', 'another distance'],
      ['**Gyroscope**', 'some seconds of standing still', 'at every start', 'at rest, the angle stays'],
      ['**Accelerometer**', 'a table, six positions', 'at another temperature', 'a tilted position'],
      ['**Camera**', 'checkerboard, 15 to 20 pictures', 'new lens, focus or picture size', 'new pictures, straight edges'],
      ['**Laser to camera**', 'a board that both see', 'after every bump or repair', 'draw the points into the picture'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 3.25, 3.2, 3.48], fs: 17, rowH: [0.5, 0.66, 0.66, 0.66, 0.66, 0.66] },
  );
  key(s, '**Test with something that you did not use for the calibration,** as with training data and test data.', 5.5, 0.95);

  s = D.slide(
    'Text top',
    'Three of the four parts have a name',
    ['The offset is **35 mm**, the largest part. It is the same at every speed, so one known place is enough, with many measurements. If we subtract it, the program says 0.555 m. The tape measure still says 0.50.'],
    `SECOND LOOK BACK (2 min)
590 - 35 = 555. The number is now 55 mm too large, and we know 25 of these: 5 of noise and 20 because the filter is late.

Ask: "What could the last 30 mm be?" Collect ideas. Somebody may say "another offset". Good. How would you find out? Stand still and take 1,000 values: their middle lies 35 mm too high, and only noise and dust are around it. So the last part exists only while the robot MOVES.

That is the hint for the next topic.`,
  );
  balance(s, 'A3_part2_topic5_balance.png', 'The bar of the error: noise 5 mm, filter 20 mm, offset 35 mm, and one field with a question mark, together 90 mm', 2.6);
  key(s, 'At rest the last 30 mm are not there. **They appear only when the robot moves.** What can that be?', 5.45, 0.95);

  // ════════════════ A3.6
  D.section('A3.6 Time synchronisation', 'A3.6');

  s = opener(
    'A3.6',
    'When was it true?',
    ['Every measurement is a message from the past. A robot that moves must know how old its numbers are.'],
    'About 40 minutes',
    `OPENER (1 min)
Two clocks. The right one runs a little slower. At the beginning one does not see it. Then the coloured gap grows. A message comes, the clock is set, and everything starts again. This is how computers keep their time together.

Ask: "How exact is the clock of your laptop?" Without the internet it can be wrong by a second or two per day.

The topic explains two sentences that one hears often: "In the simulation it works, on the robot it swings." "Standing still the map is perfect, when driving it is smeared." In both cases look at the time first.`,
  );
  await D.fit(s, G + 'A3_part2_slide26_topic6_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: two clocks drift apart until a message sets the second one');

  s = D.slide(
    'Text left',
    'Old news from the camera',
    [
      'A box moves on a conveyor belt at 0.5 m/s. Picture, transfer, neural network: when the program knows the position, the picture is **0.2 seconds old**. The box has moved 10 cm.',
      'The upper gripper uses the old position and closes in the air.',
      'The lower gripper has the same camera and the same delay. But its picture carries a **time stamp**: the time at which it was taken. So the program can calculate where the box is now.',
    ],
    `DELAY AND TIME STAMP (3 min)
0.5 m/s x 0.2 s = 10 cm.

The lower gripper is not faster. It knows how old its picture is, and it knows the speed of the belt.

THE CORRECTION HAS AN ASSUMPTION: the speed stays the same. If the belt stops suddenly, the lower gripper is wrong too. So a shorter delay is still better.

LINK TO ROBOT LEARNING: many learned programs calculate a whole sequence of movements for the next second (D3). One reason is that the robot then does not have to wait for the next, late answer.`,
  );
  await fig(s, G + 'A3_part2_slide27_topic6_late.gif', 'Animation: one gripper closes behind the moving box, the other one uses the time stamp and catches it', {
    key: 'A known delay can be corrected. **An unknown delay cannot.**',
  });

  s = D.slide(
    'Text left',
    'Error = speed × delay',
    [
      'Our distance sensor needs **60 ms** until its value is ready. The filter adds **40 ms**.',
      'So our number is on average 100 ms old. In this time the robot rolls **50 mm** nearer to the counter.',
      '20 mm of it belong to the filter. The other **30 mm** are the last field of our bar.',
      'At rest this error is 0.',
    ],
    `THE MOST USEFUL FORMULA OF THIS TOPIC (3 min)
v is the speed, Delta t the delay.

Let the students calculate the rows of the table before you show the last column.

ON AVERAGE: the median takes sometimes an older and sometimes a younger value. This time it took the third one, which is 60 + 60 = 120 ms old. A program does not calculate with that, it uses the average of 100 ms. The 10 mm of difference are part of the "noise" in the bar.

THE SIGN: our robot drives towards the counter, so the old distance is too large. If it drives away, the old distance is too small. In both cases: true now = old value + change since then. The change is speed times delay, with its sign.

A CAR at 50 km/h moves 13.9 m per second, in 0.1 s 1.4 m.

THIS IS THE CONNECTION TO CONTROL: a controller that acts on a number that is 100 ms old corrects an error that has changed meanwhile. How much delay a controller can bear is calculated in A6.

EXPERIMENT 7 of the exercise: one can hide a delay in the offset (0.035 + 0.050 = 0.085). It works, as long as the speed stays the same.`,
  );
  formula(s, EQ + 'late', '', 5.7, 1.35, 7.03, 1.25, { fs: 24 });
  D.table(
    s,
    [
      ['What moves', 'Speed', 'Delay', 'Error'],
      ['**Our robot**, sensor and filter', '0.5 m/s', '0.1 s', '**5 cm**'],
      ['The same robot, faster', '1 m/s', '0.1 s', '10 cm'],
      ['A person who walks', '1.4 m/s', '0.15 s', '21 cm'],
      ['A car at 50 km/h', '13.9 m/s', '0.1 s', '[[a|1.4 m]]'],
    ],
    { x: 5.7, y: 2.85, w: 7.03, colW: [3.1, 1.35, 1.18, 1.4], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52, 0.52] },
  );
  D.card(s, 5.7, 5.6, 7.03, 1.0);
  text(s, 'An **offset** stays the same when the robot drives faster. The error of a **delay** grows with the speed.', 5.95, 5.6, 6.55, 1.0, 17, { valign: 'middle' });

  s = D.slide(
    'Text left',
    'Turning is worse than driving',
    [
      'A robot turns by 90° per second. Its laser scan is 0.1 s old. In this time it has turned by **9°**.',
      'If the program uses the scan as if it were new, the whole room is drawn 9° too far round.',
      'The error grows with the distance: 16 cm at 1 m, 79 cm at 5 m.',
      'This is why a map can be sharp when the robot stands still and **smeared** when it turns. The laser is fine. The time is wrong.',
    ],
    `TURNING (3 min)
90 degrees per second x 0.1 s = 9 degrees = 0.157 radians. The shift is distance x angle: 1 m x 0.157 = 16 cm, 3 m: 47 cm, 5 m: 79 cm.

Compare: driving straight at 0.5 m/s with the same delay gives 5 cm, at every distance.

If you see a smeared map, do not change the mapping program. First stand still, then drive straight, then turn. If only turning is bad, look at the time stamps, and then at the place where the sensor sits: a wrong place moves on a circle when the robot turns (A3.5). A wrong mounting ANGLE shows itself in the other test. When the robot turns on the spot, it only turns the whole map. When the robot drives straight on, the walls move sideways, with 2 degrees by 17 cm after 5 m.

THE SIGN: the robot turns to the left. It draws the old points with its new direction. So everything appears turned too far to the left.

The same holds for a camera on a robot arm or on a head that turns quickly.`,
  );
  await fig(s, A + 'A3_part2_topic6_turning.png', 'View from above: a robot turns left, the walls drawn from an old scan are rotated by nine degrees, 16 cm at 1 m, 47 cm at 3 m, 79 cm at 5 m', {
    key: 'Shift = distance × angle. Far things move most.',
  });

  s = D.slide(
    'Text top',
    'Where the time goes',
    ['An arm with a camera grasps a moving object. From the light that falls on the camera to the first movement of the gripper it takes **135 ms**. The neural network needs only a third of it.'],
    `DELAY BUDGET (4 min)
The values are an example with typical sizes, not a measurement of one product. Let the students say which field they would shorten first.

EXPOSURE: 10 ms. The camera collects light. The time of the picture is the middle of the exposure.
TRANSFER: 25 ms for reading out the chip and sending the picture.
WAITING: 20 ms. The picture waits because the program is still busy with the last one. This is the easiest one to remove: always take the newest picture and throw the old ones away. Many camera programs keep a queue of several pictures. Then one works on pictures that are some tenths of a second old, without any error message.
NETWORK: 45 ms.
PLANNING: 15 ms.
MOTOR: 20 ms until the arm really moves.
Sum: 135 ms. At 0.5 m/s this is 7 cm.

HOW TO MEASURE IT: film a running stopwatch on a screen, show the camera picture beside it, and take a photograph of both. The difference is the delay from the light to the screen. It takes five minutes.`,
  );
  const T = [
    ['Exposure', 10, X.S],
    ['Transfer', 25, X.S],
    ['Waiting', 20, X.G],
    ['Neural network', 45, X.T],
    ['Planning', 15, X.T],
    ['Motor', 20, X.A],
  ];
  const timeline = (s, y, h, names) => {
    const k = 12.13 / 135;
    let t = 0;
    T.forEach((r, i) => {
      const x = 0.6 + t * k,
        w = r[1] * k;
      s.addText(r[1] >= 15 ? r[1] + ' ms' : String(r[1]), { shape: S.rect, x: x + 0.02, y, w: w - 0.04, h, fill: { color: r[2] }, color: X.W, fontSize: 18, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: r[0] });
      if (names) text(s, r[0], i === 0 ? x : x + (w - Math.max(w, 1.75)) / 2, y - 0.42, Math.max(w, 1.75), 0.36, 16, { bold: true, color: r[2], align: i === 0 ? 'left' : 'center' });
      t += r[1];
    });
  };
  timeline(s, 3.15, 1.0, true);
  D.line(s, 0.62, 4.45, 12.71, 4.45, { both: true, w: 2.5, color: X.INK });
  text(s, '135 ms, 7 cm at 0.5 m/s', 0.6, 4.52, 12.13, 0.4, 18, { bold: true, align: 'center' });
  key(s, '**The cheapest repair:** never let pictures wait. Take the newest one and throw the others away.', 5.4, 0.95);
  src(s, 'Example with typical values, no measurement of one product.');

  s = D.slide(
    'Text top',
    'The time stamp belongs where the light arrives',
    ['The same 135 ms. When should the program write down the time? Many write “now” when the picture **arrives**. That is already 30 ms too late.'],
    `WHERE TO PUT THE STAMP (3 min)
The right moment is the middle of the exposure: 5 ms after its start. The picture arrives after 10 + 25 = 35 ms. The difference is 30 ms, 1.5 cm at 0.5 m/s.

The worse part: the transfer does not always take 25 ms. If the wire is busy, it takes longer. So the error changes from picture to picture, and one cannot subtract it.

ORDER OF PREFERENCE
1. The camera writes the time itself, with a clock that is compared with the others.
2. The driver writes the time when the first bytes arrive and subtracts the known time of the transfer.
3. "Now" in the program: only for slow robots.

FOR OUR DISTANCE SENSOR the same: the driver should give the time at which the light was measured, 60 ms before the value is ready. Then every program behind it can calculate the age by itself: age = now - stamp.

In ROS 2 the stamp is in the header of each message (C1).`,
  );
  timeline(s, 2.75, 0.85, false);
  {
    const k = 12.13 / 135;
    D.line(s, 0.6 + 5 * k, 4.75, 0.6 + 5 * k, 3.65, { color: X.OK, w: 3.5, arrow: true });
    text(s, ['[[k|Right: the middle of the exposure]]', 'set by the camera'], 0.6, 4.82, 2.9, 0.95, 17);
    D.line(s, 0.6 + 35 * k, 4.75, 0.6 + 35 * k, 3.65, { color: X.A, w: 3.5, arrow: true });
    text(s, ['[[a|Often seen: “now”]]', 'when the picture arrives: 30 ms too late'], 3.7, 4.82, 4.2, 0.95, 17);
    D.line(s, 0.6 + 100 * k, 4.75, 0.6 + 100 * k, 3.65, { color: X.A, w: 3.5, arrow: true });
    text(s, ['[[a|Worst: “now” after the network]]', '95 ms too late'], 8.6, 4.82, 4.1, 0.95, 17);
  }
  key(s, 'The delay of the transfer changes from picture to picture. **So it cannot be subtracted afterwards.**', 5.9, 0.75, 18);

  s = D.slide(
    'Text left',
    'One lost picture on Mars',
    [
      'On 22 May 2021 the small helicopter **Ingenuity** flew on Mars at 4 m/s. A camera took 30 pictures of the ground per second.',
      'After 54 seconds **one picture was lost**. From then on the pictures carried **wrong times**.',
      'The flight computer compared each picture with the wrong moment and corrected movements that did not exist. The helicopter swung by more than 20°.',
      'It landed safely, about 5 m from the planned place.',
    ],
    `A TRUE STORY (3 min)
The source is a report of NASA by the chief pilot of the helicopter.

WHY DID IT SURVIVE? The engineers had left a wide margin: the controller could bear errors in the timing. And in the last part of the descent the program does not use the pictures.

A CALCULATION: 30 pictures per second are 33 ms from picture to picture. At 4 m/s that is 13 cm. NASA does not say how large the error of the stamps was; one picture is the smallest that the story suggests.

Ask: "Would a test on the ground have found this?" Only a test in which pictures are lost on purpose. A good question for every project: what happens if one message is missing?

Another robot, the same mistake: a list of times and a list of pictures, matched by counting. As soon as one is missing, all others are wrong. Give each picture its own stamp and keep them together.`,
  );
  await fig(s, A + 'A3_part2_topic6_lost_picture.png', 'A row of pictures with their time stamps: after one lost picture all stamps are wrong', {
    key: 'The pictures were good. **The times were wrong.**',
    src: `${cites('nasa_flight6')}. Drawing: ours.`,
  });

  s = D.slide(
    'Text left',
    'One picture, many moments',
    [
      'Many cameras do not take the whole picture at once. They expose and read it **line by line**, from top to bottom. This is a **rolling shutter**; it often takes 10 to 30 ms.',
      'If something moves meanwhile, the lower part of the picture is newer than the upper part. Straight blades look bent.',
      'A **global shutter** takes all pixels at the same moment.',
      'A turning laser scanner has the same effect: its first and last point are 0.1 s apart.',
    ],
    `ROLLING SHUTTER (3 min)
The picture on the right was calculated line by line from the propeller on the left.

DEMONSTRATION: film a turning fan with a phone, or take a photograph out of a moving train. The masts lean.

DATA SHEET EXAMPLE: the RealSense D435i has a global shutter for depth. If the robot turns quickly, the colour picture of a camera with a rolling shutter and the depth picture do not fit together.

LASER SCANNER: 10 turns per second, robot at 1 m/s. Between the first and the last point of a turn the robot has moved 10 cm. If one treats the scan as one moment, the wall has a step. The repair is called deskewing: every point gets its own time and is shifted by the movement of the robot, which comes from wheels and IMU (C4).

So the question "when was it true?" can have a different answer for each pixel.`,
  );
  await fig(s, G + 'A3_part2_slide29_topic6_roll.gif', 'Animation: a propeller turns while its picture is read line by line, the blades in the picture are bent', {
    key: 'For fast robots: global shutter, or a time for **each line** and **each point**.',
    src: `Global shutter for depth, an example: ${cites('realsense_d435i')}.`,
  });

  s = D.slide(
    'Text left',
    'Every device has its own clock',
    [
      'A time stamp from the camera and one from the computer can only be compared if both clocks agree.',
      'Each device counts time with a small quartz crystal. Suppose that it is wrong by 20 **millionths**, a usual size.',
      'That sounds like nothing. After one hour it is 72 ms, after one day **1.7 seconds**.',
      'Our robot rolls 86 cm in 1.7 seconds. So clocks must be compared again and again.',
    ],
    `CLOCKS (3 min)
20 millionths are written 20 ppm, parts per million. This is our example; the data sheet of the crystal has the number of your device. (The time protocol NTP assumes 15 ppm.) Times 3,600 s = 0.072 s per hour. Times 86,400 s = 1.7 s per day.

Two devices can drift in opposite directions, then the difference is up to twice as much.

THE CRYSTAL also changes with the temperature. A robot that goes from a warm hall into a cold store changes the speed of its clocks.

AN EASY SOLUTION FOR SMALL PROJECTS: connect all sensors to one computer and let the drivers write the time with one clock. Then there is nothing to compare. The delay of the transfer remains.

With two computers or a laser scanner that has its own clock one needs the method of the next slide.`,
  );
  big(s, 5.7, 1.35, 2.25, '72 ms', 'after one hour', X.S, 1.35);
  big(s, 8.09, 1.35, 2.25, '1.7 s', 'after one day', X.T, 1.35);
  big(s, 10.48, 1.35, 2.25, '86 cm', 'our robot in 1.7 s', X.A, 1.35);
  D.card(s, 5.7, 2.95, 7.03, 1.1);
  D.eq(s, EQ + 'ppm', 5.9, 2.95, { fs: 22, w: 6.6, h: 1.1 });
  {
    const h = [0, 4, 8, 12, 16, 20, 24];
    lines(s, h, [['Difference', h.map((t) => +(t * 3600 * 2e-5).toFixed(3)), 'a']], 5.7, 4.2, 7.03, 2.4, { title: 'Difference in seconds, never compared', xt: 'Hours', x1: 24, xu: 4, xf: '0', lo: 0, hi: 2, unit: 0.5, alt: 'Line chart: the difference of two clocks grows to 1.7 seconds in 24 hours' });
  }

  s = D.slide(
    'Text left',
    'How can two clocks be compared?',
    [
      'The reference clock sends: “It is now 1,000.” The sensor receives this at 1,503 on its own clock. How much of the 503 is the way, and how much is the error of the clock?',
      'So the sensor sends **a second message back**. On the way there the error of the clock is added, on the way back it is subtracted.',
      'Half the sum gives the way, 3 µs. Half the difference gives the error, 500 µs.',
    ],
    `COMPARING CLOCKS (4 min)
Cover the right half and let the students calculate.

t1 = 1,000 (reference sends), t2 = 1,503 (sensor receives), t3 = 1,600 (sensor sends), t4 = 1,103 (reference receives).
There: 503 = delay + offset. Back: -497 = delay - offset.
Add: 6 = 2 x delay, so delay = 3. Subtract: 1,000 = 2 x offset, so offset = 500.

"Offset" here is the error of the clock, the same word as for a sensor: it always shows this much too much.

THE ASSUMPTION: both ways take equally long. If one message has to wait in a network switch, the result is wrong by half of the difference. A3.G18 shows how one notices it.

EVERYDAY EXAMPLE: you write to a friend "It is 12:00 here". He answers: "Your letter came at 12:10 on my clock, I write at 12:20". It arrives at 12:12 on your clock. There 10, back -8. His clock is 9 minutes fast, and a letter takes 1 minute.

The radio anchors in part 1 used the same idea of a message there and back.`,
  );
  await fig(s, G + 'A3_part2_slide31_topic6_ptp.gif', 'Animation: four time stamps of two messages between two clocks and the calculation of delay and clock error', {});
  D.card(s, 5.7, 5.15, 3.4, 1.4);
  D.eq(s, EQ + 'ptpo', 5.75, 5.15, { fs: 17, w: 3.3, h: 1.4 });
  D.card(s, 9.33, 5.15, 3.4, 1.4);
  D.eq(s, EQ + 'ptpd', 9.38, 5.15, { fs: 17, w: 3.3, h: 1.4 });
  D.deeper(s, 'A3.G18', 'When one way is longer');

  s = D.slide(
    'Title only',
    'How well can clocks agree?',
    null,
    `METHODS (2 min)
NTP is the Network Time Protocol, PTP the Precision Time Protocol (IEEE 1588). The calculation is the one of the last slide in both. How exact the result is depends most on the place where the time is written down. In a program the message waits for an unknown time in the operating system. With hardware stamps the network chip writes the time when the message leaves the plug.

THE METHOD AND THE PLACE ARE TWO THINGS: PTP also runs with stamps written by a program, and NTP can use stamps of the network chip, for example with the program chrony on Linux, if the chip can do it. The table shows usual cases.

NTP: in a quick local network the clocks agree within a few hundred microseconds; if they compare themselves only seldom, some tens of milliseconds.

SATELLITES: a receiver gives one exact pulse per second. That is why many outdoor robots have a satellite antenna even if they do not need the position. The laser scanner Mid-360, for example, accepts PTP or the pulse of a satellite receiver.

THE LAST COLUMN is speed x error for a robot at 2 m/s. For our meal robot NTP in a local network is good enough: the 100 ms of sensor and filter are far larger. Choose the method that makes the error small compared with the others.`,
  );
  D.table(
    s,
    [
      ['How clocks are compared', 'They agree within about', 'At 2 m/s this is'],
      ['**Not at all**, after one day', '1.7 s', '[[a|3.5 m]]'],
      ['**NTP**, compared only seldom', 'some tens of ms', 'some cm'],
      ['**NTP** in a quick local network, usual setup', 'some hundred µs', 'below 1 mm'],
      ['**PTP**, stamps written by a program', 'some tens of µs', 'below 0.2 mm'],
      ['**PTP**, stamps written by the network chip', 'below 1 µs', 'below 0.002 mm'],
      ['**Pulse of a satellite receiver**', 'below 0.1 µs', 'below 0.0002 mm'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.6, 3.5, 3.03], fs: 18, rowH: [0.52, 0.58, 0.58, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, 'For a slow robot, NTP in a local network is enough. **Compare the error with the other delays first.**', 5.6, 0.85, 18);
  src(s, `${cites('rfc5905', 'oracle_aboutptp', 'zedf9p_datasheet')}. NTP with stamps of the network chip: ${cites('chrony_conf')}.`);

  s = D.slide(
    'Text left',
    'Three sensors, three rhythms',
    [
      'The camera takes 30 pictures per second, the laser makes 10 turns, the wheels give 100 values. They never fit together exactly.',
      'We want to know: where was the robot when **this picture** was taken?',
      '**First way:** take the wheel value that is nearest in time. Here it is wrong by 5 ms at most.',
      '**For the laser** the nearest scan can be 50 ms away. At 0.5 m/s that is 2.5 cm.',
    ],
    `MATCHING MEASUREMENTS (3 min)
The drawing: three rows of dots, one for each sensor, over 0.3 seconds. The amber line is the moment of one picture. Ask: "Which wheel values lie beside it? Which scan is nearest?"

Nearest value: the error is at most half the time between two values, if there is one on each side. Wheels: 10 ms / 2 = 5 ms. Laser: 100 ms / 2 = 50 ms.

THE THIRD WAY is a wire: one signal tells all sensors at the same moment: now! This is called a hardware trigger. The two pictures of a stereo camera are taken like this. If the cameras are 12 cm apart and the right picture came 5 ms later, an object that moves sideways at 1 m/s at a distance of 2 m would appear 4% too near or too far, 9 cm.

In ROS 2 ready-made tools find messages that belong together (message_filters) and calculate the pose of a frame at a given time (tf2). The error message "extrapolation into the future" means that somebody asks for a time that is newer than the newest pose in the list. Usually the pose is still on its way: wait for it (tf2 has a waiting time for this). If waiting does not help, compare the clocks and the stamps.`,
  );
  {
    D.card(s, 5.7, 1.35, 7.03, 3.5);
    const x0 = 7.05,
      w = 5.35;
    [
      ['Camera', 9, 0.035, X.T, 2.05],
      ['Laser', 3, 0.06, X.S, 2.9],
      ['Wheels', 30, 0.004, X.A, 3.75],
    ].forEach((r) => {
      text(s, r[0], 5.9, r[4] - 0.03, 1.1, 0.32, 17, { bold: true, color: r[3], valign: 'middle' });
      D.line(s, x0, r[4] + 0.13, x0 + w, r[4] + 0.13, { color: X.G, w: 1 });
      for (let i = 0; i < r[1]; i++) {
        const u = i / r[1] + r[2] / 0.3;
        if (u < 1) D.dot(s, x0 + u * w - (r[1] > 20 ? 0.055 : 0.1), r[4] + (r[1] > 20 ? 0.075 : 0.03), r[1] > 20 ? 0.11 : 0.2, r[3], '');
      }
    });
    const xt = x0 + (4 / 9 + 0.035 / 0.3) * w;
    D.line(s, xt, 1.85, xt, 4.15, { color: X.P, w: 3.5 });
    text(s, 'this picture', xt - 1.2, 1.45, 2.4, 0.35, 16, { bold: true, align: 'center' });
    text(s, '0.3 seconds', x0, 4.3, w, 0.35, 15, { color: X.G, align: 'right' });
  }
  D.card(s, 5.7, 5.05, 7.03, 1.35);
  text(s, '**Nearest value:** the time is wrong by at most half the distance between two values. For the laser that is 50 ms.', 5.95, 5.05, 6.55, 1.35, 18, { valign: 'middle' });

  s = D.slide(
    'Text left',
    'Better: calculate the value between two',
    [
      'The picture was taken at 0.304 s. The wheels were read at 0.300 s and at 0.310 s.',
      'The picture lies at **four tenths** of the way between them. So we take four tenths of the way between the two positions: **2.402 m**.',
      'This is called **interpolation**. It works for positions and speeds, not for pictures.',
      'One must wait for the next value, here 6 ms.',
    ],
    `INTERPOLATION (3 min)
Check by hand: (0.304 - 0.300) / 0.010 = 0.4. 2.400 + 0.4 x 0.005 = 2.402.

THE CODE: times and xs are lists with at least two values, the oldest first (from bisect import bisect). The first line asks whether t lies inside the list. If it does not, there is no x: the position is not known, or not known yet. bisect finds the first time after t. At the newest time there is none after it, and min takes the last pair instead. (t-a)/(b-a) is the part of the way, from 0 to 1.

WITHOUT THE FIRST LINE a time outside the list gives a number that looks good, without an error message.

THE HIDDEN CONDITION: both times come from the same clock, or from clocks that were compared. If the clocks differ by 20 ms, the result is 1 cm wrong at 0.5 m/s, and there is no error message.

WAITING: if the next value is not there yet, one has to extrapolate, that is, to continue the last movement. This is riskier: the robot may have braked.

For angles one must be careful near 360 degrees: between 359 and 1 lies 0 and not 180. For orientations in space one uses quaternions (A2.G8).`,
  );
  await fig(s, A + 'A3_part2_topic6_between.png', 'Position of the wheels over time: two measured points at 0.300 and 0.310 s and the calculated point of the picture at 0.304 s, 2.402 m', {});
  D.code(s, `if times[0] <= t <= times[-1]:   # t is inside\n    i = min(bisect(times, t), len(times) - 1)\n    a, b = times[i-1], times[i]\n    x = xs[i-1] + (t-a)/(b-a) * (xs[i]-xs[i-1])`, 5.7, 3.95, 7.03, 1.6, 16);
  D.card(s, 5.7, 5.7, 7.03, 0.9);
  text(s, 'The result is right only if both times come from **the same clock**.', 5.95, 5.7, 6.55, 0.9, 18, { valign: 'middle' });

  s = D.slide(
    'Text top',
    'All nine centimetres are found',
    ['The program now subtracts what it knows: the offset, and speed × delay.  **0.590 − 0.035 − 0.5 × 0.1 = 0.505 m.** The tape measure says 0.500.'],
    `THIRD LOOK BACK (3 min)
Point at each field and let the students say the cause and the correction:
5 mm: noise, that is, what chance leaves: 10 mm because the median took a value that is 120 and not 100 ms old, minus 5 mm of noise in this value. It cannot be subtracted, because it is different each time.
20 mm: the filter, 40 ms on average.
35 mm: the offset.
30 mm: the sensor, 60 ms.

Two corrections stand in the program: OFFSET = 0.035 and DELAY = 0.10 (sensor 60 ms + filter 40 ms).

Go back to the first idea from the beginning: "subtract 9 cm". At 0.5 m/s it nearly works: 85 mm are always there, and the other 5 were chance. At 1 m/s the error is 35 + 100 = 135 mm plus noise, and at rest it is 35 mm. One number cannot correct both.

WHAT IS NEW: we now know how good the number is. In A3.G19 we add up what is left: the noise, and what we do not know exactly about offset, delay and speed. Result: 505 mm, with an uncertainty of about 16 mm. The truth, 500, lies inside.`,
  );
  balance(s, 'A3_part2_topic6_balance.png', 'The bar of the error with four names: noise 5 mm, filter 40 ms late 20 mm, offset 35 mm, sensor 60 ms late 30 mm, together 90 mm', 2.35);
  D.code(s, 'distance = median(last_nine) - OFFSET - speed * DELAY', 0.6, 5.15, 12.13, 0.6, 17);
  text(s, 'The last 5 mm are noise, the part of chance. They are different each time, and **no correction can remove them**.', 0.6, 5.95, 12.1, 0.5, 18);
  D.deeper(s, 'A3.G19', '0.505, and how sure?');

  // ════════════════ A3.9
  D.section('A3.9 Reading a data sheet', 'A3.9');

  s = opener(
    'A3.9',
    'What does the data sheet say, and what is missing?',
    ['A data sheet describes a sensor under certain conditions. Your robot works under other ones. The small words tell you the difference.'],
    'About 30 minutes',
    `OPENER (1 min)
The Wonder Sensor X1 is invented. The large numbers are for a quick look. The small words under them say when the numbers hold. The magnifying glass makes them visible.

Ask: "Which line of this sheet is the most important one?" The last one: "Delay: not stated."

This topic is short on theory and good for discussion. If possible, bring the printed data sheet of a sensor that you have, and let the students search in groups.`,
  );
  await D.fit(s, G + 'A3_part2_slide33_topic9_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: a magnifying glass moves over the data sheet of an invented sensor and shows the small print');

  s = D.slide(
    'Title only',
    'The data sheet had warned us',
    null,
    `THE SHEET OF OUR SENSOR (3 min)
This is the data sheet of the sensor in the exercise. Let the students read the left column first and ask: "What must the program do?" Then compare with what we found with much work.

"Different for each device": the manufacturer cannot tell us the 35 mm. He promises only that it is not more than 40 mm. So we must measure it.

"60 ms": he can tell us the delay, and he did.

"One standard deviation": two of three values are better than 15 mm, one of three is worse.

"Dust can cause single measurements that are much too short": this one sentence decides for the median and against the mean.

So the four parts of the 9 cm were almost completely written on the sheet. Reading it takes five minutes.

What the sheet does NOT say: how it behaves with a black surface, with glass, in the sun. We would have to ask or to test.`,
  );
  D.table(
    s,
    [
      ['Line in the data sheet of our sensor', 'What it means for the program', 'Part of the 9 cm'],
      ['Noise (one standard deviation): 15 mm', 'use several values', '5 mm are left'],
      ['Dust can cause single measurements that are much too short', 'use a median', 'it needs 40 ms: 20 mm'],
      ['Offset: up to 40 mm, different for each device, constant', 'measure it once, subtract it', '35 mm'],
      ['Delay from measurement to output: 60 ms', 'note the time, correct with the speed', '30 mm'],
      ['Range: 0.02 to 3 m. 100 measurements per second', 'mark values outside as not valid', ''],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.6, 3.93, 2.6], fs: 18, rowH: [0.52, 0.62, 0.78, 0.78, 0.62, 0.62] },
  );
  key(s, 'All four causes were in the sheet. **Read it before you write the program.**', 5.6, 0.95);

  s = D.slide(
    'Title only',
    'A real data sheet, read with a pencil',
    null,
    `READING A REAL SHEET (4 min)
The values come from the manual of the LDS-03, the laser scanner of newer TurtleBot3 robots. It is a good sensor for its price. Our own selection of lines.

Cover the right column and let the students find the questions.

ACCURACY: 10 mm near the robot, 20 mm beyond 1 m. With which surface was it measured? The sheet does not say.
4,000 measurements per second at 10 turns: 400 per turn, one every 0.9 degrees. What that means for a chair leg comes in a few slides. The small print says that the number of turns may differ from device to device, and the angle with it. 9 turns: one point every 0.81 degrees, a new turn every 111 ms. 11 turns: 0.99 degrees, 91 ms. So measure the turns of your own device.
LIGHT: 60,000 lux. Lux says how much light falls on a surface. Full sun in summer can be above it. Its predecessor LDS-02 allows only 25,000. So: test it outdoors before you rely on it.
LIFETIME: 10,000 hours. A delivery robot that works 8 hours a day reaches this after 3.4 years. The predecessor has 1,000 hours, that is four months.
DELAY: not in the sheet. Measure it: turn the robot at a known speed and look how far a wall is turned (A3.6).

THREE HABITS: look for the conditions, for the lines that are missing, and for the words "up to" and "typical".`,
  );
  D.table(
    s,
    [
      ['Line in the data sheet', 'What it means', 'What a careful reader asks'],
      ['Range: 0.05 to 12 m', 'nothing nearer than 5 cm', 'Does it see the robot itself?'],
      ['Accuracy: ±10 mm up to 1 m, ±20 mm beyond', 'good enough for driving', 'On which surface?'],
      ['4,000 measurements per second, 10 turns', 'one point about every 0.9°', 'How fast does mine turn?'],
      ['Ambient light: up to 60,000 lux', 'fine indoors', 'What happens in full sun?'],
      ['Lifetime: 10,000 hours', 'at 8 hours a day 3.4 years', 'Who changes it then?'],
      ['Delay', '[[a|not in the sheet]]', '**Measure it yourself**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.7, 3.4, 4.03], fs: 17, rowH: [0.5, 0.58, 0.74, 0.58, 0.58, 0.58, 0.58] },
  );
  key(s, 'Look for the **conditions**, for what is **missing**, and for the words **“up to”** and **“typical”**.', 5.75, 0.8);
  src(s, `Laser scanner LDS-03, own selection of lines, December 2026: ${cites('lds03_manual')}.`);

  s = D.slide(
    'Title only',
    'Four words that sound alike',
    null,
    `A SMALL DICTIONARY (3 min)
RESOLUTION: the smallest step. A 12-bit encoder has steps of 0.088 degrees, even if it sits on a crooked shaft.

REPEATABILITY: go away, come back, compare. For arms this is defined in the standard ISO 9283. In one measurement an industrial arm came back within 0.04 mm.

ACCURACY: how far from the truth. The same arm was up to 0.65 mm away from the programmed straight line.

NOISE: the spread at rest. Our sensor: 15 mm.

Exercise for the class: a sensor has a resolution of 1 mm, a noise of 15 mm and an offset of 35 mm. Which of the three numbers would the seller print in large letters?

If a sheet says only "precision 3 mm", one does not know which of the four is meant. Ask, or measure.`,
  );
  D.table(
    s,
    [
      ['Word', 'The question behind it', 'Example'],
      ['**Resolution**', 'How small is one step?', 'our distance sensor: 1 mm'],
      ['**Noise**', 'How much does the value change at rest?', 'our distance sensor: 15 mm'],
      ['**Repeatability**', 'Does it come back to the same place?', 'an industrial arm: within 0.04 mm'],
      ['**Accuracy**', 'How far is it from the truth?', 'the same arm: up to 0.65 mm along a line. Our sensor: 35 mm, and the noise'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.3, 4.7, 5.13], fs: 19, rowH: [0.55, 0.7, 0.7, 0.7, 0.85] },
  );
  key(s, 'Fine steps say nothing about the truth. **Our sensor counts millimetres and is wrong by 35 of them.**', 5.3, 1.0);
  src(s, `One arm, measured with a laser: ${cites('slamani2012')}.`);

  s = D.slide(
    'Title only',
    'Small words that change a number',
    null,
    `SMALL PRINT (3 min)
ONE SIGMA: if the noise has the form of a bell, 32% of the measurements are worse than one sigma. For a promise one needs two or three sigma. The small print of this scanner (Mid-360) also says how it was tested: at 25 °C, on a surface that reflects 80% of the light. On a dark surface or in the heat it can be worse.

RANGE: the sheet gives two values, 40 m on a surface that reflects 10% of the light, 70 m on one that reflects 80%. A black car reflects less than 10%.

UP TO: the camera D435i lists up to 1280 x 720 pixels and up to 90 pictures per second. The page does not say whether both are possible at the same time. Ask before you plan with it.

A CONDITION THAT IS MISSING: the ultrasonic sensor HC-SR04 is sold with 3 mm of accuracy, and its manual calculates with a speed of sound of 340 m/s. The real speed depends on the temperature. From 20 to 10 degrees it changes by 1.75%. At 2 m that is 3.5 cm, ten times more than the 3 mm.

TYPICAL: a normal device under good conditions. If the sheet also gives a maximum, plan with the maximum.`,
  );
  D.table(
    s,
    [
      ['Small word', 'Example', 'What to keep in mind'],
      ['**1σ**', '3D laser scanner: at most 2 cm (1σ) at 10 m', 'one of three points can be worse than 2 cm'],
      ['**at 10% reflection**', 'the same scanner: 40 m. At 80%: 70 m', 'dark objects are seen later'],
      ['**up to**', 'depth camera: up to 1280 × 720, up to 90 per second', 'both at the same time? Ask'],
      ['**(no condition)**', 'ultrasonic sensor: 3 mm', 'air that is 10 °C colder adds 3.5 cm at 2 m'],
      ['**typical**', 'offset of an accelerometer: 0.02 g', 'your device can be worse'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 5.0, 4.53], fs: 18, rowH: [0.52, 0.66, 0.66, 0.72, 0.72, 0.66] },
  );
  key(s, 'Ask of every number: **on which surface, how warm, how far away, how often?**', 5.6, 0.9);
  src(s, `${cites('livox_mid360', 'realsense_d435i', 'hcsr04_datasheet', 'bmi088_datasheet')}. December 2026. Air: our calculation.`);

  s = D.slide(
    'Text left',
    'From the task to a number',
    [
      'Begin with the **task**, then look for the sensor. The meal robot rolls through a corridor at v = 1 m/s. How far must it see?',
      'It needs t = 0.2 s to **react**: old data, calculating, motor. That is 20 cm.',
      'It **brakes** with a = 1 m/s² (the soup stays in the bowl): 50 cm. We add a **reserve** of 30 cm.',
      'Together **1 metre**. At 2 m/s it is 2.7 m, because the braking distance grows with the square of the speed.',
    ],
    `FROM TASK TO REQUIREMENT (4 min)
The formula: v speed, t reaction time, a braking (how much speed is lost per second). v x t is the way during the reaction, v² / 2a the way while braking.

1 m/s: 0.2 + 0.5 + 0.3 = 1.0 m. 2 m/s: 0.4 + 2.0 + 0.3 = 2.7 m. 0.5 m/s: 0.1 + 0.125 + 0.3 = 0.53 m.

The reaction time comes from the delay budget of A3.6, and 0.1 s of it is our distance sensor.

These are the numbers of part 1. There we decided that for people the robot must see at least 3 m ahead, because they walk towards it.

A REQUIREMENT IS A SENTENCE THAT CAN BE TESTED. "The robot should see well" is not one. "It detects a leg of 3 cm at 1 m in 99 of 100 trials" is one. E2 uses this for whole robots.

Exercise for groups: write the requirement for a robot that (a) mows the lawn, (b) cuts tomatoes, (c) helps an old person to stand up.`,
  );
  {
    const x0 = 5.95,
      k = 6.35;
    D.card(s, 5.7, 1.35, 7.03, 2.95);
    [
      ['reaction', 0.2, X.S, '0.2 m'],
      ['braking', 0.5, X.A, '0.5 m'],
      ['reserve', 0.3, X.G, '0.3 m'],
    ].reduce((t, r) => {
      s.addText(r[3], { shape: S.rect, x: x0 + t * k + 0.02, y: 2.55, w: r[1] * k - 0.04, h: 0.6, fill: { color: r[2] }, color: X.W, bold: true, fontSize: 18, align: 'center', valign: 'middle', margin: 0, objectName: r[0] });
      text(s, r[0], x0 + t * k, 3.2, r[1] * k, 0.32, 16, { bold: true, color: r[2], align: 'center' });
      return t + r[1];
    }, 0);
    s.addShape(S.roundRect, { x: x0, y: 1.75, w: 0.9, h: 0.5, rectRadius: 0.08, fill: { color: X.INK }, line: { type: 'none' }, objectName: 'Robot' });
    D.dot(s, x0 + 0.1, 2.15, 0.22, X.G, '');
    D.dot(s, x0 + 0.58, 2.15, 0.22, X.G, '');
    D.line(s, x0 + 1.0, 2.0, x0 + 1.8, 2.0, { arrow: true, w: 3, color: X.INK });
    text(s, '1 m/s', x0 + 1.9, 1.82, 1, 0.35, 17, { bold: true });
    s.addShape(S.rect, { x: x0 + k + 0.03, y: 1.6, w: 0.16, h: 1.55, fill: { color: X.P }, line: { type: 'none' }, objectName: 'Obstacle' });
    D.line(s, x0, 3.75, x0 + k, 3.75, { both: true, w: 2, color: X.INK });
    text(s, 'must see at least 1.0 m', x0, 3.82, k, 0.35, 17, { bold: true, align: 'center' });
  }
  D.card(s, 5.7, 4.5, 7.03, 1.05);
  D.eq(s, EQ + 'stop', 5.8, 4.5, { fs: 17, w: 6.83, h: 1.05 });
  D.table(
    s,
    [
      ['Speed', '0.5 m/s', '1 m/s', '2 m/s'],
      ['Must see at least', '0.53 m', '1.0 m', '2.7 m'],
    ],
    { x: 5.7, y: 5.72, w: 7.03, colW: [2.5, 1.5, 1.5, 1.53], fs: 17, rowH: [0.42, 0.46] },
  );

  s = D.slide(
    'Text left',
    'Does the laser still see the leg of a chair?',
    [
      'Twelve metres of range sounds like more than enough. But the beams move apart.',
      'With 400 points per turn there is one beam about every 0.9°. At 1 m they are **1.6 cm** apart, and a leg of 3 cm is hit.',
      'At 3 m they are 4.7 cm apart. The leg can stand between two beams.',
      'So for **this task** the range is less than 2 m.',
    ],
    `ANGLE BETWEEN THE BEAMS (3 min)
Calculation: distance x angle in radians. 0.9 degrees = 0.0157 rad.
1 m: 1.6 cm. 2 m: 3.1 cm. 3 m: 4.7 cm. 5 m: 7.9 cm.
A leg of 3 cm is always hit up to 3 / 1.57 = 1.9 m. A scanner that turns 11 times per second has its beams farther apart, and the leg is always hit only up to 1.7 m.

Our robot must see the leg at 1 m. The sensor passes the test, but with less reserve than the 12 m of the title page suggest.

ONE HIT IS NOT A CHAIR. Many programs ignore single points because they could be dust. If yours asks for three neighbouring points, the range for this leg shrinks to 0.63 m, and the sensor does not pass the test at 1 m. So write into the requirement how many points a program needs.

The picture is not to scale: it has fewer beams and a thicker leg. The numbers are in the table.

In practice the robot moves, so the next scan has its beams at other places. A leg that was missed once is probably hit a moment later. One can plan with that, but one should know it.

This is sampling again. In A3.3 the gap was in time, here it is in angle.`,
  );
  await fig(s, A + 'A3_part2_slide37_topic9_leg.png', 'Beams of a laser scanner: near the robot they hit the leg of a chair, far away it stands between two beams', {});
  D.table(
    s,
    [
      ['Distance', 'Gap between two beams', 'Leg of 3 cm'],
      ['1 m', '1.6 cm', '[[k|always hit]]'],
      ['2 m', '3.1 cm', 'almost always'],
      ['3 m', '4.7 cm', '[[a|can be missed]]'],
      ['5 m', '7.9 cm', '[[a|missed more often than hit]]'],
    ],
    { x: 5.7, y: 4.4, w: 7.03, colW: [1.4, 2.6, 3.03], fs: 16.5, rowH: [0.42, 0.42, 0.42, 0.42, 0.42] },
  );
  src(s, `LDS-03: ${cites('lds03_manual')}. Gaps: our calculation.`, 5.7, 6.6, 7.03);

  s = D.slide(
    'Title only',
    'Compare with the requirements',
    null,
    `DECISION TABLE (4 min)
The task: the meal robot in a corridor, 1 m/s, sees at least 1 m ahead, a glass door at the end of the corridor, 8 hours per day.

THE METHOD: write the requirements in the first column BEFORE you look at the candidates. Mark "must" and "nice". One red field in a "must" row is enough: this candidate cannot do the job alone.

None of the three can do everything. That is normal, so one combines: the laser scanner for all directions, ultrasonic sensors at the front for the glass (part 1).

WHAT THE CHOICE DOES NOT DO: two ultrasonic sensors with 15 degrees each see glass only straight ahead, and only if it stands about at right angles to the beam. A glass wall at the side stays unseen. If the task needs that, the choice fails, and one must say so in the fourth sentence of the next slide.

THIS CHOICE IS FOR FINDING THE WAY. It does not protect people. For that one needs devices that are made and checked for safety (E3).

TEN TIMES PER SECOND: the sheet of the LDS-03 gives 10 turns and says that this may differ from device to device. 9 turns would be a new look every 111 ms, and the "must" row would fail. So the field is yellow: measure the longest time between two turns, 100 ms at most.

NOT STATED is an answer, too, and it is not a "yes". For the lifetime ask the manufacturer.

THE PRICE is left out on purpose. In a real project it is a row of the table. If one begins with it, one ends with a sensor that is cheap and does not do the job.

EXERCISE: let groups fill in the same table for another robot. Ten minutes, then two groups present.

16 per second: the manual of the HC-SR04 asks for at least 60 ms between two measurements.`,
  );
  {
    const q = { g: X.OK, y: X.P, r: X.A },
      head = ['Requirement', 'HC-SR04, ultrasonic', 'LDS-03, laser scanner', 'D435i, depth camera'],
      R = [
        ['Must: obstacle at 1 m', ['g', 'yes, up to 4 m'], ['g', 'yes, up to 12 m'], ['g', 'yes, 0.3 to 3 m']],
        ['Must: 10 times per second', ['g', '16'], ['y', 'about 10: measure it'], ['g', 'up to 90']],
        ['Must: glass door ahead', ['g', 'yes, straight ahead'], ['r', 'no'], ['r', 'no']],
        ['Must: all directions', ['r', 'only 15°'], ['g', '360°'], ['r', 'only 87°, in front']],
        ['Nice: table tops', ['y', 'if mounted high'], ['r', 'one plane only'], ['g', 'yes']],
        ['Nice: 8 hours every day', ['y', 'not stated'], ['g', '10,000 h: 3.4 years'], ['y', 'not stated']],
      ];
    const x0 = 0.6,
      cw = [3.1, 3.0, 3.0, 3.03],
      X0 = (i) => x0 + cw.slice(0, i).reduce((a, b) => a + b, 0);
    head.forEach((h, j) => text(s, h, X0(j) + (j ? 0.05 : 0), 1.3, cw[j] - 0.1, 0.4, 17, { bold: true, align: j ? 'center' : 'left', valign: 'middle' }));
    R.forEach((r, i) => {
      const y = 1.8 + i * 0.58;
      text(s, r[0], x0, y, cw[0] - 0.1, 0.5, 17, { bold: r[0].startsWith('Must'), valign: 'middle' });
      r.slice(1).forEach((v, j) =>
        s.addText(v[1], { shape: S.roundRect, rectRadius: 0.06, x: X0(j + 1) + 0.05, y, w: cw[j + 1] - 0.1, h: 0.5, fill: { color: q[v[0]] }, color: v[0] === 'y' ? X.INK : X.W, fontSize: 16, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: r[0] + ', ' + head[j + 1] }),
      );
    });
  }
  key(s, '**None of them can do it alone.** Decision: the laser scanner for all directions, two ultrasonic sensors for the glass door ahead.', 5.45, 1.0, 18);
  src(s, `${cites('hcsr04_datasheet', 'lds03_manual', 'realsense_d435i')}. December 2026. Glass: A3.2. This choice is for finding the way, not for the safety of people (E3).`);

  s = D.slide(
    'Text left',
    'Defend your choice in five sentences',
    [
      'Somebody will ask why you bought this sensor. These five sentences are the answer.',
      'The fourth one is the most important. Every sensor has a weakness. **Name it yourself**, and say what you do about it.',
      'The fifth one is a test that **can fail**.',
    ],
    `FIVE SENTENCES (3 min)
Let one student play the customer and one the engineer. Questions of the customer: "Why this one?", "What happens if it fails?", "Why not the cheaper one?", "How did you test it?"

The pattern works for every technical decision: a sensor, a motor, a neural network. Task, requirement, choice, weakness, test.

THE TEST must check the requirement itself: write down at which distance the door was reported, in which direction, and the longest time between two looks (0.1 s at most, for ten looks per second). "There was no contact" is not enough, because the robot may have been lucky.

DO THIS TEST SAFELY: it can fail, and then a robot drives against glass. Begin with a light board instead of the door to see whether the robot stops at all, then drive slowly, then faster. Nobody stands near the robot or behind the door. One person can stop the robot in a way that does not depend on the sensor under test. 20 good approaches are no proof for the next thousand.

For project courses: this makes a good first page of a report. If a group cannot write these five sentences, it has not made a decision yet.`,
  );
  H.rows(
    s,
    [
      ['1  Task', 'The robot carries meals through a corridor at 1 m/s.', X.INK],
      ['2  Requirement', 'It must see an obstacle at 1 m in all directions, and a glass door ahead, ten times per second.', X.T],
      ['3  Choice', 'We take a laser scanner and two ultrasonic sensors, because …', X.S],
      ['4  Weakness', 'The laser does not see glass. Therefore …', X.A],
      ['5  Test', '20 approaches, slow ones first: the door is reported at 1 m or more, at least every 0.1 s.', X.OK],
    ],
    5.7,
    1.35,
    7.03,
    0.92,
    0.13,
    1.95,
    { f1: 17, f2: 17 },
  );

  // ════════════════ wrap up
  D.section('Exercise and wrap-up', 'A3');

  s = D.slide(
    'Text left',
    'This week in simulation: ten centimetres',
    [
      'A cart drives towards a wall and should stop **10 cm** before it, ten times. The motor has no errors. The sensor is the one of this lecture: noisy, late, and it shows too much.',
      '**1.** Guess first, because the first run may begin by itself: without a filter and without corrections, does it stop **too early or too late?**',
      '**2.** Unzip **A3_2_ten_centimetres.zip**, open **worlds/ten_centimetres.wbt** in Webots, and press play if it is paused.',
      '**3.** A **control panel** opens in your browser. There you change seven numbers. Grey is the sensor, teal the truth, orange your estimate.',
    ],
    `THE EXERCISE (2 min)
The animation is a recording with good settings: median of 9, offset 35 mm, delay 0.10 s. About four times faster than real time. As delivered, the settings are bad on purpose, and the dots lie everywhere.

The filter is already written. The students choose the values and must understand them. The data sheet of the sensor is in the README. Nothing has to be downloaded from inside Webots. Open the files once on your own computer before the lecture.

THE GUESS: ask for it now, by hand signs, before anybody opens the file. Webots may start the first run at once.

The seven numbers have the same names in the control panel and in the program. The next slide shows them. The code box has the last line of the function estimate: here the program uses OFFSET and DELAY.

THE SENSOR DOES NOT KNOW ITS OWN RANGE: it does not reject values outside 0.02 to 3 m, and close to the wall dust can even make a value negative. The program could leave such values out, as the slide "The data sheet had warned us" asks for. This is a task in the README: with this check, the offset and the delay, the mean of 9 stops at 97 ± 7 mm. The cart counts as crashed when the gap is below 2 mm. It moves in steps of 10 ms, 5 mm at 0.5 m/s, so the stops are 5 mm apart.

The noise uses fixed random numbers. Students with the same settings get almost the same result and can compare.

GOING FURTHER (in the README): the first steps to a Kalman filter.

Nothing is collected and nothing is graded.`,
  );
  await fig(s, G + 'A3_part2_slide40_simulation_ex2.gif', 'Recording: a cart drives to a wall several times in Webots, the board shows measurements and stopping points', {});
  D.code(s, '# d: the last value, the mean or the median\nreturn d - OFFSET - speed * DELAY', 5.7, 5.55, 7.03, 1.0, 15);

  // FIGURE A3_part2_exercise_panel_first.png | the control panel of the exercise, A3/A3_part2_panel_picture.py
  s = D.slide(
    'Text left wide',
    'The control panel: seven numbers',
    [
      'Open an experiment, choose what you expect, and press **Run**. The panel sets the numbers for you.',
      'One picture shows where the cart stopped, another one the sensor, the truth and your estimate.',
      'Under **Your own values** you can change the numbers yourself. They also stand at the top of the program **stop.py**.',
    ],
    `THE PANEL (2 min)
Show it once live: open experiment 1, choose an answer, press "Run: as delivered", and set the switch at the top to "Fast". Ten drives take about 40 seconds in real time. After the run the average, the spread and the number of crashes are a line in the table.

THE PROGRAM: controllers/stop/stop.py. The numbers at the top have the same names as in the table on this slide. Whoever prefers the program changes them there, saves the file, and loads the world again (File > Reload World). The panel never changes the file.

In experiments 4 and 5 the students first calculate their own OFFSET and DELAY. The button uses our values, so they can compare.

SEED chooses other random numbers for the noise and the dust. It is for experiment 8: how much of the result is luck?`,
  );
  D.table(
    s,
    [
      ['In stop.py', 'Start value', 'What it is'],
      ['**FILTER**', 'none', 'none, mean or median'],
      ['**WINDOW**', '1', 'Measurements that the filter uses'],
      ['**OFFSET**', '0.0 m', 'How much the sensor shows too much'],
      ['**DELAY**', '0.0 s', 'How old the filtered value is'],
      ['**SPEED**', '0.5 m/s', 'Speed of the cart'],
      ['**CALIBRATE**', 'False', 'True: stand still at 50 cm, measure'],
      ['**SEED**', '0', 'Other noise and other dust'],
    ],
    { x: 0.6, y: 3.65, w: 6.1, colW: [1.5, 1.2, 3.4], fs: 14, rowH: 0.375 },
  );
  await D.fit(s, A + 'A3_part2_exercise_panel_first.png', 7.1, 1.35, 5.63, 5.4, 'Control panel in the browser: experiment 1, as delivered, is open. It asks where the cart will stop without a filter and without corrections, offers three predictions, and has one button to run it.');

  s = D.slide(
    'Title only',
    'Eight experiments: predict first, then run',
    null,
    `EXPERIMENTS (2 min)
The numbers are the same in the panel. There each button sets everything. Choose or write the prediction before pressing Run. The results are on the next slide. If students work alone, tell them to stop here first.

In the table each experiment keeps the settings of the one before, except where it says otherwise. This is for students who change the program: experiment 3 is only a look, once with the mean and once with the median; go back to the median with WINDOW = 9 afterwards. In experiment 4 the cart stands still and measures as long as CALIBRATE is True. Set it back to False, or the cart will not drive.

For experiment 5 the students must find the 100 ms themselves: the data sheet says 60, and the filter adds (9 - 1) / 2 x 10 ms = 40.

EXPERIMENT 7 is the best one: somebody sets DELAY = 0 and OFFSET = 0.085, and the cart stops at 10 cm. Is the problem solved?

EXPERIMENT 8: the settings of experiments 1 and 5 with other noise and other dust. How much of our results is luck?`,
  );
  D.table(
    s,
    [
      ['Experiment, and what you set', 'Write down before you run it'],
      ['**1  Nothing** changed', 'Will it stop too early or too late?'],
      ['**2  FILTER** = "mean", then "median", with WINDOW = 9', 'What does each of them do with the dust?'],
      ['**3  WINDOW** = 41, both. Then median of 9 again', 'Is smoother better?'],
      ['**4  CALIBRATE** = True, look, then False and OFFSET = …', 'Which number do you take, the mean or the median?'],
      ['**5  DELAY** = …', 'How old is the value, in milliseconds?'],
      ['**6  SPEED** = 1.0', 'Is the average still within 1 cm of the target?'],
      ['**7**  SPEED = 0.5, **OFFSET** = 0.085, DELAY = 0', 'Good at 0.5 m/s. And at 1.0 m/s?'],
      ['**8  SEED** = 1, with the settings of 1, then of 5', 'Ten other drives: how much does the average change?'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.1, 6.03], fs: 18, rowH: 0.52 },
  );
  text(s, 'Choose your predictions in the panel or write them down. Our results are next.', 0.6, 6.2, 12.1, 0.4, 18, { bold: true });

  s = D.slide(
    'Title only',
    'What we measured',
    null,
    `RESULTS (3 min)
Measured in Webots R2027a with the exercise world, ten drives each: average and standard deviation of the distance at which the cart stops. The goal is 100 mm.

1. The dust makes the cart brake much too early, somewhere between 4 and 42 cm.
2. The mean is pulled down by dust: spread 37 mm. The median ignores it: spread 9 mm. But both stop much too late. In one of the ten drives with the median the cart crashes; this counts as 0 in the average and in the spread. (The nine others: 15, 20 mm and so on, on average 20 ± 8 mm.)
3. 41 values, the mean and then the median: 200 ms of delay from the filter, 60 from the sensor. With both the cart hits the wall in all ten drives. Experiment 4 goes on with the median of 9.
4. At 500 mm: mean 523, median 535. The dust pulls the mean down. The right offset is 35 mm. The average moves from 18 to 50 mm, by 32. We expected 35: ten drives are few, and one of them was the crash.
5. 60 + 40 = 100 ms. Another 48 mm; the formula said 0.5 m/s x 0.1 s = 50.
6. At twice the speed the same settings still work, because the program multiplies the delay with the speed.

7. 98 mm at 0.5 m/s, as good as experiment 5. At 1.0 m/s only 53 mm. An offset and a delay look the same as long as the speed stays the same.
8. HOW MUCH IS LUCK? We calculated 100 other sets of ten drives. With the good settings (experiment 5) the average is between 95 and 107 mm in all 100 sets, without a crash. With the mean of 9 a spread of 20 mm is typical; our ten drives had more dust than usual. With the median of 9 and no corrections there is a crash in 23 of 100 sets.`,
  );
  D.table(
    s,
    [
      ['Experiment', 'Stops at (average ± spread)', 'Crashes in 10', 'Why'],
      ['**1  Nothing**', '284 ± 130 mm', '0', 'dust: it brakes too early'],
      ['**2  Mean**, then **median** of 9', '39 ± 37 mm, then 18 ± 9 mm', '0, then [[a|1]]', 'the median ignores dust'],
      ['**3  Mean**, then **median** of 41', 'never in time, both', '[[a|10]], then [[a|10]]', '260 ms late, 13 cm'],
      ['**4  OFFSET** = 0.035', '50 ± 8 mm', '0', 'the constant part is gone'],
      ['**5  DELAY** = 0.10', '[[k|98 ± 9 mm]]', '0', '60 ms sensor + 40 ms filter'],
      ['**6  SPEED** = 1.0', '[[k|107 ± 10 mm]]', '0', 'the program knows the speed'],
      ['**7**  All in the offset', '98 mm, at 1.0 m/s [[a|53 mm]]', '0', 'an offset ignores the speed'],
      ['**8  SEED** = 1, as 1 and 5', '192 ± 107 mm, [[k|101 ± 9 mm]]', '0', 'good settings need no luck'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.45, 3.65, 1.6, 3.43], fs: 18, rowH: 0.5 },
  );
  key(s, '**Correct each error where it comes from.** An offset can hide a delay until somebody drives faster.', 6.0, 0.7, 18);

  s = D.slide(
    'Text left',
    'The whole lecture in one picture',
    [
      'Every dot is one stop of the cart. Each row uses one more idea of today.',
      '**The filter** brings the dots together, but not to the right place.',
      '**The calibration** moves them by 32 mm. We expected 35, the offset.',
      '**The time** moves them by another 48 mm. We expected 50. Now the cart stops at the line.',
      'We bought no better sensor. The spread is 14 times smaller, and the average is right within 2 mm.',
    ],
    `THE PICTURE TO REMEMBER (3 min)
Go through the rows from top to bottom and let the students say which topic each step belongs to.

Row 1 to row 3: A3.3, filter. The spread falls from 130 to 9 mm.
Row 3 to row 4: A3.5, calibration. The average moves by 32 mm (18 to 50; one crash is counted as 0).
Row 4 to row 5: A3.6, time. Another 48 mm.
And the values for it were in the data sheet, A3.9.

FOR MACHINE LEARNING: before one trains a network with sensor data, one should do these three steps, or at least know the numbers. Otherwise the network learns the offset, the delay and the dust of one single sensor, and it can fail with the next one.`,
  );
  await fig(s, A + 'A3_part2_slide42_simulation_stops.png', 'Stopping points of ten drives for five settings: from widely scattered to close to the line at 10 cm', {});
  big(s, 5.7, 4.95, 3.4, '130 → 9 mm', 'spread, with the filter', X.T, 1.45);
  big(s, 9.33, 4.95, 3.4, '18 → 98 mm', 'average, with calibration and time', X.OK, 1.45);

  s = D.slide(
    'Title only',
    'Can you trust 0.59 now?',
    null,
    `FIVE QUESTIONS FOR EVERY NUMBER (3 min)
Cover the right column and let the students answer for our number.

Then take a number from another course or from the news and ask the same five questions. "The robot recognises 95% of all objects." How many were measured? Which ones? When? Compared with what?

The answer to the title: 0.59 alone cannot be trusted. With its history it becomes 0.505 m with about 16 mm of uncertainty, so the truth lies very probably between 0.489 and 0.521 m.

IS THAT GOOD ENOUGH FOR THE BRAKE? This is another question. Where the robot stops depends on the brake, too. So one measures the stops: in our ten drives they lay between 80 and 115 mm, with a target of 100. Ten drives are not a proof for the next thousand. Next to people a robot needs a reserve that was calculated for the worst case, and devices that are made and checked for safety (E3).

0.505 is not the truth either. The tape measure says 0.500, and it has an uncertainty of its own.`,
  );
  D.table(
    s,
    [
      ['Ask of every number', 'Our 0.59', 'Topic'],
      ['**How much does it change** when nothing changes?', '15 mm of noise, 6 mm after the median', 'A3.3'],
      ['**How did it get here?** Unit, sign, bytes', 'two bytes, millimetres, no mistake', 'A3.4'],
      ['**What does it show** where I know the truth?', '35 mm too much', 'A3.5'],
      ['**When was it true?**', 'about 100 ms ago: 50 mm at 0.5 m/s', 'A3.6'],
      ['**Under which conditions** does it hold?', '0.02 to 3 m, now and then dust', 'A3.9'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [6.0, 4.9, 1.23], fs: 19, rowH: [0.55, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, 'With the answers 0.59 becomes **0.505 m, give or take 16 mm**. How well the robot stops with it must be measured: 98 ± 9 mm.', 5.6, 0.95);
  D.deeper(s, 'A3.G19', 'Why 16 mm?');

  s = D.slide(
    'Title only',
    'Five sentences to take home',
    null,
    `SUMMARY (2 min)
Show only the topic numbers and ask five students to complete the sentences.

This closes A3. The robot has a body (A1), it moves (A2), and it senses (A3).

NEXT, A4: where does the force come from? Motors, gears, batteries.`,
  );
  H.takeaway(s, [
    ['A3.3', 'Look more than twice as often as the fastest change. A filter makes a number calm, and it makes it late.', X.A],
    ['A3.4', 'High priority means first in the queue. For a promise, calculate the longest wait.', X.S],
    ['A3.5', 'Precise is not the same as right. Compare with something you know, correct, and test with something else.', X.T],
    ['A3.6', 'Error = speed × delay. Note the time where the light arrives, and compare the clocks.', X.G],
    ['A3.9', 'Begin with the task. In the data sheet, read the conditions and look for what is missing.', X.INK],
  ]);

  H.quiz(
    [
      {
        name: 'signals and bytes',
        ask: [
          'A propeller vibrates 190 times per second. The program reads the sensor 200 times per second. What does it see?',
          'A moving average uses 21 values, one every 5 ms. How late is the result?',
          'On CAN at 500,000 bits per second a message has at most 135 bits, and there are no errors. How long can the most urgent message wait, and when has it arrived at the latest?',
          'A new accelerometer lies on the table and shows 156 m/s². What do you check first?',
        ],
      },
      {
        name: 'calibration, time, task',
        ask: [
          'A distance sensor shows 1.05 m at 1.00 m, and 2.06 m at 2.00 m. What are offset and scale?',
          'The map is sharp when the robot drives straight on, and smeared when it turns. Why?',
          'Two clocks: arrival minus sending is 24 µs there and −16 µs back. Both ways take equally long. How wrong is the clock, how long is the way?',
          'A robot drives at 1.5 m/s, reacts in 0.3 s and brakes with 1.5 m/s². How far must it see, without reserve?',
        ],
      },
    ],
    [
      '200 − 190 = **10 per second**. A swinging that does not exist.',
      '(21 − 1) / 2 × 5 ms = **50 ms**.',
      'One bit is 2 µs. It waits up to **270 µs** and has arrived after **540 µs** at the latest.',
      'The order of the two bytes. 156 m/s² is 15.9 g instead of 1 g.',
      'Scale (2.06 − 1.05) / 1.00 = **1.01**, offset 1.05 − 1.01 = **0.04 m**.',
      'Probably the scans are old or have wrong times. The shift is distance × angle, so turning moves far walls most.',
      'Half the difference: the clock is **20 µs** fast. Half the sum: the way is **4 µs**.',
      '1.5 × 0.3 + 1.5² / (2 × 1.5) = 0.45 + 0.75 = **1.2 m**.',
    ],
    `ANSWERS (4 min)
1. The distance to the nearest multiple of the sampling rate: |190 - 200| = 10 Hz.
2. Ten steps from the newest value to the middle one, 5 ms each.
3. 135 bits x 2 microseconds = 270 microseconds of waiting for a message that has just started, and 270 for itself.
4. 0x0555 read as 0x5505. If the bytes are right, check the range setting and the unit.
5. Two equations: 1.05 = s x 1 + b, 2.06 = s x 2 + b.
6. Error = angle speed x delay x distance. When driving straight on the error is small and the same for all points.
7. There = way + error, back = way - error. (24 - (-16)) / 2 = 20, (24 + (-16)) / 2 = 4.
8. Reaction 0.45 m, braking 0.75 m. With a reserve one would say 1.5 m.`,
  );

  D.terms(
    [
      ['Sample', 'One look at a signal. The sampling rate says how many there are per second, in hertz (Hz).', 'A3.3'],
      ['Aliasing', 'A fast movement appears as a slow one that does not exist, because one looks too seldom.', 'A3.3'],
      ['Sampling theorem', 'Look more than twice as often as the fastest wave in the signal.', 'A3.3'],
      ['Converter (ADC)', 'Measures a voltage and gives a whole number.', 'A3.3'],
      ['Bit, byte', 'A bit is 0 or 1. Eight bits are a byte, a number from 0 to 255.', 'A3.3'],
      ['Noise', 'Random changes of a measured value although nothing has changed.', 'A3.3'],
      ['Standard deviation (σ)', 'The usual size of the noise. About two of three values are closer to the middle than one σ.', 'A3.3'],
      ['Outlier', 'A single value that has nothing to do with the truth, for example from dust.', 'A3.3'],
      ['Moving average', 'The mean of the last N values. It moves along with the data.', 'A3.3'],
      ['Median', 'The middle one of the sorted values. Single wrong values do not reach it.', 'A3.3'],
      ['Low-pass filter', 'Moves its result a small part of the way towards each new value. Slow changes pass, fast ones are weakened.', 'A3.3'],
      ['Bus', 'A common wire for several devices, with rules about who may send.', 'A3.4'],
      ['UART', 'Connection of two devices that agree on a speed before. No wire for a clock.', 'A3.4'],
      ['I²C, SPI', 'Connections on a circuit board with a wire for the clock. I²C calls devices by address, SPI selects them with a wire.', 'A3.4'],
      ['CAN', 'A bus with two wires for many devices, made for cars. The message with the smaller number goes first.', 'A3.4'],
      ['Identifier, priority', 'The number at the start of a CAN message. The smaller it is, the earlier the message may go.', 'A3.4'],
      ['Bounded response time', 'A calculated time after which a message has arrived at the latest.', 'A3.4'],
      ['EtherCAT', 'One message runs through all devices. Each takes its command out and puts its measured value in.', 'A3.4'],
      ['Driver', 'The program that turns the bytes of a device into a value with a unit.', 'A3.4'],
      ['Offset, drift', 'Offset: the sensor shows the same amount too much (or too little) everywhere. Drift: an offset that wanders.', 'A3.3'],
      ['Scale factor', 'The factor by which a sensor stretches or shrinks all values.', 'A3.5'],
      ['Calibration', 'Comparing with something known, and calculating the correction.', 'A3.5'],
      ['Intrinsics', 'The numbers of one camera: focal length and centre in pixels, and the bending of the lens (distortion).', 'A3.5'],
      ['Extrinsics', 'How one sensor is turned and shifted relative to another one. Six numbers.', 'A3.5'],
      ['Precise, right on average', 'Precise: repeated values lie close together. Right on average (trueness): their mean is the truth. Accuracy covers both.', 'A3.5'],
      ['Delay, latency', 'The time from the event to the moment when its number is used.', 'A3.6'],
      ['Time stamp', 'The time of the measurement, stored together with the value.', 'A3.6'],
      ['Rolling shutter', 'The camera reads the picture line by line. A global shutter takes all pixels at the same moment.', 'A3.6'],
      ['ppm', 'Parts per million, millionths. A clock with 20 ppm is wrong by 1.7 seconds after a day.', 'A3.6'],
      ['NTP, PTP', 'Two ways to compare clocks over a network. They are most exact when the network chip writes the times.', 'A3.6'],
      ['Interpolation', 'Calculating a value between two measured ones.', 'A3.6'],
      ['Data sheet', 'The document in which a manufacturer describes a device and the conditions for its numbers.', 'A3.9'],
      ['Resolution', 'The smallest step of a sensor. It says nothing about how right the value is.', 'A3.9'],
      ['Repeatability', 'How well a device comes back to the same value or place.', 'A3.9'],
      ['Requirement', 'A sentence that says what a robot must be able to do, and that can be tested.', 'A3.9'],
      ['Uncertainty', 'How far the true value may be from the number, for example 505 mm ± 16 mm.', 'A3.9'],
    ],
    `Words of the lecture with a short explanation. The grey number is the topic in which the word appears first.

Use it before the next lecture: cover the explanations and let students say them in their own words.`,
  );

  D.sources(
    [
      {
        head: 'Facts on the main slides',
        ids: [
          'shannon1949', 'zhang2019', 'lm35_datasheet', 'lds03_manual', 'nxp2021', 'bmi088_datasheet', 'can_cia', 'cia_arbitration2025', 'davis2007', 'ethercat_page', 'livox_mid360', 'livox_mid360_protocol', 'xl430_manual', 'nasa_mco', 'jcgm200-2012', 'slamani2012',
          'zhang2000', 'opencv_calib', 'nasa_flight6', 'realsense_d435i', 'rfc5905', 'oracle_aboutptp', 'chrony_conf', 'zedf9p_datasheet', 'hcsr04_datasheet', ['lds02_manual', 'The older scanner, in the notes'],
        ],
      },
      {
        head: 'Go deeper',
        ids: ['bennett1948', 'gray1993', 'tindell1995', 'iso11898-1-2024', 'tedaldi2014', 'hagemann2022', 'furgale2013', 'ieee1588-2019', 'jcgm100-2008'],
      },
      {
        head: 'To read and to play next',
        ids: [['smith1997', 'Free online, easy to read'], ['labbe2015', 'Free online, with notebooks. From the mean to the Kalman filter']],
        lines: ['Calibrate the camera of your phone with a printed checkerboard and 20 lines of Python'],
      },
      { head: 'Programs', ids: ['todorov2012'], lines: ['Exercise world: Webots R2027a, Cyberbotics'] },
      {
        head: 'Made for this course',
        lines: [
          'All pictures, animations and charts. The sensor of the number 0.59 is a model, the same as in the exercise',
          'The camera calibration was calculated with OpenCV on 16 pictures of a simulated camera. The stops of the cart were measured in Webots',
          'The delay budget in A3.6 is an example with typical values, not a measurement',
        ],
      },
    ],
    `Full references are in the database of the course (lib/references). Every entry was checked at the publisher, at Crossref or at arXiv.

The equations are pictures, so that they look the same on every computer. The LaTeX source of each one is in its alternative text (right click, View Alt Text).`,
  );

  // ════════════════════════════════════════════════ GO DEEPER
  D.deepOpener(
    [
      ['A3.G11', 'Sampling, seen in the spectrum', 'Where a frequency lands, and how strong the filter in front must be'],
      ['A3.G12', 'Steps as noise, and noise that helps', 'One twelfth, and a mean that is finer than a step'],
      ['A3.G13', 'Filters: how much noise, how much delay', 'Three filters on one map, delay as an angle, noise with a memory'],
      ['A3.G14', 'Response time on a CAN bus', 'The longest frame, the longest wait, and what the sum leaves out'],
      ['A3.G15', 'Calibration as least squares', 'The best line, where to measure, an accelerometer without a machine'],
      ['A3.G16', 'What a camera calibration minimises', 'The cost, a start value, and how to read what is left'],
      ['A3.G17', 'Two sensors: where, and how late', 'Angle, place and delay leave different traces'],
      ['A3.G18', 'Clocks: a way that is longer, a clock that is faster', 'Choosing good messages, learning the rate'],
      ['A3.G19', 'The uncertainty of 0.505', 'From limits to one number, by the rules of the GUM'],
    ],
    `GO DEEPER
Nine items for readers who want the formulas, the limits and the literature. They need vectors, matrices and derivatives (A0, A2). A3.G1 to A3.G10 are in part 1.

In class, use an item only when somebody asks, or as homework for one group. Every item has a violet button that leads back to the main slide.

FOR A6 (feedback): A3.G13. FOR D4 (real-time programs): A3.G14. FOR C3 (estimation): A3.G13, A3.G15, A3.G19.`,
  );

  // ──────────────── G11
  s = D.deep(
    'A3.G11',
    'Text left',
    'Every frequency is folded back below half the rate',
    [
      'After this item you can say where a disturbance will appear, and how strong the filter in front of the converter must be.',
      'With 200 samples per second, waves of 10, 190, 210 and 390 Hz give the same samples. One sees the lowest, 10 Hz.',
      'Draw the frequency axis on paper and **fold it** at every multiple of half the sampling rate f_s. What lies on top of each other cannot be told apart.',
    ],
    `FOLDING
k is the whole number nearest to f / f_s. For f = 190, f_s = 200: k = 1, |190 - 200| = 10. For f = 330: k = 2, |330 - 400| = 70.

WHY: cos(2 pi f n / f_s) does not change if one adds a multiple of f_s to f, because n is a whole number. And cos(-x) = cos(x).

In the language of Fourier transforms: sampling repeats the spectrum at every multiple of f_s. If the spectrum is wider than f_s / 2 on each side, the copies overlap.

HOW TO FIND A FALSE FREQUENCY in a recording: change the sampling rate a little. A real 10 Hz stays at 10. The false one moves: with 195 samples per second the 190 Hz land on 5 Hz.

EXACTLY f_s / 2 is a special case: sin(pi n) = 0 for every n, so such a wave can disappear completely. This is why the rule says "more than" twice.

A signal can also be sampled below twice its frequency on purpose, if one knows in which fold it lies. Radio receivers do this (bandpass sampling).

The right half of the picture belongs to the next slide.`,
  );
  await fig(s, A + 'A3_part2_G11_folding.png', 'Left: the seen frequency over the real frequency is a zigzag between 0 and 100 Hz; 190 Hz appears as 10, 330 Hz as 70. Right: what filters of order 1 and 4 let through', {});
  D.card(s, 5.7, 5.45, 7.03, 1.0);
  D.eq(s, EQ + 'fold', 5.85, 5.45, { fs: 20, w: 6.73, h: 1.0 });
  src(s, `${cites('shannon1949')}.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'A3.G11',
    'Text left',
    'How strong must the filter be?',
    [
      'The filter has to weaken everything above f_s / 2. How much it weakens depends on its **order** n and its cutoff f_c.',
      'A resistor and a capacitor (order 1) leave a fifth of our vibration. Order 4 leaves a five-hundredth.',
      'This filter also costs time, the more the higher its order.',
      'So many sensors sample much faster, filter with a program on the chip, and deliver only **every tenth** value.',
    ],
    `THE FILTER BEFORE THE CONVERTER
The formula is the one of a Butterworth filter: flat below the cutoff f_c, then falling with f^-n. In the example f_c = 40 Hz, f = 190 Hz.

Order 1: 1 / sqrt(1 + 4.75^2) = 0.21. Order 2: 1/23. Order 4: 1/509.

The delay of slow signals is minus the slope of the phase over the angular frequency 2 pi f, at frequency zero (group delay): 4.0, 5.6 and 10.4 ms.

RULE: weaken the disturbance until it is smaller than the noise, or smaller than one step of the converter. More brings nothing.

OVERSAMPLING: sample 10 times faster than needed. Then only disturbances near the high rate are folded into the useful band, and a filter of order 1 in front is often enough. A digital filter follows, and then one leaves out 9 of 10 values (decimation). In Python: scipy.signal.decimate(x, 10). A mistake that one sees often: x[::10] without a filter. That is sampling without protection.

In an inertial sensor these filters sit on the chip. The register "bandwidth" chooses both noise and delay.`,
  );
  formula(s, EQ + 'butter', ['[[s|f]]: frequency, f_c: cutoff', '[[a|n]]: order of the filter'], 5.7, 1.35, 7.03, 1.45, { fs: 22, size: 16, split: 3.9 });
  D.table(
    s,
    [
      ['Order', 'Left of a vibration at 190 Hz', 'Delay of slow signals'],
      ['1', '1/5', '4.0 ms'],
      ['2', '1/23', '5.6 ms'],
      ['4', '1/509', '10.4 ms'],
    ],
    { x: 5.7, y: 3.05, w: 7.03, colW: [1.2, 3.3, 2.53], fs: 17, rowH: [0.5, 0.5, 0.5, 0.5] },
  );
  D.code(s, 'y = x[::10]                  # wrong\ny = signal.decimate(x, 10)   # filters first', 5.7, 5.3, 7.03, 0.95, 15);
  src(s, 'Butterworth filters with f_c = 40 Hz. Our calculation.', 5.7, 6.45, 7.03);

  // ──────────────── G12
  s = D.deep(
    'A3.G12',
    'Text left',
    'A step is like noise of one twelfth',
    [
      'After this item you can say when more bits help, and why a little noise can be welcome.',
      'Rounding to steps of Δ makes an error between −Δ/2 and +Δ/2. If every place inside a step is about equally likely, its standard deviation is **Δ/√12**.',
      'If this error also has nothing to do with the noise, both add as squares. For our sensor (noise 15 mm, step 1 mm) the steps do not matter.',
      'Both parts are equal when Δ is three and a half times σ.',
    ],
    `QUANTISATION NOISE
The variance of a uniform distribution of width Delta: integral of e^2 / Delta from -Delta/2 to Delta/2 = Delta^2 / 12.

TWO ASSUMPTIONS, not one. (1) Every place inside a step is about equally likely. Crossing several steps is not enough for this: a signal that jumps from the middle of one step to the middle of the next has no error at all. A smooth spread of values over some steps is enough. (2) The error has nothing to do with the signal. Only with (2) may one add the squares.

TABLE: sigma_step = Delta / 3.46. Together sqrt(15^2 + sigma_step^2). With Delta = 7.4 mm the steps add 1% to the noise: the converter could have 9 bits.

WHEN IS THE MODEL WRONG? When the signal stays within one step. Then the error is constant and not random. Bennett described in 1948 for which signals the errors behave like noise that has nothing to do with the signal: they must cross many steps.

EXAMPLES where it fails: a robot at rest with a coarse encoder; the end of a slow movement; the speed that is calculated from counts (A3.G1).

SIGNAL TO NOISE of an ideal converter with N bits for a sine that uses the whole range: 6.02 N + 1.76 dB. The "effective number of bits" in a data sheet uses this formula backwards: noise and distortion are measured with a sine as input, and N is calculated.`,
  );
  D.card(s, 5.7, 1.35, 3.0, 1.5);
  D.eq(s, EQ + 'q12', 5.8, 1.35, { fs: 24, w: 2.8, h: 1.5 });
  D.card(s, 8.85, 1.35, 3.88, 1.5);
  D.eq(s, EQ + 'qsum', 8.95, 1.35, { fs: 19, w: 3.68, h: 1.5 });
  D.table(
    s,
    [
      ['Step Δ', 'Noise from the steps', 'Together with 15 mm'],
      ['1 mm', '0.3 mm', '15.0 mm'],
      ['10 mm', '2.9 mm', '15.3 mm'],
      ['52 mm', '15 mm', '[[a|21.2 mm]]'],
    ],
    { x: 5.7, y: 3.15, w: 7.03, colW: [1.7, 2.7, 2.63], fs: 18, rowH: [0.5, 0.55, 0.55, 0.55] },
  );
  D.card(s, 5.7, 5.5, 7.03, 0.9);
  text(s, 'More bits help while Δ is larger than about half the noise.', 5.95, 5.5, 6.55, 0.9, 18, { valign: 'middle' });
  src(s, `${cites('bennett1948')}.`, 5.7, 6.5, 7.03);

  s = D.deep(
    'A3.G12',
    'Text left',
    'A little noise lets the mean see between two steps',
    [
      'The true value lies at 1.3 steps. Without noise every reading is 1, and the mean of a thousand readings is 1, too.',
      'With some noise a part of the readings is 2. The mean now lies near 1.3: it sees **finer than one step**.',
      'Half a step of noise is enough. Then the largest error of the mean falls from 0.5 to 0.002 steps.',
      'If a sensor is too calm, one can add noise on purpose. This is called **dither**.',
    ],
    `DITHER
Left: the mean of 1,000 readings over the true value, for three amounts of Gaussian noise. Black: no noise, the staircase stays. Violet: noise of half a step, a straight line with a little noise of its own.

Right: the largest systematic error that remains, calculated exactly: 0.5 steps without noise, 0.145 at 0.2, 0.054 at 0.3, 0.002 at 0.5.

THE COST: each single reading is noisier, and one needs many of them. The noise of the mean of 1,000 readings is about 0.58 / sqrt(1,000) = 0.02 steps. (0.58: half a step of noise and the noise of the steps, added as squares.)

Gray and Stockham (1993) treat which kind of noise makes the error independent of the signal: noise that is equally distributed over one step removes the error of the mean completely; the sum of two such noises also makes the size of the error independent of the signal.

IN ROBOTICS: the noise that a sensor has anyway does this for us. That is why 0.59 can be improved by averaging although the converter rounds.`,
  );
  await fig(s, A + 'A3_part2_G12_dither.png', 'Left: the mean of many rounded readings is a staircase without noise and nearly a straight line with noise of half a step. Right: the largest error of the mean falls from 0.5 steps to nearly zero', {
    key: 'The noise must be there **before** the rounding.',
  });
  src(s, `${cites('gray1993')}. Curves: our calculation.`, 5.7, 6.65, 7.03);

  // ──────────────── G13
  s = D.deep(
    'A3.G13',
    'Text left',
    'Noise against delay: three filters on one map',
    [
      'After this item you can compare filters fairly: at the **same delay**.',
      'Each point is a filter with another window, from 3 to 41 values. To the right it is later, upwards noisier.',
      'With pure noise the mean and the low-pass lie on the same curve, if α is chosen as below. The median leaves about a quarter more.',
      'With 3% dust the order turns round. The mean of 9 is then **three times worse** than the median of 9.',
    ],
    `COMPARING FILTERS
Simulation with 300,000 values: white noise of size 1; on the right in addition 3% of values that are 10 to 33 units too short (our sensor: 150 to 500 mm at 15 mm of noise). Vertical axis: root mean square of the error that is left.

SAME DELAY AND SAME NOISE: a mean of N values has the variance 1/N and the delay (N-1)/2. The low-pass has the variance alpha / (2 - alpha) and the delay (1 - alpha) / alpha. With alpha = 2/(N+1) both agree. For N = 9: alpha = 0.2. For N = 41: 0.048.

MEDIAN: for many values of Gaussian noise its variance is pi/2 times that of the mean, so the noise is 25% larger; for N = 9 it is 22%.

On this map no filter that looks only back can reach the lower left corner. A model of the movement can (Kalman filter, C3): it does not wait for the middle of a window, it predicts.

A COMBINATION that is often used: median of 3 or 5, then low-pass. The delays add.`,
  );
  await fig(s, A + 'A3_part2_G13_noise_and_delay.png', 'Two charts, error that is left over delay: with pure noise mean and low-pass are a little better than the median, with 3% dust the median is much better', {});
  formula(s, EQ + 'alpha', 'A low-pass with this α has the same noise and the same delay as a mean of N values.', 5.7, 5.5, 7.03, 1.1, { fs: 21, size: 16, split: 2.3 });

  s = D.deep(
    'A3.G13',
    'Text left',
    'A delay is an angle',
    [
      'For a swinging signal a delay d is a part of the turn: at f swings per second the result lags by 360° · f · d.',
      'Our filter (40 ms) and our sensor (60 ms) together: at 1 Hz 36°, at 5 Hz **180°**. Then the robot pushes in the wrong direction.',
      'The mean of 9 lags by 72° at 5 Hz, the low-pass only by 46°, but it lets less of the 5 Hz through.',
      '**A6.G3** calculates how much lag a controller can bear.',
    ],
    `GAIN AND PHASE
Mean of N values: H(w) = (1/N) sum of exp(-j w n). Its size is |sin(N w / 2) / (N sin(w / 2))|, its lag exactly w (N-1)/2 as long as the size does not change its sign. Up to 11.1 Hz every frequency is delayed by the same time. But fast waves become smaller than slow ones, so a signal keeps its shape only if it is slow compared with 11 Hz. At 1/(N dt) = 11.1 Hz nothing comes through.

The median has no such formula, because it is not linear. For a slow signal with noise it behaves about like the mean.

Low-pass: H(w) = alpha / (1 - (1 - alpha) exp(-j w)). For slow signals its delay is (1 - alpha)/alpha steps, for fast ones less.

At 1 Hz: mean of 9: 0.99 and 14.4 degrees, low-pass 0.96 and 14.0. At 5 Hz: 0.70 and 72, 0.58 and 46.

FOR THE CONTROLLER only the lag at one frequency counts: the one at which the loop still has the gain 1 (crossover). If a loop crosses at 1 Hz and has a phase margin of 60 degrees without delay, the 100 ms leave 24. At 1.7 Hz nothing is left of it. This is why one first shortens delays and then increases the gain.

The lag of the sensor (60 ms) cannot be filtered away. It can only be bridged by a prediction.`,
  );
  await fig(s, A + 'A3_part2_G13_phase.png', 'Left: share of a wave that passes the mean of nine and the low-pass. Right: how many degrees the result lags behind, for both filters and for filter and sensor together', {});
  D.card(s, 5.7, 5.45, 7.03, 1.1);
  D.eq(s, EQ + 'lag', 5.85, 5.45, { fs: 24, w: 6.73, h: 1.1 });

  s = D.deep(
    'A3.G13',
    'Text left',
    'When the square root of N fails',
    [
      'The law σ/√N holds for values whose errors have nothing to do with each other.',
      'Often each error resembles the one before: a lamp that flickers slowly, a filter inside the sensor, a value that was sent twice.',
      'In the orange example the mean of 9 improves 15 mm only to **14 mm**, although 5 would be promised.',
      'What counts is the time of the recording divided by the memory time T_c of the noise.',
    ],
    `NOISE WITH A MEMORY
The example: each error is 0.95 times the last one plus something new (autoregressive, order 1), size 15 mm. Simulation with 3,000 means for each point or more.

T_c = dt (1 + rho) / (1 - rho) with rho = 0.95: 39 steps. So 400 values count only as about ten: 15 / sqrt(400/39) = 4.7 mm; the simulation gives 4.5.

HOW TO SEE IT: calculate the correlation of neighbouring values, or the Allan deviation (A3.G2): it falls with 1/sqrt(T) only as long as the noise is white. The mean over the recording time becomes better until the offset begins to wander.

TWO USUAL CAUSES IN PROGRAMS
- The program reads faster than the sensor measures. Then the same value comes several times. Compare the time stamps.
- The sensor already filters inside. Reading 1,000 values per second from a sensor with a bandwidth of 40 Hz gives about 80 independent values per second.

FOR C3: a Kalman filter assumes white noise. If it is not white, the filter reports a certainty that it does not have.`,
  );
  await fig(s, A + 'A3_part2_G13_correlated.png', 'Noise of a mean over the number of values on logarithmic axes: independent values fall with the square root, values that resemble their predecessor hardly improve until about forty', {});
  formula(s, EQ + 'neff', ['T_c: memory time of the noise', 'valid if N Δt is much longer than T_c'], 5.7, 5.15, 7.03, 1.35, { fs: 20, size: 16, split: 3.5 });

  // ──────────────── G14
  s = D.deep(
    'A3.G14',
    'Text left',
    'The longest frame has at most 135 bits',
    [
      'After this item you can promise for each message on a CAN bus when it has arrived at the latest.',
      'A message on the wire is called a **frame**. With s data bytes and an 11-bit identifier it has 47 + 8s bits without stuffing.',
      'After five equal bits the sender inserts an opposite one, a **stuff bit**. So the receivers see enough edges to stay in step.',
      'At most there is one for every four bits. This gives C, an **upper limit** for the time on the wire.',
    ],
    `THE LONGEST FRAME
The picture shows the parts in their order on the wire. The stuff bits are drawn as one block, but they are spread over the first three parts.

34 bits (19 of number and control, 15 of the checksum) can be stuffed, the 64 data bits too. 13 bits (end of checksum, acknowledge, end of frame, pause of 3) are not stuffed. 34 + 13 = 47.

Stuffing: after the first five equal bits every four more bits can force another one, because the stuff bit itself counts. So at most floor((34 + 8s - 1) / 4) = floor(97 / 4) = 24 for s = 8.

UPPER LIMIT: the formula treats all bits as free. In a real frame the start bit, three control bits and the length have fixed values. If one tries all other bits (we did, step by step, in A3_part2_model.py), 23 stuff bits are the most for s = 8. So 135 is safe and one bit too large.

tau is the time of one bit: 1 microsecond at 1 Mbit/s.
s = 0: 55 bits, s = 2: 75, s = 8: 135. In short C = (55 + 10 s) tau.
With the extended 29-bit identifier: 80 + 10 s, so 160 bits for 8 bytes.

A classical mistake is to calculate with 8 x 8 = 64 bits. Less than half of the longest frame is data.

CAN FD sends the data part faster and up to 64 bytes long. The formula is then split into two bit rates and has another rule for the stuff bits of the checksum. The way of thinking stays the same.`,
  );
  await fig(s, A + 'A3_part2_G14_frame.png', 'A CAN frame with 8 bytes: 19 bits for number and control, 64 bits of data, 15 bits of checksum, at most 24 stuff bits, 13 bits for the end and the pause, together 135', {});
  D.card(s, 5.7, 4.25, 7.03, 1.35);
  D.eq(s, EQ + 'canc', 5.85, 4.25, { fs: 22, w: 6.73, h: 1.35 });
  text(s, 's: data bytes, τ: time of one bit. ⌊ ⌋: round down.', 5.7, 5.7, 7.03, 0.4, 16, { color: X.G });
  src(s, `${cites('davis2007', 'iso11898-1-2024')}.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'A3.G14',
    'Text left',
    'The longest wait, step by step',
    [
      'A message waits for one frame that has just started, and for **all more urgent ones** that become ready before it can start.',
      'B is the longest frame on the bus, C_k the length and T_k the period of the more urgent messages. The wait w stands on both sides, so we calculate in rounds.',
      '**Motor 3:** start with w = B = 135. More urgent: 65 + 135 + 135. So w = 470. Nothing new becomes ready in this time, the rounds end.',
      'It has arrived after R = 470 + 135 = **605 µs**.',
    ],
    `RESPONSE TIME ANALYSIS
The equation counts how often message k becomes ready during the wait: the wait plus one bit time, divided by the period, rounded up. Each time it costs C_k.

Start with w = B, put it into the right side, take the result as the new w, and so on, until it does not change. If w + C grows beyond the period of the message, the test has failed.

THE MESSAGES: an emergency stop with 1 byte (65 bits), six motor messages with 8 bytes every 2 ms, a battery message with 8 bytes every 100 ms. 1 Mbit/s.

HISTORY: Tindell and others published this calculation in 1994 and 1995, and it was used for more than ten years. Davis and others showed in 2007 that it could promise too short a time in some cases, because a message can also be delayed by an earlier one of its own kind. The form here takes for B the longest frame of ALL messages, also of the own kind, and holds if every message arrives before the next one of its kind is ready.

The same equation is used for programs on a processor (D4.4), without the frame that has just started if programs can be interrupted.`,
  );
  await fig(s, A + 'A3_part2_G14_worst_case.png', 'Timeline of the worst case for motor 3: battery message 135 microseconds, emergency stop 65, motor 1 and motor 2 135 each, then motor 3; it waits 470 and has arrived after 605', {});
  D.card(s, 5.7, 4.25, 7.03, 1.35);
  D.eq(s, EQ + 'canw', 5.85, 4.25, { fs: 18, w: 6.73, h: 1.35 });
  text(s, 'Orange: the unknown wait. ⌈ ⌉: round up.', 5.7, 5.7, 7.03, 0.4, 16, { color: X.G });
  src(s, `${cites('tindell1995', 'davis2007')}.`, 5.7, 6.4, 7.03);

  s = D.deep(
    'A3.G14',
    'Text left',
    'All messages, calculated and simulated',
    [
      'The table compares the calculated bound with the longest time in a simulation (60 runs of one second, random starts). The wire is busy for 41% of the time.',
      'The simulation stays **below the bound**, because it never met the worst case. So one calculates and does not only test.',
      'With twelve motor messages the load is 82%. The last motor message arrives after 1,820 µs at the latest, still before the next one is due (2,000 µs).',
    ],
    `NUMBERS
Calculated bounds in microseconds: emergency stop 200, motors 1 to 6: 335, 470, 605, 740, 875, 1010, battery 1145.
With twelve motor messages: load 81.8%, motors 335 to 1820, battery 1955.

THE EMERGENCY STOP: 135 (a frame that has just started) + 65 = 200 microseconds.

"DO NOT PLAN MORE THAN HALF" is a rule that one hears often. It is not a law. Whether a load is acceptable depends on lengths, periods and the times by which the messages must arrive. A reserve for errors and for later additions is wise.

THE SIMULATION: 60 independent runs of one second. In each run every message gets a random start and then comes with its period; the bus sends the most urgent waiting message, without interrupting.`,
  );
  {
    const c = JSON.parse(fs.readFileSync(path.join(__dirname, 'A3_part2_go_deeper.json'), 'utf8')),
      seen = (i) => Math.round(Array.isArray(c.can_seen) ? c.can_seen[i] : Object.values(c.can_seen)[i]);
    D.table(
      s,
      [
        ['Message', 'Sent every', 'Bound', 'Longest seen'],
        ...[0, 1, 3, 6, 7].map((i) => [`**${c.can[i].name.replace('emergency', 'Emergency').replace('motor', 'Motor').replace('battery', 'Battery')}**`, i ? c.can[i].period / 1000 + ' ms' : '≥ 10 ms', `${c.can[i].latest.toLocaleString('en-US')} µs`, `${seen(i).toLocaleString('en-US')} µs`]),
      ],
      { x: 5.7, y: 1.35, w: 7.03, colW: [2.2, 1.4, 1.6, 1.83], fs: 17, rowH: [0.55, 0.58, 0.58, 0.58, 0.58, 0.58] },
    );
  }
  D.card(s, 5.7, 5.15, 7.03, 1.2);
  text(s, 'A test shows what **has** happened. A bound says what **can** happen.', 5.95, 5.15, 6.55, 1.2, 19, { valign: 'middle' });
  src(s, '1 Mbit/s, six motor messages with 8 bytes. Our calculation and simulation.', 5.7, 6.45, 7.03);

  s = D.deep(
    'A3.G14',
    'Title only',
    'What the calculation leaves out',
    null,
    `LIMITS OF THE BOUND
ERRORS: after a disturbed frame an error frame of up to 31 bits follows, and the message is sent again. For a bound one needs a largest number of errors in a given time (not the average number). Each one costs the error frame and the longest message that must be sent again. The errors get a term of their own: w = B + E(w + C) + the sum over the more urgent messages. E(t) is the longest time that errors can cost within t. It must cover w AND the own way C, because the message itself can be disturbed, too. The sum stays as it was: once the message is on the wire, no other one can interrupt it.

THE QUEUE IN THE SENDER is the most common surprise. The bus is fair to priorities, but the driver in the computer may put all messages into one queue in the order in which they come. Then an urgent message waits behind unimportant ones of the same computer, and the bus does not know of it (priority inversion). Use a controller with several transmit buffers, or a queue that is sorted by identifier.

JITTER: a message that should be ready every 2 ms is sometimes ready 0.3 ms later. Then two of them can come close together. The complete equation has w + J_k + tau instead of w + tau in the brackets, with the jitter J_k of each more urgent message. The jitter of the message itself is added to R.

THE PROGRAM BEHIND IT: a message that arrives in time and is read 5 ms later is late. The calculation of the bus is one part of the delay budget (A3.6).

WHO SENDS TOO MUCH: a broken device with a small identifier can block everybody. Safety functions therefore do not rely on the bus alone; an emergency stop needs its own evaluated design (E3). And it is an additional measure: it replaces no other protection.`,
  );
  D.table(
    s,
    [
      ['Left out', 'What happens', 'What one does'],
      ['**Errors on the wire**', 'the message is sent again', 'assume a largest number of errors, also during the own message'],
      ['**Queue in the sender**', 'urgent waits behind unimportant', 'sort the queue by identifier'],
      ['**Jitter**', 'two messages come close together', 'add the jitter to w inside ⌈ ⌉'],
      ['**Receiving program**', 'the message is read later', 'add the period of the program'],
      ['**Broken device**', 'it blocks the wire', 'a separate path for the emergency stop'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.0, 4.6, 4.53], fs: 18, rowH: [0.55, 0.68, 0.68, 0.68, 0.68, 0.68] },
  );
  key(s, 'The bound of the wire is one part of the delay from the sensor to the motor. **Add the other parts.**', 5.65, 0.8);
  src(s, `${cites('davis2007')}.`);

  // ──────────────── G15
  s = D.deep(
    'A3.G15',
    'Text left',
    'The best line, calculated',
    [
      'After this item you can fit offset and scale to any number of points, and say how sure they are.',
      'Each measured distance m_i belongs to a known distance d_i. All together they form a table with two unknowns: scale s and offset b.',
      'Because of the noise no line hits all points. **Least squares** takes the line with the smallest sum of squared errors.',
      'The solution is one line of code.',
    ],
    `LEAST SQUARES
Minimise |m - A p|^2. Set the derivative to zero: 2 A^T (A p - m) = 0. This gives the normal equations A^T A p = A^T m.

In the main part: 11 points, scale 1.0099, offset 40.4 mm.

WHY SQUARES? If the noise is Gaussian, independent and equal for all points, the least-squares solution is the most probable one (maximum likelihood). If the points have different noise, divide each row of A and the value m of this row by its sigma.

THE CONDITION: at least two different distances. If all points lie at the same distance, the columns of A are multiples of each other, A^T A has no inverse, and scale and offset cannot be separated. lstsq also returns the rank of A: it must be 2. If there are wrong points, use the absolute error or throw out what does not fit (RANSAC, C3).

NUMBERS: lstsq works with an orthogonal decomposition and is safer than the inverse of A^T A, because the condition number of A^T A is the square of the one of A. Put distances in metres, not in millimetres, or subtract their mean. Then A^T A is well conditioned.

THE SAME EQUATION comes back in the satellites (A3.G10), in the calibration of the wrist (A3.G9), in the calibration of a camera (next item, there it is not linear) and in every linear regression in machine learning.

WHAT IS LEFT: r = m - A p. Look at it over d, over temperature, over time.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 2.2);
  D.eq(s, EQ + 'lsm', 5.85, 1.35, { fs: 20, w: 6.73, h: 2.2 });
  D.card(s, 5.7, 3.7, 7.03, 1.0);
  D.eq(s, EQ + 'lss', 5.85, 3.7, { fs: 24, w: 6.73, h: 1.0 });
  D.code(s, 'A = np.c_[d, np.ones(len(d))]\n(s, b), *_ = np.linalg.lstsq(A, m, rcond=None)\nrest = m - A @ [s, b]      # draw this!', 5.7, 4.85, 7.03, 1.3, 16);
  text(s, 'Result of the example: s = 1.010, b = 40 mm.', 5.7, 6.25, 7.03, 0.4, 16, { color: X.G });

  s = D.deep(
    'A3.G15',
    'Text left',
    'Where to put the points',
    [
      'How sure are s and b? The noise σ of one point and the matrix A give the answer, **before** the first measurement.',
      'Both pictures use ten points with 0.5 mm of noise. The band shows the line plus and minus two standard deviations.',
      'With all points near 1 m the line is unsure by 5 mm at 3 m. Spread over the range it is 0.7 mm.',
      'So measure at the **ends** of the range, and some points in the middle to see a bend.',
    ],
    `COVARIANCE
Cov(p) = sigma^2 (A^T A)^-1. sigma = 0.5 mm is the noise of a mean of 1,000 values (15 / sqrt(1000)).

All near 1 m (0.8 to 1.2): sigma_s = 0.12%, sigma_b = 1.25 mm, correlation -0.99. Scale and offset can hardly be separated: a larger scale with a smaller offset fits as well.
Whole range (0.25 to 2.75): sigma_s = 0.02%, sigma_b = 0.34 mm.

The band at a distance x: sigma^2(x) = [x 1] Cov [x 1]^T.

EXPERIMENT DESIGN: for a straight line the best place is half of the points at each end (D-optimal). But then one cannot see whether it is a line at all. So put some in the middle.

The same thought for a camera: tilt the board and go into the corners (A3.G16). For the arm: poses with very different angles (A2.G3). For learning: data from the whole range in which the robot will work.

WHAT THE BAND DOES NOT CONTAIN: a wrong model. With the bend of our example the line is wrong by 6 mm at the ends, ten times more than the band says.`,
  );
  await fig(s, A + 'A3_part2_G15_where_to_measure.png', 'Uncertainty band of a fitted line: with ten points near one metre it opens to five millimetres at three metres, with ten points over the whole range it stays below one millimetre', {});
  D.card(s, 5.7, 5.45, 7.03, 1.1);
  D.eq(s, EQ + 'lsc', 5.85, 5.45, { fs: 24, w: 6.73, h: 1.1 });

  s = D.deep(
    'A3.G15',
    'Text left',
    'An accelerometer: nine numbers without a machine',
    [
      'Three axes have three offsets **b** and a matrix M: three scales, and three small angles, because the axes are not exactly at right angles.',
      'How can one find them without exact positions? One fact is enough: **at rest the length of the measured vector is g**, in every position.',
      'So put the sensor down in 20 to 40 positions, by hand, and search for the nine numbers with which all lengths become 9.81.',
    ],
    `CALIBRATION WITHOUT KNOWN ANGLES
M is an upper triangular matrix: three scales on the diagonal, three misalignments above it. Together with b nine unknowns. The orientation of the sensor frame itself remains free, so M needs six numbers and not nine.

The problem is not linear. One minimises the sum of (|M (m_i - b)|^2 - g^2)^2 with Gauss-Newton or Levenberg-Marquardt. A good start: M = 1, b = 0.

Tedaldi, Pretto and Menegatti (2014) do this with some dozens of positions, without any equipment, and then calibrate the gyroscope with the accelerometer: between two positions at rest the integrated turning must lead from one measured direction of gravity to the next.

SIX POSITIONS on the faces of a cube give 18 equations and are enough for the scales and offsets if the cube is good.

Do not forget: g is not 9.81 everywhere. It is 9.780 m/s² at sea level on the equator and 9.832 at the poles. For a calibration to a thousandth one looks up the local value.

A magnetometer is calibrated in the same way: the length of the magnetic field of the Earth is the same in all directions (hard-iron and soft-iron errors).`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.0);
  D.eq(s, EQ + 'six', 5.85, 1.35, { fs: 24, w: 6.73, h: 1.0 });
  D.card(s, 5.7, 2.5, 7.03, 1.0);
  D.eq(s, EQ + 'sixls', 5.85, 2.5, { fs: 22, w: 6.73, h: 1.0 });
  D.table(
    s,
    [
      ['Unknown', 'How many', 'Typical size'],
      ['Offsets [[a|b]]', '3', '20 thousandths of g'],
      ['Scales (diagonal of [[t|M]])', '3', 'below 1%'],
      ['Angles between the axes', '3', 'below 1°'],
    ],
    { x: 5.7, y: 3.75, w: 7.03, colW: [3.2, 1.4, 2.43], fs: 17, rowH: [0.48, 0.5, 0.5, 0.5] },
  );
  text(s, 'Test: a position that was not used. Its length must be g, too.', 5.7, 5.9, 7.03, 0.4, 17, { bold: true });
  src(s, `${cites('tedaldi2014')}. Offset: ${cites('bmi088_datasheet')}.`, 5.7, 6.45, 7.03);

  // ──────────────── G16
  s = D.deep(
    'A3.G16',
    'Text left',
    'What is minimised: distances in the picture',
    [
      'After this item you know what the program searches for, how it begins, and how to judge the result.',
      'Unknown are the camera (K with f_x, f_y, c_x and c_y, and the bending **k**) and for each picture the pose R_i, t_i of the board.',
      'The function π calculates where corner j of picture i should appear. The program changes all unknowns until the sum of the squared distances to the seen corners is smallest.',
      'This is the **reprojection error**.',
    ],
    `THE COST FUNCTION
u_ij: corner j seen in picture i, in pixels. X_j: the place of the corner on the board, known from the size of the squares. pi: the complete camera model with bending. It is derived in C3.G1 and not repeated here.

COUNT: 16 pictures with 54 corners give 16 x 54 x 2 = 1,728 numbers. Unknown: 4 + 2 (k1, k2) + 16 x 6 = 102.

The problem is not linear. It is solved with Levenberg-Marquardt. The matrix A of the last item becomes the Jacobian: the derivatives of all pixels with respect to all unknowns. Its covariance formula stays the same.

The size of the squares only sets the unit of the distances t_i. K does not depend on it. A board that is bent does change K.

THE CAMERA ON THE HAND of an arm: the poses of the board are then connected with the poses of the arm, and one looks for one additional fixed pose. That is hand-eye calibration, A2.G3.`,
  );
  await fig(s, A + 'A3_part2_slide23_topic5_cb.jpg', 'Several pictures of a checkerboard with marked corners', {});
  D.card(s, 5.7, 5.05, 7.03, 1.3);
  D.eq(s, EQ + 'repro', 5.8, 5.05, { fs: 20, w: 6.83, h: 1.3 });
  src(s, `${cites('zhang2000')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A3.G16',
    'Text left',
    'A start value from two equations per picture',
    [
      'The search needs a good beginning, and one can calculate it.',
      'The board is flat. So each picture gives a 3 × 3 matrix H, the **homography** from board to picture (C3.G4).',
      'The first two columns of a rotation matrix have length 1 and stand at right angles. This gives **two equations for K** per picture.',
      'B has six unknown entries, one of them is free. Three pictures with different tilts are enough.',
    ],
    `ZHANG'S METHOD
On the board Z = 0, so H = [h1 h2 h3] = lambda K [r1 r2 t]. Then r1 = K^-1 h1 / lambda and r2 = K^-1 h2 / lambda. From r1 . r2 = 0 and |r1| = |r2| follow the two equations on the slide. B is symmetric and describes the image of the absolute conic.

Each picture gives two linear equations for the six entries of B. B is known only up to a factor, so five unknowns: three pictures. If one knows that there is no skew, two pictures can be enough, but only if their four equations are independent. K follows from B by a Cholesky decomposition.

WHEN IT FAILS: if two boards are parallel to each other, their equations are the same. Two boards that are both tilted only up and down (or only left and right) are also not enough, even with different angles: without skew only three of the four equations are independent. The same happens if the second tilt is the mirror image of the first. We checked this with numbers. All boards parallel to the picture plane: f cannot be found at all. This is the mathematical reason for "tilt the board".

After the start value the bending is set to zero, and the search of the last slide improves everything together.

With only the first three of our 16 pictures the program already gives f = 655.8 (truth 656.1). Three good pictures are enough for the model, the others make it sure.`,
  );
  D.card(s, 5.7, 1.35, 7.03, 1.35);
  D.eq(s, EQ + 'homo', 5.8, 1.35, { fs: 18, w: 6.83, h: 1.35 });
  D.table(
    s,
    [
      ['Pictures of the board', 'Equations for K', 'Enough?'],
      ['1', '2', '[[a|no]]'],
      ['2', '4', 'only without skew, if all 4 are independent'],
      ['3, all tilted differently', '6', '[[k|yes]]'],
      ['20, all from the front', 'the same 2', '[[a|no]]'],
    ],
    { x: 5.7, y: 2.95, w: 7.03, colW: [2.8, 1.9, 2.33], fs: 17, rowH: [0.5, 0.5, 0.76, 0.56, 0.5] },
  );
  text(s, 'h₁, h₂: the first two columns of H.', 5.7, 5.95, 7.03, 0.4, 16, { color: X.G });
  src(s, `${cites('zhang2000')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A3.G16',
    'Text left',
    'Look at the errors, not only at their size',
    [
      'The arrows show ten times the error at each corner. On the left the model has no bending: the arrows form a **pattern**, and f is 1% too large.',
      'On the right they are too small to see. Only random errors are left.',
      'Then test with pictures that were not used: 0.05 pixels here, as good as the 0.07 of the calibration.',
      'The covariance also tells how sure each number is: f to ± 0.2 pixels.',
    ],
    `JUDGING A CALIBRATION
Our 16 simulated pictures. Root mean square of the distances: 2.56 pixels without bending, 0.07 with k1 and k2. f: 663.6 and 656.3, truth 656.1.

Standard deviations from the covariance: f_x 0.20, c_x 0.19, c_y 0.15 pixels, k1 0.0003, k2 0.0004. OpenCV: calibrateCameraExtended.

TWO KINDS OF MISTAKES (Hagemann and others, 2022)
1. Systematic: the model does not fit the lens, or the board is bent. The errors have a pattern in the picture. More pictures do not help.
2. Random, with too little information: the errors are small, but f is unsure, because the boards were all similar. The reprojection error does NOT show this. The covariance does.

So three things belong into the file of a calibration: the numbers, the error on test pictures, and the standard deviations.

The best test is the one that belongs to the task: measure a length that you know, at the distance at which the robot will work.`,
  );
  await fig(s, A + 'A3_part2_G16_what_is_left.png', 'Errors at the corners of all pictures as arrows: without a model of the bending long arrows in a pattern, with it almost nothing', {
    key: 'A pattern means: **the model is wrong**. Then more pictures do not help.',
    src: `Our calculation with OpenCV. Two kinds of mistakes: ${cites('hagemann2022')}.`,
  });

  // ──────────────── G17
  s = D.deep(
    'A3.G17',
    'Text left',
    'A wrong angle and a wrong place look different',
    [
      'After this item you can tell from the picture whether the angle, the place or the time between two sensors is wrong.',
      'A point of the laser is turned and shifted into the frame of the camera, then drawn into the picture.',
      '**Angle wrong by θ:** a point moves by the same number of pixels, near or far.',
      '**Place wrong by t:** near points move much, far ones hardly.',
      'So look at a near **and** a far object.',
    ],
    `EXTRINSIC ERRORS
The camera of the pictures in A3.5 has f = 629 pixels. 2 degrees: 629 x tan 2 = 22 pixels, near the centre of the picture. Further out it is more: for a point at the angle phi beside the axis the shift is f (tan(phi + theta) - tan(phi)), at phi = 30 degrees 30 pixels. What the shift does not depend on is the distance. 5 cm: 63 pixels at 0.5 m, 31 at 1 m, 10 at 3 m, 5 at 6 m.

CONSEQUENCE FOR THE CALIBRATION: far objects tell the angle very exactly and the place not at all. Near objects tell a mixture of both. If the board is always at 3 m, an error of the angle can hide in the place.

THREE WAYS TO FIND R AND t
1. A board that both sensors see: the camera finds its plane, the laser its points. Each pose of the board gives equations for a plane.
2. Edges in the picture and jumps in the depth: turn and shift until they lie on each other. It works without a board, during normal driving, from a good start value.
3. Movement: both sensors measure their own movement; the connection is the hand-eye equation A X = X B (A2.G3). It needs turning about at least two different axes.

A robot that drives on a flat floor turns about one axis only. The height of the sensor cannot be found from its movement.`,
  );
  await fig(s, A + 'A3_part2_G17_error_in_picture.png', 'Shift in pixels over the distance of the object: 22 pixels everywhere for a wrong angle of two degrees, a falling curve for a wrong place of five centimetres', {});
  D.card(s, 5.7, 4.9, 1.95, 1.5);
  D.eq(s, EQ + 'pxrot', 5.75, 4.9, { fs: 17, w: 1.85, h: 1.5 });
  D.card(s, 7.78, 4.9, 1.55, 1.5);
  D.eq(s, EQ + 'pxtra', 7.82, 4.9, { fs: 18, w: 1.47, h: 1.5 });
  D.card(s, 9.46, 4.9, 3.27, 1.5);
  D.eq(s, EQ + 'ext', 9.51, 4.9, { fs: 18, w: 3.17, h: 1.5 });

  s = D.deep(
    'A3.G17',
    'Text left',
    'How late is one of them? Shift until it fits',
    [
      'Two sensors on the same body feel the same turning. The gyroscope reports it at once, the camera (from the movement of the picture) later.',
      'Shift one curve against the other and calculate for each shift how well they fit, the **correlation**. The best shift is the delay between them.',
      'Here: the best whole step is 50 ms. A parabola through the top gives **46 ms**, the truth is 47.',
      'Without the correction a robot that turns at 90° per second is wrong by 4°.',
    ],
    `DELAY BY CORRELATION
Simulation: 20 seconds, 100 values per second, the second sensor 47 ms late and with six times as much noise as the first.

FINER THAN ONE STEP: take the highest value and its two neighbours, put a parabola through them, and use its top. The error is then well below one step of 10 ms.

WHAT THE MOVEMENT MUST BE LIKE: irregular. With a regular swinging all shifts by a full period fit equally well. At rest nothing fits. Screw both sensors to one stiff plate and move this plate by hand in all directions, some quickly. Do not do this with a whole robot: it is heavy, and nobody should hold a robot whose motors have power.

IN THE EXAMPLE both curves belong to the same axis, so they also have negative values. IF THE AXES ARE NOT KNOWN use the length |omega| of the turning speed vector. It is the same in every frame. So one can find the delay before one knows how the sensors are mounted. First the time, then the rotation, then the place.

THE COMPLETE WAY: delay, rotation and place are unknowns in one large least-squares problem, with a smooth curve (B-splines) for the movement. Furgale, Rehder and Siegwart (2013) do this for camera and inertial sensor; their program Kalibr is widely used.

A delay that changes from message to message cannot be found like this. Then one needs stamps from the hardware.`,
  );
  await fig(s, A + 'A3_part2_G17_delay_by_shifting.png', 'Left: turning speed from a gyroscope and, later and noisier, from a camera. Right: the correlation over the shift has its top at 46 ms', {});
  formula(s, EQ + 'shift', ['ω: turning speed, same axis', 'needs an irregular movement'], 5.7, 5.45, 7.03, 1.0, { fs: 15, size: 15, split: 4.1 });
  src(s, `Simulation. The complete method: ${cites('furgale2013')}.`, 5.7, 6.55, 7.03);

  // ──────────────── G18
  s = D.deep(
    'A3.G18',
    'Text left',
    'Trust the message with the shortest way',
    [
      'After this item you know why a clock comparison can be wrong without any sign of it, and what one does.',
      'The calculation assumes that both ways take equally long. If they differ, the error is **half the difference**. The four times do not show it.',
      'Messages wait in the network, and waiting only makes a way **longer**. So the exchange with the shortest total time has waited least.',
      'In the simulation all 400 results scatter by 41 µs, the ten quickest by 2 µs.',
    ],
    `ASYMMETRY
offset = (t2 - t1 - t4 + t3) / 2. Put in t2 - t1 = d_there + o and t4 - t3 = d_back - o: the result is o + (d_there - d_back) / 2.

THE PICTURE: every dot is one exchange. True offset 500 microseconds, the way 100 in each direction, plus random waiting with a mean of 60. The dots fill a wedge. Its point lies at the truth.

NTP uses this: of the last eight exchanges it takes the one with the smallest delay (clock filter in RFC 5905).

WHAT DOES NOT HELP: if one direction is ALWAYS 80 microseconds longer (another cable, another route), the point of the wedge lies 40 too high. No calculation from these four times can find that. One must measure the ways, or avoid the reason.

PTP with hardware stamps removes the waiting inside the computers. Switches that know PTP write into the message how long it stayed inside them (transparent clock). What is left is the asymmetry of the cables.`,
  );
  await fig(s, A + 'A3_part2_G18_clocks.png', 'Calculated clock error over the total time of the exchange: the dots form a wedge whose point lies at the true value of 500 microseconds', {});
  D.card(s, 5.7, 5.15, 7.03, 1.15);
  D.eq(s, EQ + 'asym', 5.85, 5.15, { fs: 20, w: 6.73, h: 1.15 });
  src(s, `Simulation. Choice of the shortest delay: ${cites('rfc5905')}. PTP: ${cites('ieee1588-2019')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A3.G18',
    'Text left',
    'Learn how fast the clock runs',
    [
      'Setting a clock again and again makes small jumps. A speed that is calculated across a jump is wrong.',
      'Better: estimate the offset **and the rate r**. Then the clock is corrected all the time, without jumps.',
      'It is the line of A3.G15 again: scale 1 + r and offset b.',
      'If the network fails, a clock with a known rate goes on for a long time.',
    ],
    `OFFSET AND RATE
Take pairs of times (reference, sensor) from good exchanges and fit a line. r is the relative error of the rate, for example 20 ppm.

NUMBERS for one hour without contact: rate unknown, 20 ppm: 72 ms. Rate known to 0.1 ppm: 0.36 ms.

THE RATE CHANGES with the temperature of the crystal. So one uses a window of some minutes, or a control loop: NTP and PTP programs steer the rate of the clock with a PI controller (A2.5). The I part learns the rate, the P part removes the offset.

NEVER USE A CLOCK THAT CAN JUMP for measuring durations. Operating systems have two clocks: the time of day, which may be set, and a monotonic clock, which only runs forward. In Python: time.time() and time.monotonic(). Speeds and timeouts belong to the second one.

A SENSOR WITH ITS OWN CLOCK and no PTP: its time stamps are regular, but on its own scale. The arrival times are on the right scale, but irregular. Fit the lower edge of (arrival time - sensor time): the quickest messages again. This gives regular times on the scale of the computer.`,
  );
  formula(s, EQ + 'rate', ['[[t|r]]: rate, for example 20 ppm', '[[a|b]]: offset at the start'], 5.7, 1.35, 7.03, 1.2, { fs: 21, size: 16, split: 4.1 });
  D.table(
    s,
    [
      ['One hour without contact', 'Error of the clock'],
      ['Only the offset was corrected (rate 20 ppm)', '[[a|72 ms]]'],
      ['The rate is known to 0.1 ppm', '[[k|0.36 ms]]'],
    ],
    { x: 5.7, y: 2.8, w: 7.03, colW: [4.9, 2.13], fs: 18, rowH: [0.5, 0.58, 0.58] },
  );
  D.code(s, 't0 = time.monotonic()        # never jumps\n...\ndt = time.monotonic() - t0   # a duration\n\nstamp = time.time()          # may be set back', 5.7, 4.65, 7.03, 1.85, 15);

  // ──────────────── G19
  s = D.deep(
    'A3.G19',
    'Text left',
    'What we do not know about 0.505',
    [
      'After this item you can write a number with its uncertainty, by the usual rules (the **GUM**).',
      'Write down how the number was calculated. Then list for each part what is not known exactly.',
      'Some parts come from many values: the noise. For others we know only a limit: the tape measure is right within ±2 mm. If each value within ±a is equally likely, the **standard uncertainty** is a/√3.',
      'Then translate each into millimetres of the result.',
    ],
    `THE BUDGET
d = m - b - v Dt.

NOISE: a simulation of the median of nine values with 15 mm of noise. At rest and without dust its standard deviation is 6.1 mm. But our robot drives, so the nine true distances are spread over 40 mm, and 3% of the values are dust. Then it is 7.4 mm. (The dust also pulls the median down by 0.9 mm on average. We leave that out.)
OFFSET: the median of 1,000 values: 0.6 mm. The tape measure with which we put the robot at 500 mm: limits 2 mm.
DELAY: 100 ms, limits 10 ms (our estimate: the sheet gives no tolerance). At 0.5 m/s 5 mm.
SPEED: 0.5 m/s, limits 2%. The correction is 50 mm, so 1 mm.
STEP: 1 mm, limits 0.5.

TYPE A AND TYPE B: the GUM calls values from statistics type A and values from other knowledge type B. Both are treated in the same way afterwards.

SENSITIVITY: c_i says by how many millimetres the result changes if the input changes by one unit. This is the derivative of the formula. For the delay it is -v, so 0.5 mm per ms, and a longer delay makes d smaller. The sign disappears in the square. It matters if two inputs are wrong together; then the full formula is u_c^2 = c^T S c with the covariance matrix S.

ERROR AND UNCERTAINTY are two words. The error of 0.505 is 5 mm (we know it only because we have a tape measure). The uncertainty says how large the error may be, without knowing it.`,
  );
  D.card(s, 5.7, 1.35, 4.2, 0.85);
  D.eq(s, EQ + 'model', 5.8, 1.35, { fs: 22, w: 4.0, h: 0.85 });
  D.card(s, 10.05, 1.35, 2.68, 0.85);
  D.eq(s, EQ + 'gumu', 10.1, 1.35, { fs: 15, w: 2.58, h: 0.85 });
  D.table(
    s,
    [
      ['Part', 'What we know', 'Limit in mm', 'Uncertainty u in mm'],
      ['Noise after the median', 'simulated, driving', '', '**7.4**'],
      ['Offset', '1,000 values', '', '0.6'],
      ['Tape measure', '±2 mm', '2', '1.2'],
      ['Delay', '±10 ms, estimated', '5', '**2.9**'],
      ['Speed', '±2%', '1', '0.6'],
      ['Step of the converter', '±0.5 mm', '0.5', '0.3'],
    ],
    { x: 5.7, y: 2.4, w: 7.03, colW: [2.3, 2.03, 1.2, 1.5], fs: 16, rowH: [0.68, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46] },
  );
  src(s, `${cites('jcgm100-2008')}.`, 5.7, 6.45, 7.03);

  s = D.deep(
    'A3.G19',
    'Text left',
    '505 mm, with an uncertainty of 16 mm',
    [
      'Independent parts are added **as squares**. Together: 8 mm. Twice this value, 16 mm, holds in about 95% of the cases.',
      'We write: **505 mm ± 16 mm (k = 2)**. The k says that two standard uncertainties are meant.',
      'The chart shows which part to improve first: the noise. A more exact tape measure would change almost nothing.',
      'The truth, 500 mm, lies inside.',
    ],
    `THE SUM
u_c^2 = 7.35^2 + 0.59^2 + 1.15^2 + 2.89^2 + 0.58^2 + 0.29^2 = 64.5, u_c = 8.0 mm. k = 2: 16 mm.

CHECK BY SIMULATION: draw all six parts at random 400,000 times. 95.4% of the results lie within 16 mm. Good agreement, because the largest part has the form of a bell.

HOW TO IMPROVE: a sensor with more values per second would reduce the noise without more delay. If the delay were known exactly, only 7.5 mm would remain.

WHAT AVERAGING DOES NOT IMPROVE: offset, tape measure and delay belong to this robot. They are the same in every drive, and we assume the same for the speed. If one took the mean of 100 drives, the 7.4 mm would shrink to 0.7, and the other 3.2 mm would stay.

THE BRAKE needs another question: how near can the counter be in the worst case? The 95% do not answer it, and a larger k does not either, because noise has no largest value. One needs a reserve in the requirement (A3.9), a limit for every part (delay, brake, floor), a plan for the case that the sensor fails, and a test with many stops. E3 is about this.

If somebody gives you a number without uncertainty, ask for it. If somebody gives one, ask for k.`,
  );
  s.addChart(
    pres.charts.BAR,
    [{ name: 'Share of the sum of squares in %', labels: ['Noise', 'Delay', 'Tape measure', 'The other three'], values: [84, 13, 2, 1] }],
    {
      x: 5.7, y: 1.35, w: 7.03, h: 3.5, barDir: 'bar', chartColors: [HX.t], barGapWidthPct: 40, ...D.chartFonts,
      catAxisLabelFontSize: 15, catAxisLabelColor: X.INK, catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 96,
      showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0"%"', dataLabelFontSize: 15, dataLabelFontBold: true, showLegend: false,
      showTitle: true, title: 'Share of each part in the sum of squares', titleFontSize: 15, titleColor: X.INK,
      altText: 'Bar chart: noise 84%, delay 13%, tape measure 2%, offset, speed and step together 1%', objectName: 'Shares of the uncertainty',
    },
  );
  D.card(s, 5.7, 5.05, 7.03, 1.2);
  D.eq(s, EQ + 'gumc', 5.85, 5.05, { fs: 24, w: 6.73, h: 1.2 });
  src(s, `Rules: ${cites('jcgm100-2008')}. Numbers: our calculation, checked by simulation.`, 5.7, 6.4, 7.03);

  polishAll();
  await D.save(path.join(__dirname, '../decks/A3_2_Can_You_Trust_a_Number.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
