// Deck C4_1 "A map from nothing". Build: node C4/C4_part1_deck.js
const fs = require('fs'),
  path = require('path'),
  NAME = 'A map from nothing';
const H = require('../lib/head.js')('C4', NAME, 1, 'C4_part1_title_picture.jpg');
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = rd('C4_part1_chart_data.json'), // written by C4_part1_numbers.py
  M = rd('C4_part1_measured.json');
// like H.fig, but the card with the key sentence is never higher than 1.2 in
H.fig = async (s, file, alt, o = {}) => {
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    h = (7.03 * (m.pageHeight || m.height)) / m.width,
    y = 1.35 + h + 0.12,
    ch = Math.min(1.2, (o.src ? 6.45 : 6.6) - y);
  H.D.img(s, file, 5.7, 1.35, 7.03, h, alt);
  if (o.key && ch < 0.4) throw new Error(`picture too high for a key sentence: ${file}`);
  if (o.key) {
    H.D.card(s, 5.7, y, 7.03, ch);
    H.D.txt(s, o.key, { x: 5.95, y, w: 6.55, h: ch, fontSize: o.fs || (ch > 1 ? 20 : 18), valign: 'middle' });
  }
  if (o.src) H.src(s, o.src, 5.7, 6.55, 7.03);
};
(async () => {
  await require('./C4_part1_deck_slides_a.js')(H, J); // opening, C4.1, C4.2
  await require('./C4_part1_deck_slides_b.js')(H, J, M); // C4.3, C4.4, exercise, closing
  await require('./C4_part1_deck_slides_c.js')(H, J, M); // Go deeper, C4.G1 to C4.G10
  await H.D.save(path.join(__dirname, '../decks/C4_1_A_Map_from_Nothing.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
