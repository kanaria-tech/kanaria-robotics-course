// Lecture E2: Who goes first? People and robots.
// One question: how does a robot behave so that people feel well beside it and understand it?
// Main part for newcomers; "Go deeper" (E2.G1 to E2.G14) at the end.
// Numbers: E2/E2_numbers.py (calculated), E2/E2_exercise_measured_again.py (Webots), E2_numbers_a/b/c.json (animations).
//   cd source && node E2/E2_deck.js        -> decks/E2_Who_Goes_First.pptx
const fs = require('fs'),
  path = require('path');
const NAME = 'Who goes first?';
const H = require('../lib/head.js')('E2', NAME, 0, 'E2_title_picture.jpg');
const { D, pres, X, S } = H;
const read = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, f), 'utf8'));
const N = read('E2_numbers_d.json'),
  C = read('E2_numbers_c.json'),
  M = read('E2_exercise_measured_again.json');
H.DAMB = 'B9770E'; // amber for text on a light ground
// Charts with bars. series: [[name, values, colour]]
H.bars = (s, labels, series, x, y, w, h, o = {}) =>
  s.addChart(pres.charts.BAR, series.map((q) => ({ name: q[0], labels, values: q[1] })), {
    x, y, w, h,
    barDir: o.dir || 'col',
    barGrouping: o.group || 'clustered',
    barGapWidthPct: o.gap ?? 55,
    chartColors: o.colors || series.map((q) => q[2]),
    ...D.chartFonts,
    catAxisLabelFontSize: o.cfs || 14,
    valAxisLabelFontSize: 13,
    valAxisMinVal: 0,
    valAxisMaxVal: o.max,
    valAxisMajorUnit: o.unit,
    valAxisLabelFormatCode: o.fmt || 'General',
    valAxisHidden: !!o.hide,
    valGridLine: o.hide ? { style: 'none' } : undefined,
    showValue: o.values !== false,
    dataLabelFormatCode: o.vfmt || o.fmt || 'General',
    dataLabelFontSize: 15,
    dataLabelPosition: o.pos || 'outEnd',
    dataLabelColor: o.vcol || X.INK,
    dataLabelFontBold: true,
    showLegend: series.length > 1,
    legendPos: 'b',
    legendFontSize: 14,
    showCatAxisTitle: !!o.xt,
    catAxisTitle: o.xt,
    catAxisTitleFontSize: 14,
    catAxisTitleColor: X.G,
    showTitle: true,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    altText: o.alt || o.title,
    objectName: o.title,
  });
// A row of numbered steps: [[head, text, colour]]
H.steps = (s, list, x, y, w, h, gap = 0.2, o = {}) => {
  const bw = (w - gap * (list.length - 1)) / list.length;
  list.forEach((r, i) => {
    const X0 = x + i * (bw + gap);
    D.card(s, X0, y, bw, h);
    D.dot(s, X0 + 0.2, y + 0.2, 0.52, r[2], o.sign ? o.sign[i] : String(i + 1), { fs: 17 });
    D.txt(s, r[0], { x: X0 + 0.85, y: y + 0.2, w: bw - 1.0, h: 0.52, fontSize: o.f1 || 18, bold: true, color: r[2], valign: 'middle' });
    D.txt(s, r[1], { x: X0 + 0.2, y: y + 0.88, w: bw - 0.4, h: h - 1.0, fontSize: o.f2 || 16 });
  });
};
// Picture on the right with caption, one key sentence in a card, and source. Pictures of any shape (H.fig wants flat ones)
H.pic = async (s, file, alt, o = {}) => {
  const end = o.src ? 6.45 : 6.6,
    below = (o.cap ? 0.38 : 0) + (o.key ? (o.kh || 0.72) + 0.08 : 0),
    r = await D.fit(s, file, 5.7, 1.35, 7.03, o.h || end - 1.35 - below, alt);
  let y = r.y + r.h + 0.06;
  if (o.cap) (H.cap(s, o.cap, 5.7, y, 7.03, 0.3), (y += 0.36));
  if (o.key) {
    D.card(s, 5.7, y, 7.03, end - y);
    D.txt(s, o.key, { x: 5.92, y, w: 6.6, h: end - y, fontSize: o.fs || 18, valign: 'middle' });
  }
  if (o.src) H.src(s, o.src, 5.7, 6.55, 7.03);
};
(async () => {
  await require('./E2_slides_1_people_and_motion.js')(H, { N, C, M });
  await require('./E2_slides_2_talking_steering_touching.js')(H, { N, C, M });
  await require('./E2_slides_3_study_and_end.js')(H, { N, C, M });
  await require('./E2_slides_4_go_deeper.js')(H, { N, C, M });
  await D.save(path.join(__dirname, '../decks/E2_Who_Goes_First.pptx'));
  console.log('saved');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
