// helpers for every deck
const fs = require('fs'),
  path = require('path');
const mk = require('./deck.js');
// const H = require('../lib/head.js')('B1', NAME, 1, 'hero_b1.jpg');   part 0 = only one deck
module.exports = (CODE, NAME, part, hero) => {
  const D = mk(CODE, NAME + (part ? '  (part ' + part + ')' : ''), { hero });
  const { pres, X, C, A, G } = D;
  const S = pres.ShapeType,
    H = { D, pres, X, C, A, G, S, md: require('react-icons/md'), fa: require('react-icons/fa6'), tb: require('react-icons/tb'), W: 'FFFFFF' };
  // colours of the axes x, y, z
  Object.assign(H, { RX: 'D93B2B', GY: '2E9E5B', BZ: '2E70DB' });
  // several short citations for a source line: H.cites('zhou2019', 'lynch2017')
  H.cites = (...ids) => ids.map((i) => D.cite(i)).join('; ');
  // A formula in a card, with a short explanation on the right. eq: name of the equation picture
  H.formula = (s, eq, text, x, y, w, h, o = {}) => {
    D.card(s, x, y, w, h);
    D.eq(s, eq, x + 0.15, y, { fs: o.fs || 22, w: (text ? o.split || w * 0.5 : w) - 0.3, h });
    if (text) D.txt(s, text, { x: x + (o.split || w * 0.5) + 0.05, y, w: w - (o.split || w * 0.5) - 0.2, h, fontSize: o.size || 14, valign: 'middle', paraSpaceAfter: 3 });
  };
  // For the layout "Text left": the picture fills the right column (7.03 in wide). Below it: caption, one key sentence in a card, source.
  // await H.fig(s, G + 'name.gif', 'alternative text', { cap: '...', key: 'one **key** sentence', src: '...' })
  H.fig = async (s, file, alt, o = {}) => {
    const m = await require('sharp')(file, { pages: 1 }).metadata(),
      h = (7.03 * (m.pageHeight || m.height)) / m.width;
    D.img(s, file, 5.7, 1.35, 7.03, h, alt);
    let y = 1.35 + h + 0.07;
    if (o.cap) (H.cap(s, o.cap, 5.7, y, 7.03, 0.3), (y += 0.4));
    const end = o.src ? 6.45 : 6.6;
    if (o.key && end - y < 0.45) throw new Error(`picture too high for a key sentence: ${file}`);
    if (o.key) {
      D.card(s, 5.7, y, 7.03, end - y);
      D.txt(s, o.key, { x: 5.95, y, w: 6.55, h: end - y, fontSize: o.fs || 18, valign: 'middle' });
    }
    if (o.src) H.src(s, o.src, 5.7, 6.55, 7.03);
  };
  H.src = (s, t, x = 0.6, y = 6.72, w = 12.1) => D.txt(s, t, { x, y, w, h: 0.24, fontSize: 10.5, color: X.G });
  H.opener = (no, title, lines, time, notes) => {
    const s = D.slide(title.length > 26 ? 'Topic opener' : 'Topic opener short', title, lines, notes);
    D.txt(s, no, { x: 0.75, y: 1.35, w: 4, h: 0.8, fontSize: 44, bold: true, color: X.P });
    D.txt(s, time, { x: 0.75, y: 6.45, w: 5, h: 0.35, fontSize: 14, color: X.LT });
    return s;
  };
  H.cap = (s, t, x, y, w, h = 0.55) => D.txt(s, t, { x, y, w, h, fontSize: 14, color: X.G });
  H.HX = { a: 'E4572E', s: '0B8A8F', t: '5B51B8', p: 'F2A93B', g: '5F6E7B', k: '2E9E5B', i: '17212B' };
  H.lines = (s, labels, series, x, y, w, h, o = {}) => {
    const xs = labels.map(Number);
    s.addChart(pres.charts.SCATTER, [{ name: 'x', values: xs }, ...series.map((q) => ({ name: q[0], values: q[1].slice(0, xs.length) }))], {
      x,
      y,
      w,
      h,
      chartColors: series.map((q) => H.HX[q[2]] || q[2]),
      lineSize: o.dots ? 0 : (o.ls ?? 3),
      lineDataSymbol: o.dots ? 'circle' : 'none',
      lineDataSymbolSize: 5,
      ...D.chartFonts,
      catAxisLabelFontSize: 13,
      valAxisLabelFontSize: 13,
      catAxisMinVal: o.x0 ?? 0,
      catAxisMaxVal: o.x1 ?? xs[xs.length - 1],
      catAxisMajorUnit: o.xu || 0.5,
      catAxisLabelFormatCode: o.xf || '0.0',
      valAxisMinVal: o.lo,
      valAxisMaxVal: o.hi,
      valAxisMajorUnit: o.unit,
      valAxisLabelFormatCode: o.fmt || 'General',
      showLegend: o.bare || o.leg === false ? false : series.length > 1,
      legendPos: 'b',
      legendFontSize: 14,
      legendColor: X.INK,
      showCatAxisTitle: !o.bare,
      catAxisTitle: o.xt || 'Time (s)',
      catAxisTitleFontSize: 13,
      catAxisTitleColor: X.G,
      showTitle: !o.bare,
      title: o.title || o.alt,
      titleFontSize: 15,
      titleColor: X.INK,
      catAxisLabelPos: 'low',
      altText: o.alt || o.title,
      objectName: o.title || o.alt,
    });
  };
  H.big = (s, x, y, w, num, sub, col, h = 1.35) => {
    D.card(s, x, y, w, h);
    D.txt(s, num, { x: x + 0.2, y: y + 0.1, w: w - 0.4, h: 0.65, fontSize: 32, bold: true, color: col, valign: 'middle' });
    D.txt(s, sub, { x: x + 0.2, y: y + 0.76, w: w - 0.4, h: h - 0.82, fontSize: 14, color: X.G });
  };
  H.box = (s, t, sub, x, y, w, h, col, o = {}) =>
    s.addText(
      sub
        ? [
            { text: t, options: { bold: true, fontSize: o.fs || 17, breakLine: true } },
            { text: sub, options: { fontSize: o.fs2 || 13 } },
          ]
        : [{ text: t, options: { bold: true, fontSize: o.fs || 17 } }],
      {
        shape: S.roundRect,
        rectRadius: 0.08,
        x,
        y,
        w,
        h,
        fill: { color: col },
        color: o.color || (col === X.P ? X.INK : X.W),
        align: 'center',
        valign: 'middle',
        margin: 4,
        objectName: t,
      },
    );
  H.rows = (s, list, x, y, w, h, gap, c1, o = {}) =>
    list.forEach((r, i) => {
      const Y = y + i * (h + gap);
      D.card(s, x, Y, w, h);
      D.txt(s, r[0], { x: x + 0.22, y: Y, w: c1 - 0.3, h, fontSize: o.f1 || 17, bold: true, color: r[2] || X.INK, valign: 'middle' });
      D.txt(s, r[1], { x: x + c1, y: Y, w: w - c1 - 0.2, h, fontSize: o.f2 || 15, valign: 'middle' });
    });
  H.roadmap = (s, list, w = 12.13, h = 0.92, step = 1.05, y0 = 1.4) =>
    list.forEach((r, i) => {
      const y = y0 + i * step;
      D.card(s, 0.6, y, w, h);
      D.txt(s, r[0], { x: 0.85, y, w: 1.15, h, fontSize: 24, bold: true, color: r[4], valign: 'middle' });
      D.txt(s, r[1], { x: 2.05, y: y + 0.13, w: w - 3.1, h: 0.36, fontSize: 18, bold: true });
      D.txt(s, r[2], { x: 2.05, y: y + 0.49, w: w - 3.1, h: 0.32, fontSize: 14.5, color: X.G });
      D.txt(s, r[3], { x: w - 0.5, y, w: 0.9, h, fontSize: 14, color: X.G, valign: 'middle', align: 'right' });
    });
  H.takeaway = (s, list, h = 0.95, step = 1.07) =>
    list.forEach((r, i) => {
      const y = 1.35 + i * step;
      D.card(s, 0.6, y, 12.13, h);
      D.txt(s, r[0], { x: 0.88, y, w: 1.2, h, fontSize: 22, bold: true, color: r[2], valign: 'middle' });
      D.txt(s, r[1], { x: 2.15, y, w: 10.35, h, fontSize: 18.5, valign: 'middle' });
    });
  H.check = (s, list) =>
    list.forEach((t, i) => {
      const x = 0.6 + (i % 2) * 6.18,
        y = 1.35 + Math.floor(i / 2) * 1.33;
      D.card(s, x, y, 5.95, 1.2);
      D.dot(s, x + 0.2, y + 0.3, 0.6, X.DK, String(i + 1), { fs: 19 });
      D.txt(s, t, { x: x + 1.0, y, w: 4.75, h: 1.2, fontSize: 16.5, valign: 'middle' });
    });
  // "Check yourself" for readers without a teacher: slides with at most 5 questions each, then one slide with all answers.
  // H.quiz([{ name: 'places and angles', ask: ['...', '...'], notes: '...' }, ...], ['short answer to 1', ...], 'ANSWERS with the way to them')
  H.quiz = (sets, answers, notes) => {
    const total = sets.reduce((n, g) => n + g.ask.length, 0);
    if (answers.length !== total) throw new Error(`quiz: ${total} questions, ${answers.length} answers`);
    let no = 0;
    sets.forEach((g) => {
      const s = D.slide('Title only', 'Check yourself' + (g.name ? ': ' + g.name : ''), null, g.notes || 'CHECK YOURSELF (4 min)\nTwo minutes alone with pencil and paper, then compare with your neighbour. The answers are on a slide after the questions.');
      const step = 5.1 / Math.max(4, g.ask.length);
      g.ask.forEach((t, i) => {
        const y = 1.35 + i * step;
        D.card(s, 0.6, y, 12.13, step - 0.14);
        D.dot(s, 0.85, y + (step - 0.14 - 0.6) / 2, 0.6, X.DK, String(++no), { fs: 19 });
        D.txt(s, t, { x: 1.75, y, w: 10.7, h: step - 0.14, fontSize: 18.5, valign: 'middle' });
      });
    });
    const s = D.slide('Title only', 'Check yourself: the answers', null, notes);
    const step = Math.min(0.9, 5.25 / total);
    answers.forEach((t, i) => {
      const y = 1.3 + i * step;
      D.card(s, 0.6, y, 12.13, step - 0.07);
      D.txt(s, String(i + 1), { x: 0.85, y, w: 0.5, h: step - 0.07, fontSize: 18, bold: true, color: X.T, valign: 'middle' });
      D.txt(s, t, { x: 1.45, y, w: 11.1, h: step - 0.07, fontSize: total > 8 ? 15 : 16.5, valign: 'middle' });
    });
    return s;
  };
  return H;
};
