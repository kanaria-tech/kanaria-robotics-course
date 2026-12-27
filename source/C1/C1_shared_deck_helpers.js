// helpers of C1: terminal panel, node boxes, arrows with a label
module.exports = (H) => {
  const { D, X, S } = H,
    U = {};
  // terminal: lines that start with "$ " amber, with "! " orange, with "# " grey, with "+ " green, others white
  U.term = (s, src, x, y, w, h, fs = 13) => {
    D.card(s, x, y, w, h, { fill: X.INK, r: 0.06, name: 'Terminal' });
    const L = src.replace(/\s+$/, '').split('\n');
    s.addText(
      L.map((l, i) => {
        const k = l[0],
          t = '!#+'.includes(k) && l[1] === ' ';
        return {
          text: (t ? l.slice(2) : l) || ' ',
          options: {
            fontFace: 'Courier New',
            fontSize: fs,
            bold: k === '$',
            color: k === '$' ? X.P : k === '!' ? 'FF9B7D' : k === '#' ? 'A9B6C0' : k === '+' ? '7FD8A2' : X.W,
            breakLine: i < L.length - 1,
          },
        };
      }),
      { x: x + 0.18, y: y + 0.1, w: w - 0.3, h: h - 0.2, margin: 0, valign: 'middle', isTextBox: true, paraSpaceAfter: 1 },
    );
  };
  // node box
  U.node = (s, t, sub, x, y, w, h, col, o = {}) => H.box(s, t, sub, x, y, w, h, col, { fs: 15, fs2: 12.5, ...o });
  // topic pill
  U.pill = (s, t, x, y, w, col, o = {}) =>
    s.addText(t, {
      shape: S.roundRect,
      rectRadius: 0.16,
      x,
      y,
      w,
      h: o.h || 0.36,
      fill: { color: X.W },
      line: { color: col, width: 1.75 },
      color: col,
      bold: true,
      fontSize: o.fs || 14,
      align: 'center',
      valign: 'middle',
      margin: 0,
      objectName: t,
    });
  U.arr = (s, x1, y1, x2, y2, col, o = {}) => D.line(s, x1, y1, x2, y2, { arrow: true, w: 2.25, color: col, ...o });
  return U;
};
