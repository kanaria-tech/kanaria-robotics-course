// Lecture E8 "How do I build my own robot?", one deck.   node E8/E8_deck.js   ->  decks/E8_How_Do_I_Build_My_Own_Robot.pptx
// Order: opening, E8.1 to E8.6, exercise, wrap-up, Go deeper (E8.G1 to E8.G10). One file for each part, see the list at the end.
// Numbers: E8_numbers.py, E8_webots_experiments.py. Pictures: see README.md in this folder.
const path = require('path');
const NAME = 'How do I build my own robot?';
const H = require('../lib/head.js')('E8', NAME, 0, 'E8_title_picture.jpg');
const { D, X, W } = H;

// helpers that all parts of this deck use
const L = { NAME, AMB: 'B9770E', EUR: 'Example prices of our own shop, rounded, December 2026. No offers.' };
// one key sentence in a card over the whole width
L.key = (s, t, y = 5.85, h = 0.8, fs = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs, valign: 'middle' });
};
// cards in two columns: [letter or number, heading, text, colour]
L.four = (s, list, y0 = 2.45, h = 1.58, step = 1.72, fs = 16.5) =>
  list.forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = y0 + Math.floor(i / 2) * step;
    D.card(s, x, y, 5.95, h);
    D.dot(s, x + 0.22, y + (h - 0.75) / 2, 0.75, r[3], r[0], { fs: r[0].length > 1 ? 17 : 25 });
    D.txt(s, r[1], { x: x + 1.2, y: y + 0.17, w: 4.6, h: 0.42, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: x + 1.2, y: y + 0.62, w: 4.6, h: h - 0.68, fontSize: fs });
  });
// three cards side by side: [heading, text, icon, colour]
L.three = async (s, list, y = 2.0, h = 3.6, fs = 16.5) => {
  for (let i = 0; i < 3; i++) {
    const [head, text, Ic, col] = list[i],
      x = 0.6 + i * 4.11;
    D.card(s, x, y, 3.91, h);
    D.dot(s, x + 0.25, y + 0.25, 0.95, col, '');
    await D.icon(s, Ic, x + 0.47, y + 0.47, 0.51, W, head);
    D.txt(s, head, { x: x + 1.38, y: y + 0.25, w: 2.4, h: 0.95, fontSize: 20, bold: true, color: col === X.P ? L.AMB : col, valign: 'middle' });
    D.txt(s, text, { x: x + 0.25, y: y + 1.4, w: 3.45, h: h - 1.5, fontSize: fs, paraSpaceAfter: 6 });
  }
};
// the first line of a Go deeper slide without a text column: what the reader gets
L.get = (s, t) => D.txt(s, '//' + t + '//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
// a table over the whole width
L.table = (s, rows, colW, o = {}) => D.table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW, fs: 16, rowH: 0.6, ...o });
// a picture over the whole width, h = height
L.wide = async (s, f, alt, y = 1.35, w = 12.13) => {
  const m = await require('sharp')(f, { pages: 1 }).metadata(),
    h = (w * (m.pageHeight || m.height)) / m.width;
  D.img(s, f, 0.6 + (12.13 - w) / 2, y, w, h, alt);
  return y + h;
};
// H.fig of lib/head.js, but a high picture gets smaller, so that caption, key sentence and source always have room.
// o.bottom: the picture ends above this line (for a slide with a formula below it); o.kh: height of the key sentence
H.fig = async (s, file, alt, o = {}) => {
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    end = o.bottom || (o.src ? 6.45 : 6.6),
    cap = o.cap ? 0.4 : 0,
    kh = o.key ? o.kh || 0.95 : 0,
    k = m.width / (m.pageHeight || m.height),
    h = Math.min(7.03 / k, end - 1.35 - cap - (kh ? kh + 0.08 : 0)),
    w = h * k;
  D.img(s, file, 5.7 + (7.03 - w) / 2, 1.35, w, h, alt);
  let y = 1.35 + h + 0.07;
  if (o.cap) (H.cap(s, o.cap, 5.7, y, 7.03, 0.3), (y += 0.4));
  if (o.key) {
    const high = Math.min(end - y, 1.35);
    D.card(s, 5.7, y, 7.03, high);
    D.txt(s, o.key, { x: 5.95, y, w: 6.55, h: high, fontSize: o.fs || 18, valign: 'middle' });
  }
  if (o.src) H.src(s, o.src, 5.7, 6.55, 7.03);
};

(async () => {
  for (const f of ['1_wish', '2_parts', '3_building', '4_faults', '5_the_day', '6_sharing', '7_end', '8_go_deeper']) await require('./E8_slides_' + f + '.js')(H, L);
  await D.save(path.join(__dirname, '../decks/E8_How_Do_I_Build_My_Own_Robot.pptx'));
})();
