// Deck E1_1 "Many robots without a boss". Build: node E1/E1_part1_deck.js
// Numbers: E1_part1_numbers.py, E1_part1_mowing_team.py, E1_part1_exploration_offices.py, E1_part1_corridor_learning.py,
// and E1_part1_measure_exercise.py (Webots). Each script writes a .json file with its own name.
const fs = require('fs'),
  path = require('path'),
  NAME = 'Many robots without a boss';
const H = require('../lib/head.js')('E1', NAME, 1, 'E1_part1_title_picture.jpg');
const { X, HX } = H,
  { D, pres } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const J = rd('E1_part1_numbers.json'),
  L = rd('E1_part1_corridor_learning.json'),
  O = rd('E1_part1_exploration_offices.json'),
  E = rd('E1_part1_exercise_measured.json');

// like H.fig in lib/head.js, but the card with the key sentence is never higher than 1.2 in
H.fig = async (s, file, alt, o = {}) => {
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    h = (7.03 * (m.pageHeight || m.height)) / m.width,
    y = 1.35 + h + 0.12,
    ch = Math.min(1.2, (o.src ? 6.45 : 6.6) - y);
  D.img(s, file, 5.7, 1.35, 7.03, h, alt);
  if (o.key && ch < 0.4) throw new Error(`picture too high for a key sentence: ${file}`);
  if (o.key) H.key(s, o.key, 5.7, y, 7.03, ch, { fs: o.fs || (ch > 1 ? 20 : 18) });
  if (o.cap) D.txt(s, o.cap, { x: 5.7, y: y - 0.02, w: 7.03, h: 0.4, fontSize: 15, color: X.G });
  if (o.src) H.src(s, o.src, 5.7, 6.55, 7.03);
};
// a bar chart. series: [[name, values, colour], ...]
H.bar = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(
    pres.charts.BAR,
    series.map((q) => ({ name: q[0], labels, values: q[1] })),
    {
      x, y, w, h,
      barDir: o.dir || 'col',
      barGapWidthPct: o.gap ?? 60,
      chartColors: o.cols || series.map((q) => HX[q[2]] || q[2]),
      ...D.chartFonts,
      catAxisLabelFontSize: o.cf || 14,
      valAxisHidden: true,
      valGridLine: { style: 'none' },
      valAxisMinVal: 0,
      valAxisMaxVal: o.hi,
      showValue: true,
      dataLabelFontSize: o.lf || 15,
      dataLabelFontBold: true,
      dataLabelColor: X.INK,
      dataLabelPosition: 'outEnd',
      dataLabelFormatCode: o.fmt || 'General',
      showLegend: series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showTitle: true,
      title: o.title,
      titleFontSize: 15,
      titleColor: X.INK,
      showCatAxisTitle: !!o.xt,
      catAxisTitle: o.xt,
      catAxisTitleFontSize: 14,
      catAxisTitleColor: X.G,
      altText: o.alt || o.title,
      objectName: o.title,
    },
  );
// a card with one key sentence
H.key = (s, t, x, y, w, h, o = {}) => {
  D.card(s, x, y, w, h, o.fill ? { fill: o.fill } : undefined);
  D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: o.fs || 18, valign: 'middle', paraSpaceAfter: 5 });
};
// robots as dots with links. P: [[x, y], ...] in inches, links: [[i, j], ...]
H.net = (s, x, y, P, links, o = {}) => {
  links.forEach((l) => D.line(s, x + P[l[0]][0], y + P[l[0]][1], x + P[l[1]][0], y + P[l[1]][1], { color: l[2] || o.line || 'B9C3CB', w: o.w || 2 }));
  P.forEach((p, i) => {
    const r = p[2] || o.r || 0.3;
    D.dot(s, x + p[0] - r / 2, y + p[1] - r / 2, r, p[3] || o.col || X.S, p[4] ?? '', { fs: o.fs || 12 });
  });
};
(async () => {
  await require('./E1_part1_deck_slides_a.js')(H, J, E); // opening, E1.1, E1.2
  await require('./E1_part1_deck_slides_b.js')(H, J, L, O, E); // E1.5, E1.7, exercise, closing
  await require('./E1_part1_deck_slides_c.js')(H, J, L); // Go deeper, E1.G1 to E1.G10
  await D.save(path.join(__dirname, '../decks/E1_1_Many_Robots_Without_a_Boss.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
