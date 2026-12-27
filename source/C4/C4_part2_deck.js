// Deck C4_2 "Eyes, lasers and words". Build: node C4/C4_part2_deck.js
const fs = require('fs'),
  path = require('path'),
  NAME = 'Eyes, lasers and words';
const H = require('../lib/head.js')('C4', NAME, 2, 'C4_part2_title_picture.jpg');
const M = JSON.parse(fs.readFileSync(path.join(__dirname, 'C4_part2_measured.json'), 'utf8')); // written by C4_part2_numbers.py
const { D, X, HX } = H;
// like H.fig, but the card with the key sentence is never higher than 1.2 in (the same as in part 1)
H.fig = async (s, file, alt, o = {}) => {
  const m = await require('sharp')(file, { pages: 1 }).metadata(),
    k = Math.min(1, (o.h || 9) / ((7.03 * (m.pageHeight || m.height)) / m.width)),
    h = (k * 7.03 * (m.pageHeight || m.height)) / m.width,
    y = 1.35 + h + 0.12,
    ch = Math.min(1.2, (o.src ? 6.45 : 6.6) - y);
  D.img(s, file, 5.7 + 3.515 * (1 - k), 1.35, 7.03 * k, h, alt);
  if (o.key && ch < 0.4) throw new Error(`picture too high for a key sentence: ${file}`);
  if (o.key) {
    D.card(s, 5.7, y, 7.03, ch);
    D.txt(s, o.key, { x: 5.95, y, w: 6.55, h: ch, fontSize: o.fs || (ch > 1 ? 20 : 18), valign: 'middle' });
  }
  if (o.src) H.src(s, o.src, 5.7, 6.55, 7.03);
};
// Bars with a value at the end. series: list of numbers, or [[name, numbers, colour], ...]
H.bars = (s, labels, series, x, y, w, h, o) => {
  const many = Array.isArray(series[0]);
  s.addChart(H.pres.charts.BAR, many ? series.map((q) => ({ name: q[0], labels, values: q[1] })) : [{ name: o.title, labels, values: series }], {
    x,
    y,
    w,
    h,
    barDir: o.dir || 'bar',
    chartColors: many ? series.map((q) => HX[q[2]]) : o.cols || [o.col || HX.s],
    barGapWidthPct: o.gap ?? 45,
    ...D.chartFonts,
    catAxisLabelFontSize: o.lf || 16,
    catAxisLabelColor: X.INK,
    catAxisOrientation: (o.dir || 'bar') === 'bar' ? 'maxMin' : 'minMax',
    valAxisHidden: true,
    valAxisMinVal: 0,
    valAxisMaxVal: o.hi,
    valGridLine: { style: 'none' },
    showValue: true,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || 'General',
    dataLabelFontSize: o.vf || 17,
    dataLabelFontBold: true,
    showLegend: many,
    legendPos: 'b',
    legendFontSize: 15,
    legendColor: X.INK,
    showTitle: true,
    title: o.title,
    titleFontSize: 16,
    titleColor: X.INK,
    altText: o.alt,
    objectName: o.title,
  });
};
// one sentence in a card over the whole width at the bottom
H.last = (s, t, y = 5.85, h = 0.75) => {
  D.card(s, 0.6, y, 12.13, h);
  D.txt(s, t, { x: 0.9, y, w: 11.5, h, fontSize: 19, valign: 'middle' });
};
// minutes of every section, added up from the notes: H.T['C4.5'], H.T.total (rounded to 5)
{
  const text = ['a', 'b'].map((p) => fs.readFileSync(path.join(__dirname, `C4_part2_deck_slides_${p}.js`), 'utf8')).join('\n');
  H.T = { total: 0 };
  text.split('D.section(').slice(1).forEach((t) => {
    // the quiz slides get their notes (4 min for each set of questions) from lib/head.js
    const name = t.match(/^'([^' ]*)/)[1] || 'x',
      min = [...t.matchAll(/\((\d+) min\)/g)].reduce((m, q) => m + +q[1], 0) + 4 * [...t.matchAll(/^\s+ask: \[$/gm)].length;
    H.T.total += min;
    H.T[name] = 5 * Math.round(min / 5);
  });
  H.T.total = 5 * Math.round(H.T.total / 5);
  console.log('minutes', H.T);
}
(async () => {
  await require('./C4_part2_deck_slides_a.js')(H, M); // opening, C4.5, C4.6
  await require('./C4_part2_deck_slides_b.js')(H, M); // C4.7, C4.8, C4.9, exercise, closing
  await require('./C4_part2_deck_slides_c.js')(H, M); // Go deeper, C4.G11 to C4.G25
  await D.save(path.join(__dirname, '../decks/C4_2_Eyes_Lasers_and_Words.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
