// Small helpers that only the E5 deck uses. H: lib/head.js
module.exports = (H) => {
  const { D, X } = H;
  const AMB = 'B9770E'; // darker amber for text
  // one key sentence in a card over the whole width
  const key = (s, t, y = 5.85, h = 0.8, fs = 18, x = 0.6, w = 12.13) => {
    D.card(s, x, y, w, h);
    D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: fs, valign: 'middle' });
  };
  // cards with a round icon: list [[title, text, Icon, colour], ...]
  const cards = async (s, list, x0, y0, w, h, gx, gy, cols, o = {}) => {
    for (let i = 0; i < list.length; i++) {
      const r = list[i],
        x = x0 + (i % cols) * (w + gx),
        y = y0 + Math.floor(i / cols) * (h + gy);
      D.card(s, x, y, w, h);
      D.dot(s, x + 0.2, y + 0.2, 0.62, r[3], '');
      await D.icon(s, r[2], x + 0.33, y + 0.33, 0.36, 'FFFFFF', r[0]);
      D.txt(s, r[0], { x: x + 0.98, y: y + 0.2, w: w - 1.15, h: 0.62, fontSize: o.f1 || 18.5, bold: true, valign: 'middle' });
      D.txt(s, r[1], { x: x + 0.22, y: y + 0.95, w: w - 0.42, h: h - 1.0, fontSize: o.f2 || 16 });
    }
  };
  // rows with a number in a circle: list [[no, title, text, colour], ...]
  const steps = (s, list, x, y, w, h, gap, c1, o = {}) =>
    list.forEach((r, i) => {
      const Y = y + i * (h + gap),
        d = Math.min(0.62, h - 0.14);
      D.card(s, x, Y, w, h);
      D.dot(s, x + 0.18, Y + (h - d) / 2, d, r[3], r[0], { fs: o.fd || 19 });
      D.txt(s, r[1], { x: x + 1.0, y: Y, w: c1 - 1.05, h, fontSize: o.f1 || 18, bold: true, valign: 'middle' });
      D.txt(s, r[2], { x: x + c1, y: Y, w: w - c1 - 0.2, h, fontSize: o.f2 || 16, valign: 'middle' });
    });
  // column or bar chart of PowerPoint
  const bar = (s, labels, values, x, y, w, h, title, cols, o = {}) =>
    s.addChart(H.pres.charts.BAR, [{ name: o.name || title, labels, values }], {
      x, y, w, h, barDir: o.dir || 'bar', chartColors: cols, ...D.chartFonts, catAxisLabelFontSize: o.cf || 14, valAxisHidden: true,
      catAxisOrientation: (o.dir || 'bar') === 'bar' ? 'maxMin' : 'minMax', valGridLine: { style: 'none' }, valAxisMinVal: o.lo ?? 0, valAxisMaxVal: o.hi,
      showValue: true, dataLabelFontSize: o.df || 14, dataLabelFormatCode: o.fmt || '#,##0', showLegend: false,
      showCatAxisTitle: !!o.xt, catAxisTitle: o.xt, catAxisTitleFontSize: 14, catAxisTitleColor: X.G,
      showTitle: true, title, titleFontSize: 15, titleColor: X.INK, barGapWidthPct: o.gap || 45, altText: o.alt || title, objectName: title,
    });
  // first line of a Go deeper item
  const get = (s, t) => D.txt(s, '//' + t + '//', { x: 0.6, y: 1.2, w: 12.1, h: 0.4, fontSize: 16, color: X.G });
  return { AMB, key, cards, steps, bar, get };
};
