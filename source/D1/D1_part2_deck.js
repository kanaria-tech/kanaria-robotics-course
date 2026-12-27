// Deck D1_2 "Where do I hold it?". Build: node D1/D1_part2_deck.js -> decks/D1_2_Where_Do_I_Hold_It.pptx
// Numbers: D1_part2_numbers.py -> D1_part2_measured.json, D1_part2_numbers_deeper.py -> D1_part2_measured_deeper.json,
//          D1_part2_webots_measurements.py (exercise)
// Pictures: D1_part2_new_figures.py, D1_part2_new_figures_3d.py and the older scripts D1_part2_*.py. Formulas: D1_part2_equations.py
const fs = require('fs'),
  path = require('path'),
  NAME = 'Where do I hold it?';
const H = require('../lib/head.js')('D1', NAME, 2, 'D1_part2_title_picture.jpg');
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const M = rd('D1_part2_measured.json'), // numbers of the main slides
  N = rd('D1_part2_measured_deeper.json'); // numbers of the Go deeper slides
(async () => {
  await require('./D1_part2_deck_slides_a.js')(H, M, N); // opening, D1.2
  await require('./D1_part2_deck_slides_b.js')(H, M, N); // D1.3, D1.7
  await require('./D1_part2_deck_slides_c.js')(H, M, N); // exercise, closing
  await require('./D1_part2_deck_slides_d.js')(H, M, N); // Go deeper
  await H.D.save(path.join(__dirname, '../decks/D1_2_Where_Do_I_Hold_It.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
