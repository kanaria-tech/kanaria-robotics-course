// helpers of C1, part 1: they stand on the helpers that both parts share
module.exports = (H, U0) => {
  const { D, X } = H,
    U = { ...U0 };
  // minutes of the topics, as written on the slides. checkMinutes() compares them with the sum of "(3 min)" in the notes.
  U.MIN = { T1: 87, T2: 38, T3: 48, total: 211 };
  const sum = {},
    make = D.slide;
  let part = '';
  const section = D.section;
  D.section = (t, short) => ((part = short || t), section(t, short));
  D.slide = (l, t, b, notes) => {
    const m = /\((\d+) min\)/.exec(notes || '');
    sum[part] = (sum[part] || 0) + (m ? +m[1] : 0);
    return make(l, t, b, notes);
  };
  U.checkMinutes = () => {
    const all = Object.values(sum).reduce((a, b) => a + b, 0);
    console.log('minutes', JSON.stringify(sum), 'total', all);
    [['C1.1', U.MIN.T1], ['C1.2', U.MIN.T2], ['C1.3', U.MIN.T3]].forEach(([k, v]) => {
      if (Math.abs(sum[k] - v) > 2) throw new Error(`minutes of ${k}: notes ${sum[k]}, slide ${v}`);
    });
    if (Math.abs(all - U.MIN.total) > 5) throw new Error(`minutes in total: notes ${all}, slide ${U.MIN.total}`);
  };
  // terminal: lines that start with "$ " amber, with "! " orange, with "+ " green, others white
  U.shell = (s, src, x, y, w, h, fs = 14) => {
    D.card(s, x, y, w, h, { fill: X.INK, r: 0.06, name: 'Terminal' });
    const L = src.replace(/\s+$/, '').split('\n');
    s.addText(
      L.map((l, i) => {
        const k = l[0],
          t = '!+'.includes(k) && l[1] === ' ';
        return {
          text: (t ? l.slice(2) : l) || ' ',
          options: { fontFace: 'Courier New', fontSize: fs, bold: k === '$', color: k === '$' ? X.P : k === '!' ? 'FF9B7D' : k === '+' ? '7FD8A2' : X.W, breakLine: i < L.length - 1 },
        };
      }),
      { x: x + 0.18, y: y + 0.08, w: w - 0.3, h: h - 0.16, margin: 0, valign: 'middle', isTextBox: true, paraSpaceAfter: 1, objectName: 'Code' },
    );
  };
  // piece of code or command in a line of its own, explained on the right: list = [[code, explanation], ...]
  U.pieces = (s, list, x, y, w, h, gap, c1, o = {}) =>
    list.forEach((r, i) => {
      const Y = y + i * (h + gap);
      D.card(s, x, Y, w, h);
      s.addText(r[0], { x: x + 0.18, y: Y, w: c1 - 0.25, h, fontFace: 'Courier New', bold: true, fontSize: o.f1 || 14, color: r[2] || X.INK, valign: 'middle', margin: 0, isTextBox: true, objectName: 'Code' });
      D.txt(s, r[1], { x: x + c1, y: Y, w: w - c1 - 0.15, h, fontSize: o.f2 || 16, valign: 'middle' });
    });
  // a key sentence in a card
  U.key = (s, t, x, y, w, h, fs = 18) => {
    D.card(s, x, y, w, h);
    D.txt(s, t, { x: x + 0.25, y, w: w - 0.5, h, fontSize: fs, valign: 'middle', paraSpaceAfter: 4 });
  };
  // numbered cards in a grid of three columns: list = [title, text, colour]
  U.cases = (s, list, y0, h, step, o = {}) =>
    list.forEach((r, i) => {
      const x = 0.6 + (i % 3) * 4.12,
        y = y0 + Math.floor(i / 3) * step;
      D.card(s, x, y, 3.89, h);
      D.dot(s, x + 0.2, y + 0.2, 0.55, r[2] || X.DK, String(i + 1), { fs: 18 });
      D.txt(s, r[0], { x: x + 0.9, y: y + 0.12, w: 2.85, h: 0.72, fontSize: 17, bold: true, valign: 'middle' });
      if (r[1]) D.txt(s, r[1], { x: x + 0.25, y: y + 0.95, w: 3.45, h: h - 1.05, fontSize: o.fs || 16 });
    });
  return U;
};
