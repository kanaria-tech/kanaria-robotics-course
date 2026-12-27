// Lecture C1, part 1: How do robot programs talk?
// Main part for newcomers (slides_a, slides_b), "Go deeper" C1.G1 to C1.G8 at the end (slides_c_deep).
// Every number is computed in C1/C1_part1_numbers.py or measured with C1/C1_ros2_programs/part1_measure.py.
const NAME = 'How do robot programs talk?';
const H = require('../lib/head.js')('C1', NAME, 1, 'C1_part1_title_picture.jpg');
const U = require('./C1_part1_deck_helpers.js')(H, require('./C1_shared_deck_helpers.js')(H));
(async () => {
  await require('./C1_part1_deck_slides_a.js')(H, U);
  await require('./C1_part1_deck_slides_b.js')(H, U);
  await require('./C1_part1_deck_slides_c_deep.js')(H, U);
  U.checkMinutes();
  await H.D.save(require('path').join(__dirname, '../decks/C1_1_How_Do_Robot_Programs_Talk.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
