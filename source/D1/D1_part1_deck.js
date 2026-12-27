// Deck D1_1 "Which points are the cup?". Build: node D1/D1_part1_deck.js -> decks/D1_1_Which_Points_Are_the_Cup.pptx
// Numbers: D1_part1_numbers.py -> D1_part1_measured.json, D1_part1_open_words_model.py, D1_part1_webots_measurements.py
// Pictures: D1_part1_new_figures.py and the older scripts D1_part1_*.py. Formulas: D1_part1_equations.py
const fs = require('fs'),
  path = require('path'),
  NAME = 'Which points are the cup?';
const H = require('../lib/head.js')('D1', NAME, 1, 'D1_part1_title_picture.jpg');
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = rd('D1_part1_numbers.json'), // small network for words and pictures (older script)
  M = rd('D1_part1_measured.json'); // all other numbers
(async () => {
  await require('./D1_part1_deck_slides_a.js')(H, J, M); // opening, D1.1, D1.4
  await require('./D1_part1_deck_slides_b.js')(H, J, M); // D1.5, D1.6
  await require('./D1_part1_deck_slides_c.js')(H, J, M); // exercise, closing, Go deeper
  await H.D.save(path.join(__dirname, '../decks/D1_1_Which_Points_Are_the_Cup.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
