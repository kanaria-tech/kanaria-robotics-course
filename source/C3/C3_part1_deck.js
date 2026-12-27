// Deck C3_1 "From pixels to positions". Build: node C3/C3_part1_deck.js
const fs = require('fs'),
  path = require('path'),
  NAME = 'From pixels to positions';
const H = require('../lib/head.js')('C3', NAME, 1, 'C3_part1_title_picture.jpg');
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = rd('C3_part1_object_detection.json'),
  P2 = rd('C3_part1_marker_detection.json');
(async () => {
  await require('./C3_part1_deck_slides_a.js')(H, J, P2); // opening, C3.1, C3.6
  await require('./C3_part1_deck_slides_b.js')(H, J, P2); // C3.7, C3.5, exercise, closing
  await require('./C3_part1_deck_slides_c.js')(H); // Go deeper, C3.G1 to C3.G10 and C3.G20
  await H.D.save(path.join(__dirname, '../decks/C3_1_From_Pixels_to_Positions.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
