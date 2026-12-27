// Deck C3_2 "How sure are you?".  node C3/C3_part2_deck.js
// Numbers: C3_part2_numbers.py. Pictures: C3_part2_figures.py, C3_part2_figures_deeper.py and the older C3_part2_*.py. Equations: C3_part2_equations.py
const fs = require('fs'),
  path = require('path'),
  NAME = 'How sure are you?';
const H = require('../lib/head.js')('C3', NAME, 2, 'C3_part2_title_picture.jpg');
const J = JSON.parse(fs.readFileSync(path.join(__dirname, 'C3_part2_numbers.json'), 'utf8'));
const { D, X, HX, pres } = H;

// equation in a card
H.eqc = (s, name, x, y, w, h, fs) => {
  D.card(s, x, y, w, h);
  D.eq(s, 'C3_part2_eq_' + name, x + 0.15, y, { fs, w: w - 0.3, h });
};
// column chart with the values above the columns. o: title, alt, xt (axis title), col, cols (one colour per column), fmt, hi
H.bars = (s, labels, values, x, y, w, h, o) =>
  s.addChart(pres.charts.BAR, [{ name: o.title, labels: labels.map(String), values }], {
    x, y, w, h,
    barDir: o.dir || 'col',
    chartColors: o.cols || [o.col || HX.s],
    barGapWidthPct: o.gap ?? 45,
    ...D.chartFonts,
    catAxisLabelFontSize: o.lf || 15,
    catAxisLabelColor: X.INK,
    valAxisHidden: true,
    valAxisMinVal: 0,
    valAxisMaxVal: o.hi,
    valGridLine: { style: 'none' },
    showValue: o.show !== false,
    dataLabelPosition: 'outEnd',
    dataLabelFormatCode: o.fmt || 'General',
    dataLabelFontSize: 16,
    dataLabelFontBold: true,
    showLegend: false,
    showTitle: true,
    title: o.title,
    titleFontSize: 15,
    titleColor: X.INK,
    showCatAxisTitle: !!o.xt,
    catAxisTitle: o.xt || '',
    catAxisTitleFontSize: 14,
    catAxisTitleColor: X.G,
    altText: o.alt,
    objectName: o.title,
  });

// minutes of each section, added up from the notes: H.T['C3.3'], H.T.total (rounded to 5)
{
  const text = ['a', 'b', 'one_thing'].map((p) => fs.readFileSync(path.join(__dirname, `C3_part2_deck_slides_${p}.js`), 'utf8')).join('\n');
  const five = (m) => 5 * Math.round(m / 5);
  H.T = { total: 0 };
  text.split('D.section(').slice(1).forEach((t) => {
    const name = t.match(/^'([^' ]*)/)[1] || 'x',
      min = [...t.matchAll(/\((\d+) min\)/g)].reduce((m, q) => m + +q[1], 0);
    H.T.total += min;
    H.T[name] = five(min);
  });
  console.log('minutes', H.T);
  H.T.total = five(H.T.total);
}

(async () => {
  for (const part of ['a', 'b', 'c']) await require(`./C3_part2_deck_slides_${part}.js`)(H, J);
  await D.save(path.join(__dirname, '../decks/C3_2_How_Sure_Are_You.pptx'));
  console.log('ok');
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
