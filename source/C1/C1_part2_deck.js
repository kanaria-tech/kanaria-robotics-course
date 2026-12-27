// Lecture C1, part 2: Why does it fail in the building?
// Main part for newcomers (slides_a, slides_b), "Go deeper" C1.G9 to C1.G18 at the end (slides_c_deep).
// Every number is computed in C1/C1_part2_numbers.py or measured with the programs in C1/C1_ros2_programs/ (part2_...).
const NAME = 'Why does it fail in the building?';
const H = require('../lib/head.js')('C1', NAME, 2, 'C1_part2_title_picture.jpg');
const U = require('./C1_part2_deck_helpers.js')(H, require('./C1_shared_deck_helpers.js')(H));
(async () => {
  await require('./C1_part2_deck_slides_a.js')(H, U);
  await require('./C1_part2_deck_slides_b.js')(H, U);
  await require('./C1_part2_deck_slides_c_deep.js')(H, U);
  U.checkMinutes();
  await H.D.save(require('path').join(__dirname, '../decks/C1_2_Why_Does_It_Fail_in_the_Building.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
