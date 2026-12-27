// Deck E1_2 "Many robots in one hall". Build: node E1/E1_part2_deck.js
// Slides: E1_part2_deck_slides_a.js (opening, E1.3, E1.4), _b.js (E1.6, exercise, closing), _c.js (Go deeper).
// Numbers: E1_part2_numbers.py, E1_part2_ten_robots.py, E1_part2_warehouse_many_starts.py, E1_part2_paths.py,
// E1_part2_signs.py, E1_part2_second_road.py and E1_part2_measure_exercise.py (Webots). Each script writes a .json file with its own name.
// E1_part2_check_slide_code.py runs all programs that stand on the slides.
const fs = require('fs'),
  path = require('path'),
  NAME = 'Many robots in one hall';
// The minutes: every note begins with "NAME (n min)". They are added up here, so that the totals on the slides are right.
const MIN = {};
{
  let part = '@OPEN@';
  for (const f of ['a', 'b'])
    for (const l of fs.readFileSync(path.join(__dirname, `E1_part2_deck_slides_${f}.js`), 'utf8').split('\n')) {
      const sec = l.match(/D\.section\('([^']*)'/),
        m = l.match(/`.*\((\d+) min\)/);
      if (sec) part = { Opening: '@OPEN@', 'E1.3': '@T3@', 'E1.4': '@T4@', 'E1.6': '@T6@', Exercise: '@EX@' }[sec[1].split(' ')[0]];
      if (/'Five sentences to take home'/.test(l)) part = '@END@';
      if (m) MIN[part] = (MIN[part] || 0) + +m[1];
      if (/^ {8}name: '/.test(l)) MIN[part] += 4; // each slide with four questions of the quiz
    }
  MIN['@TOTAL@'] = Object.values(MIN).reduce((a, b) => a + b, 0);
}
const minutes = (t) => (typeof t === 'string' ? t.replace(/@[A-Z0-9]+@/g, (k) => MIN[k] ?? k) : t);
const H = require('../lib/head.js')('E1', NAME, 2, 'E1_part2_title_picture.jpg');
const { X, HX } = H,
  { D, pres } = H;
const rd = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const DATA = {
  T: rd('E1_part2_ten_robots.json'),
  M: rd('E1_part2_warehouse_many_starts.json'),
  P: rd('E1_part2_paths.json'),
  J: rd('E1_part2_numbers.json'),
  Z: rd('E1_part2_signs.json'),
};
{
  const slide = D.slide,
    code = D.code,
    opener = H.opener,
    roadmap = H.roadmap;
  // a program that does not fit into its box is an error
  D.code = (s, src, x, y, w, h, fs) => {
    const L = src.split('\n'),
      wide = Math.floor(((w - 0.4) * 72) / (0.6 * fs)),
      high = (h - 0.12) / ((1.2 * fs) / 72);
    for (const l of L) if (l.length > wide) throw new Error(`line of a program too long (${l.length} > ${wide}): ${l}`);
    if (L.length > high) throw new Error(`program too long for its box (${L.length} > ${high.toFixed(1)} lines): ${L[0]}`);
    return code(s, src, x, y, w, h, fs);
  };
  D.slide = (layout, title, body, notes) => slide(layout, title, body, minutes(notes));
  H.opener = (no, title, lines, time, notes) => opener(no, title, lines, minutes(time), minutes(notes));
  H.roadmap = (s, rows) => roadmap(s, rows.map((r) => r.map(minutes)));
}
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
(async () => {
  await require('./E1_part2_deck_slides_a.js')(H, DATA); // opening, E1.3, E1.4
  await require('./E1_part2_deck_slides_b.js')(H, DATA); // E1.6, exercise, closing
  await require('./E1_part2_deck_slides_c.js')(H, DATA); // Go deeper, E1.G11 to E1.G21
  await D.save(path.join(__dirname, '../decks/E1_2_Many_Robots_in_One_Hall.pptx'));
  console.log('minutes', JSON.stringify(MIN));
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
