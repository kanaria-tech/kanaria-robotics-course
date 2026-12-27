// Lecture E4 "Does it all fit together?", one deck.   node E4/E4_deck.js   ->  decks/E4_Does_It_All_Fit_Together.pptx
// Order: opening, E4.1 to E4.6, exercise, wrap-up, Go deeper (E4.G1 to E4.G10). One file for each part, see the list at the end.
// Numbers: E4/E4_numbers.py (writes E4_chart_data.json) and E4_webots_results.txt. Pictures: see README.md in this folder.
const fs = require('fs'),
  path = require('path');
const NAME = 'Does it all fit together?';
const H = require('../lib/head.js')('E4', NAME, 0, 'E4_title_picture.jpg');
const { D, pres, X, HX, W } = H;
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'E4_chart_data.json'), 'utf8'));

// helpers that all parts of this deck use
const L = { NAME, AMB: 'B9770E' }; // AMB: darker amber for text
L.bar = (s, labels, values, x, y, w, h, o) =>
  s.addChart(pres.charts.BAR, [{ name: o.title, labels, values }], {
    x,
    y,
    w,
    h,
    barDir: o.col ? 'col' : 'bar',
    chartColors: o.colors,
    ...D.chartFonts,
    catAxisLabelFontSize: 14,
    valAxisHidden: true,
    catAxisOrientation: o.col ? 'minMax' : 'maxMin',
    valGridLine: { style: 'none' },
    valAxisMinVal: 0,
    valAxisMaxVal: o.max,
    showValue: o.values !== false,
    dataLabelFontSize: 14,
    dataLabelFormatCode: o.fmt,
    dataLabelPosition: 'outEnd',
    showLegend: false,
    showTitle: true,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    showCatAxisTitle: !!o.xt,
    catAxisTitle: o.xt,
    catAxisTitleFontSize: 14,
    catAxisTitleColor: X.G,
    barGapWidthPct: o.gap || 32,
    altText: 'Bar chart: ' + o.title + '. ' + (o.alt || labels.map((l, i) => l + ' ' + values[i]).join(', ')),
    objectName: o.title,
  });
// one key sentence in a card over the whole width
L.key = (s, t, y = 5.85, h = 0.8, fs = 18) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.85, y, w: 11.65, h, fontSize: fs, valign: 'middle' });
};
// the same in the right column
L.keyR = (s, t, y, h, fs = 18) => {
  D.card(s, 5.7, y, 7.03, h);
  D.txt(s, t, { x: 5.95, y, w: 6.55, h, fontSize: fs, valign: 'middle' });
};
// cards in two columns: [letter or number, heading, text, colour]
L.four = (s, list, y0 = 2.45, h = 1.58, step = 1.72) =>
  list.forEach((r, i) => {
    const x = 0.6 + (i % 2) * 6.18,
      y = y0 + Math.floor(i / 2) * step;
    D.card(s, x, y, 5.95, h);
    D.dot(s, x + 0.22, y + (h - 0.75) / 2, 0.75, r[3], r[0], { fs: 25 });
    D.txt(s, r[1], { x: x + 1.2, y: y + 0.17, w: 4.6, h: 0.42, fontSize: 20, bold: true });
    D.txt(s, r[2], { x: x + 1.2, y: y + 0.62, w: 4.6, h: h - 0.68, fontSize: 16.5 });
  });
// three cards side by side: [heading, text, icon, colour]
L.three = async (s, list, y = 2.0, h = 3.6) => {
  for (let i = 0; i < 3; i++) {
    const [head, text, Ic, col] = list[i],
      x = 0.6 + i * 4.11;
    D.card(s, x, y, 3.91, h);
    D.dot(s, x + 0.25, y + 0.25, 0.95, col, '');
    await D.icon(s, Ic, x + 0.47, y + 0.47, 0.51, W, head);
    D.txt(s, head, { x: x + 0.25, y: y + 1.35, w: 3.45, h: 0.42, fontSize: 20, bold: true, color: col === X.P ? L.AMB : col });
    D.txt(s, text, { x: x + 0.25, y: y + 1.82, w: 3.45, h: h - 1.92, fontSize: 16.5, paraSpaceAfter: 6 });
  }
};
// text of a computer, dark on light
L.says = (s, t, x, y, w, h, col, fs = 14) => D.txt(s, t, { x, y, w, h, fontSize: fs, bold: true, color: col, fontFace: 'Courier New', valign: 'middle' });

(async () => {
  for (const f of ['a', 'b', 'c', 'd', 'e']) await require('./E4_deck_slides_' + f + '.js')(H, J, L);
  await D.save(path.join(__dirname, '../decks/E4_Does_It_All_Fit_Together.pptx'));
  console.log('ok');
})();
