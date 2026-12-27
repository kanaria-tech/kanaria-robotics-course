// Shared builder for the Introduction to Robotics series
const P = require('pptxgenjs'),
  path = require('path'),
  sharp = require('sharp'),
  React = require('react'),
  RS = require('react-dom/server');
const { applyTheme } = require('./apply_theme.js');
const THEME = {
  name: 'Robotics course',
  headFontFace: 'Calibri',
  bodyFontFace: 'Calibri',
  colors: {
    dk1: '17212B',
    lt1: 'FFFFFF',
    dk2: '22303C',
    lt2: 'F1F4F6',
    accent1: '0B8A8F',
    accent2: '5B51B8',
    accent3: 'E4572E',
    accent4: 'F2A93B',
    accent5: '5F6E7B',
    accent6: '2E9E5B',
    hlink: '0B6E99',
    folHlink: '5B51B8',
  },
};
const COURSE = require('./course.json'),
  REFS = require('./refs.js');
const R = require('path').join(__dirname, '../'),
  A = R + 'pictures/',
  G = R + 'animations/';
// short name -> full name of a picture, for names that are put together in the code (lib/figure_names.json)
const NAMES = JSON.parse(require('fs').readFileSync(path.join(__dirname, 'figure_names.json'))),
  fullName = (n) => NAMES[n] || n;
module.exports = function (code, name, opt = {}) {
  const pres = new P();
  pres.layout = 'LAYOUT_WIDE';
  pres.theme = { headFontFace: 'Calibri', bodyFontFace: 'Calibri' };
  pres.title = `${code} ${name}`;
  pres.subject = 'Introduction to Robotics';
  pres.author = COURSE.author;
  pres.company = COURSE.school;
  const C = pres.SchemeColor,
    X = { INK: C.text1, W: C.background1, DK: C.text2, LT: C.background2, S: C.accent1, T: C.accent2, A: C.accent3, P: C.accent4, G: C.accent5, OK: C.accent6 };
  const tag = { s: X.S, t: X.T, a: X.A, p: X.P, g: X.G, k: X.OK, x: 'D93B2B', y: '2E9E5B', z: '2E70DB' }; // x, y, z: colours of the axes
  // mini markup: **bold**, [[s|teal bold]], //italic//
  const runs = (s, base = {}) => {
    const o = [];
    const re = /\*\*(.+?)\*\*|\[\[(\w)\|(.+?)\]\]|\/\/(.+?)\/\//g;
    let i = 0,
      m;
    while ((m = re.exec(s))) {
      if (m.index > i) o.push({ text: s.slice(i, m.index), options: { ...base } });
      if (m[1]) o.push({ text: m[1], options: { ...base, bold: true } });
      else if (m[2]) o.push({ text: m[3], options: { ...base, bold: true, color: tag[m[2]] } });
      else o.push({ text: m[4], options: { ...base, italic: true } });
      i = re.lastIndex;
    }
    if (i < s.length) o.push({ text: s.slice(i), options: { ...base } });
    return o;
  };
  const paras = (list, base = {}) => {
    const o = [];
    list.forEach((s, k) => {
      let b = { ...base };
      if (typeof s === 'object') {
        b = { ...b, ...s.o };
        s = s.t;
      }
      if (s.startsWith('- ')) {
        s = s.slice(2);
        b.bullet = { indent: 14 };
      }
      const r = runs(s, b);
      if (k < list.length - 1) r[r.length - 1].options.breakLine = true;
      o.push(...r);
    });
    return o;
  };
  // two small lines at the bottom of every slide: course and lecture, then author, school and email
  const foot = (dark) => {
    const line = (text, y, fontSize) => ({
      text: { text, options: { x: dark ? 0.75 : 0.6, y, w: 7.1, h: 0.19, fontSize, color: dark ? 'A9B5BF' : X.G, margin: 0, align: 'left', valign: 'middle', isTextBox: true } },
    });
    return [
      line(`${COURSE.course}   ·   ${code}  ${name}`, 6.99, 10),
      line(`${COURSE.author}   ·   ${COURSE.school}   ·   ${COURSE.footerEmail}`, 7.19, 9),
    ];
  };
  const num = { x: 12.13, y: 7.02, w: 0.6, h: 0.3, fontSize: 11, color: X.G, align: 'right', valign: 'middle', margin: 0 },
    numDark = { ...num, color: 'A9B5BF' };
  const ttl = {
    placeholder: {
      options: {
        name: 'title',
        type: 'title',
        x: 0.6,
        y: 0.36,
        w: 12.13,
        h: 0.72,
        fontSize: 30,
        bold: true,
        color: X.INK,
        align: 'left',
        valign: 'middle',
        margin: 0,
      },
      text: '',
    },
  };
  const bod = (x, y, w, h, fs = 16) => ({
    placeholder: {
      options: { name: 'body', type: 'body', x, y, w, h, fontSize: fs, color: X.INK, align: 'left', valign: 'top', margin: 0, paraSpaceAfter: 8 },
      text: '',
    },
  });
  pres.defineSlideMaster({
    title: 'Opening',
    background: { path: A + (opt.hero || 'A1_title_picture.jpg') },
    objects: [
      {
        placeholder: {
          options: {
            name: 'title',
            type: 'title',
            x: 0.75,
            y: 1.8,
            w: 5.6,
            h: 1.85,
            fontSize: 54,
            bold: true,
            color: X.W,
            align: 'left',
            valign: 'bottom',
            margin: 0,
          },
          text: '',
        },
      },
      {
        placeholder: {
          options: {
            name: 'body',
            type: 'body',
            x: 0.75,
            y: 3.85,
            w: 5.2,
            h: 1.7,
            fontSize: 20,
            color: X.W,
            align: 'left',
            valign: 'top',
            margin: 0,
            paraSpaceAfter: 6,
          },
          text: '',
        },
      },
      {
        text: {
          text: COURSE.author,
          options: { x: 0.75, y: 5.35, w: 6.2, h: 0.36, fontSize: 18, bold: true, color: X.W, margin: 0, align: 'left', valign: 'middle', isTextBox: true },
        },
      },
      ...[COURSE.school, COURSE.emails.join('   ·   '), `doi.org/${COURSE.doi}   ·   ${COURSE.licence}`].map((text, i) => ({
        text: { text, options: { x: 0.75, y: 5.74 + i * 0.29, w: 6.2, h: 0.28, fontSize: 13, color: i === 2 ? 'C9D2DA' : X.W, margin: 0, align: 'left', valign: 'middle', isTextBox: true } },
      })),
    ],
  });
  pres.defineSlideMaster({
    title: 'Topic opener',
    background: { color: X.DK },
    objects: [
      {
        placeholder: {
          options: {
            name: 'title',
            type: 'title',
            x: 0.75,
            y: 2.35,
            w: 6.3,
            h: 1.6,
            fontSize: 40,
            bold: true,
            color: X.W,
            align: 'left',
            valign: 'top',
            margin: 0,
          },
          text: '',
        },
      },
      {
        placeholder: {
          options: {
            name: 'body',
            type: 'body',
            x: 0.75,
            y: 4.15,
            w: 5.9,
            h: 2.2,
            fontSize: 18,
            color: X.W,
            align: 'left',
            valign: 'top',
            margin: 0,
            paraSpaceAfter: 8,
          },
          text: '',
        },
      },
      ...foot(true),
    ],
    slideNumber: numDark,
  });
  pres.defineSlideMaster({
    title: 'Topic opener short',
    background: { color: X.DK },
    objects: [
      {
        placeholder: {
          options: {
            name: 'title',
            type: 'title',
            x: 0.75,
            y: 2.35,
            w: 6.3,
            h: 0.85,
            fontSize: 40,
            bold: true,
            color: X.W,
            align: 'left',
            valign: 'top',
            margin: 0,
          },
          text: '',
        },
      },
      {
        placeholder: {
          options: {
            name: 'body',
            type: 'body',
            x: 0.75,
            y: 3.4,
            w: 5.9,
            h: 2.2,
            fontSize: 18,
            color: X.W,
            align: 'left',
            valign: 'top',
            margin: 0,
            paraSpaceAfter: 8,
          },
          text: '',
        },
      },
      ...foot(true),
    ],
    slideNumber: numDark,
  });
  pres.defineSlideMaster({ title: 'Title only', background: { color: X.W }, objects: [ttl, ...foot()], slideNumber: num });
  pres.defineSlideMaster({ title: 'Text left', background: { color: X.W }, objects: [ttl, bod(0.6, 1.35, 4.75, 5.4), ...foot()], slideNumber: num });
  pres.defineSlideMaster({ title: 'Text left wide', background: { color: X.W }, objects: [ttl, bod(0.6, 1.35, 6.1, 5.4), ...foot()], slideNumber: num });
  pres.defineSlideMaster({ title: 'Text right', background: { color: X.W }, objects: [ttl, bod(7.95, 1.35, 4.78, 5.4), ...foot()], slideNumber: num });
  pres.defineSlideMaster({ title: 'Text top', background: { color: X.W }, objects: [ttl, bod(0.6, 1.22, 12.13, 1.1), ...foot()], slideNumber: num });
  let sec = null,
    topic = '';
  const D = { fullName, pres, X, C, THEME, runs, paras, A, G };
  D.section = (t, short) => {
    sec = t;
    topic = short || '';
    pres.addSection({ title: t });
  };
  let count = 0;
  const anchors = {}, // 'A2.G3' -> number of its first slide
    callers = {}; // 'A2.G3' -> number of the first main slide that points to it
  D.slide = (layout, title, body, notes) => {
    if (layout === 'Opening' && Array.isArray(body)) body = body.filter((l) => l !== COURSE.school);
    const s = pres.addSlide({ masterName: layout, sectionTitle: sec });
    s.no = ++count;
    s.addText(title, { placeholder: 'title' });
    if (body) s.addText(Array.isArray(body) ? paras(body) : body, { placeholder: 'body' });
    if (topic && !layout.startsWith('Topic opener') && layout !== 'Opening')
      s.addText(topic, {
        x: 11.2,
        y: 7.02,
        w: 0.85,
        h: 0.3,
        fontSize: 11,
        bold: true,
        color: X.G,
        align: 'right',
        valign: 'middle',
        margin: 0,
        isTextBox: true,
        objectName: 'Topic number',
      });
    if (notes) s.addNotes(notes);
    return s;
  };
  const chip = (s, text, target, dark) =>
    s.addText(text, {
      shape: pres.ShapeType.roundRect,
      rectRadius: 0.08,
      x: 7.8,
      y: 7.0,
      w: 3.3,
      h: 0.34,
      fontSize: 11,
      bold: true,
      color: dark ? X.W : X.T,
      fill: { color: dark ? X.T : X.W },
      line: { color: X.T, width: 1 },
      align: 'center',
      valign: 'middle',
      margin: 2,
      objectName: 'goto:' + target,
    });
  // On a main slide: a chip at the bottom that jumps to the Go deeper item, e.g. D.deeper(s, 'A2.G3', 'Screw axes')
  D.deeper = (s, id, short) => {
    if (short && short.length > 27) throw new Error(`label too long for the chip (27 characters at most): ${short}`);
    callers[id] ??= s.no;
    chip(s, `Go deeper  ▸  ${id}${short ? '  ' + short : ''}`, id);
  };
  // The dark slide that opens the Go deeper part. list: [['A2.G1', 'title', 'one line: what is in it'], ...]
  D.deepOpener = (list, notes) => {
    D.section('Go deeper', 'Go deeper');
    const s = D.slide('Topic opener short', 'Go deeper', null, notes);
    s.addText('For readers who want the details. The main slides do not depend on this part. Click a line to jump to it.', {
      x: 0.75, y: 3.4, w: 4.2, h: 1.6, fontSize: 18, color: X.W, margin: 0, valign: 'top', isTextBox: true,
    });
    const step = Math.min(0.78, 6.0 / list.length);
    list.forEach((r, i) =>
      s.addText(
        [
          { text: r[0] + '   ', options: { bold: true, color: X.P, fontSize: 15 } },
          { text: r[1], options: { bold: true, color: X.W, fontSize: 15, breakLine: !!r[2] } },
          ...(r[2] ? [{ text: r[2], options: { color: 'C9D2DA', fontSize: 12.5 } }] : []),
        ],
        { x: 5.5, y: Math.max(0.5, (6.9 - list.length * step) / 2) + i * step, w: 7.2, h: step - 0.06, margin: 0, valign: 'middle', isTextBox: true, objectName: 'goto:' + r[0] },
      ),
    );
    return s;
  };
  // One Go deeper slide. The first slide with an id is the target of all links to it.
  D.deep = (id, layout, title, body, notes) => {
    topic = id;
    const s = D.slide(layout, title, body, notes);
    anchors[id] ??= s.no;
    s.addShape(pres.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 0.12, fill: { color: X.T }, line: { type: 'none' }, objectName: 'Go deeper band' });
    s.addText(`GO DEEPER   ${id}`, { x: 0.6, y: 0.18, w: 6, h: 0.22, fontSize: 11, bold: true, color: X.T, margin: 0, valign: 'middle', isTextBox: true, objectName: 'Go deeper label' });
    if (callers[id]) chip(s, `◂  Back to slide ${callers[id]}`, 'slide:' + callers[id], true);
    return s;
  };
  // The course map: a slide "Where today sits in the course" with the lecture of today marked. Data: lib/course_map.json
  D.courseMap = (current, notes, title = 'Where today sits in the course') => {
    const s = D.slide('Title only', title, null, notes);
    const map = Object.entries(require('./course_map.json'));
    // The part with the most lectures decides the height of a row, so that the last row stays above the footer
    const step = Math.min(0.545, 4.905 / Math.max(...map.map(([, part]) => Object.keys(part.lectures).length))),
      h = step - 0.065;
    map.forEach(([letter, part], i) => {
      const x = 0.6 + i * 2.455,
        w = 2.31;
      D.dot(s, x, 1.28, 0.48, X.DK, letter, { fs: 19 });
      D.txt(s, part.name, { x: x + 0.58, y: 1.25, w: w - 0.56, h: 0.54, fontSize: 15, bold: true, valign: 'middle' });
      Object.entries(part.lectures).forEach(([id, name], j) => {
        const on = id === current,
          y = 1.92 + j * step;
        D.card(s, x, y, w, h, { fill: on ? X.A : X.LT, r: 0.05, name: 'Lecture ' + id });
        D.txt(s, `**${id}**  ${name}`, { x: x + 0.1, y, w: w - 0.14, h, fontSize: 12, bold: on, color: on ? X.W : X.INK, valign: 'middle' });
      });
    });
    return s;
  };
  // Words of this lecture: [['Frame', 'explanation in one or two plain sentences', 'A2.1'], ...]. Makes as many slides as needed.
  D.terms = (list, notes) => {
    const per = 6;
    for (let p = 0; p * per < list.length; p++) {
      const s = D.slide('Title only', 'Words of this lecture' + (list.length > per ? ` (${p + 1} of ${Math.ceil(list.length / per)})` : ''), null, notes);
      list.slice(p * per, (p + 1) * per).forEach((r, i) => {
        const x = 0.6 + (i % 2) * 6.18,
          y = 1.35 + Math.floor(i / 2) * 1.78;
        D.card(s, x, y, 5.95, 1.62);
        D.txt(s, `**${r[0]}**${r[2] ? '  [[g|' + r[2] + ']]' : ''}`, { x: x + 0.2, y: y + 0.1, w: 5.55, h: 0.34, fontSize: 18, valign: 'middle' });
        D.txt(s, r[1], { x: x + 0.2, y: y + 0.5, w: 5.55, h: 1.05, fontSize: r[1].length > 165 ? 15 : 17 });
      });
    }
  };
  // Short citation for a sentence or a source line: D.cite('zhou2019') -> "Zhou et al. (2019)"
  D.cite = REFS.cite;
  // Slides "Sources", with the acknowledgements at the end of the last one. groups: [{ head: 'Facts and figures', ids: ['zhou2019', ['lynch2017', 'Free PDF. Chapters 3 to 6']] }, { head: 'Robot models', lines: ['...'] }]
  D.sources = (groups, notes) => {
    const items = [];
    groups.forEach((g) => {
      items.push({ t: `**${g.head}**`, n: 1.5, o: { fontSize: 14 } });
      (g.ids || []).forEach((i) => {
        const line = Array.isArray(i) ? REFS.slide(i[0], i[1]) : REFS.slide(i);
        items.push({ t: '- ' + line, n: Math.ceil(line.length / 78) + 0.35 });
      });
      (g.lines || []).forEach((line) => items.push({ t: '- ' + line, n: Math.ceil(line.length / 78) + 0.35 }));
    });
    const cols = [[]];
    let used = 0;
    items.forEach((it, i) => {
      const need = it.n + (it.o && items[i + 1] ? items[i + 1].n : 0); // never a heading alone at the end of a column
      if (used + need > 24) {
        cols.push([]);
        used = 0;
      }
      cols[cols.length - 1].push(it);
      used += it.n;
    });
    for (let c = 0; c < cols.length; c += 2) {
      const pages = Math.ceil(cols.length / 2);
      const s = D.slide('Title only', 'Sources' + (pages > 1 ? ` (${c / 2 + 1} of ${pages})` : ''), null, notes);
      [0, 1].forEach((k) => cols[c + k] && D.txt(s, cols[c + k].map(({ t, o }) => ({ t, o })), { x: 0.6 + k * 6.2, y: 1.25, w: 5.93, h: c + 2 < cols.length ? 5.6 : 5, fontSize: 12, paraSpaceAfter: 4 }));
      if (c + 2 >= cols.length) D.txt(
          s,
          [
            `**Acknowledgements:** ${COURSE.thanks}`,
            `**How to cite:** ${COURSE.author.split(',')[0]}: ${COURSE.course}: Slides, Book and Exercises. ${COURSE.year}. doi.org/${COURSE.doi}. ${COURSE.licence}, if no other licence is named.`,
          ].map((t) => ({ t })),
          { x: 0.6, y: 6.33, w: 12.13, h: 0.55, fontSize: 12, valign: 'bottom', paraSpaceAfter: 2 },
        );
    }
  };
  D.txt = (s, t, o) => {
    const { ls, ...r } = o;
    s.addText(Array.isArray(t) ? paras(t) : runs(t), { margin: 0, isTextBox: true, fontSize: 14, color: X.INK, valign: 'top', align: 'left', ...r });
  };
  D.card = (s, x, y, w, h, o = {}) =>
    s.addShape(pres.ShapeType.roundRect, {
      x,
      y,
      w,
      h,
      rectRadius: o.r ?? 0.08,
      fill: { color: o.fill || X.LT },
      line: o.line ? { color: o.line, width: o.lw || 1 } : { type: 'none' },
      objectName: o.name || 'Card',
    });
  D.dot = (s, x, y, d, col, t, o = {}) =>
    s.addText(t || '', {
      shape: pres.ShapeType.ellipse,
      x,
      y,
      w: d,
      h: d,
      fill: { color: col },
      color: X.W,
      bold: true,
      align: 'center',
      valign: 'middle',
      fontSize: o.fs || 14,
      margin: 0,
      line: o.line ? { color: o.line, width: 2 } : { type: 'none' },
      objectName: o.name || 'Marker',
    });
  D.line = (s, x1, y1, x2, y2, o = {}) =>
    s.addShape(pres.ShapeType.line, {
      x: Math.min(x1, x2),
      y: Math.min(y1, y2),
      w: Math.abs(x2 - x1),
      h: Math.abs(y2 - y1),
      flipH: x2 < x1,
      flipV: y2 < y1,
      line: {
        color: o.color || X.G,
        width: o.w || 1.5,
        dashType: o.dash,
        endArrowType: o.arrow ? 'triangle' : undefined,
        beginArrowType: o.both ? 'triangle' : undefined,
      },
      objectName: 'Connector',
    });
  D.img = (s, f, x, y, w, h, alt) => s.addImage({ path: f, x, y, w, h, altText: alt, objectName: alt.slice(0, 40) });
  // fit an image of known pixel size in a box, centred
  D.fit = async (s, f, x, y, w, h, alt) => {
    const m = await sharp(f, { animated: false }).metadata();
    const r = Math.min(w / m.width, h / m.height),
      W = m.width * r,
      H = m.height * r;
    D.img(s, f, x + (w - W) / 2, y + (h - H) / 2, W, H, alt);
    return { x: x + (w - W) / 2, y: y + (h - H) / 2, w: W, h: H };
  };
  D.icon = async (s, Ic, x, y, d, col, alt) => {
    const svg = RS.renderToStaticMarkup(React.createElement(Ic, { color: '#' + col, size: 320 }));
    const b = await sharp(Buffer.from(svg)).png().toBuffer();
    s.addImage({ data: 'image/png;base64,' + b.toString('base64'), x, y, w: d, h: d, altText: alt || 'icon' });
  };
  D.table = (s, rows, o) => {
    const hd = o.head !== false;
    const T = rows.map((r, i) =>
      r.map((c, j) => {
        const isH = hd && i === 0;
        const cell = typeof c === 'object' ? c : { t: c };
        return {
          text: runs(String(cell.t), {}).map((q) => ({
            text: q.text,
            options: { ...q.options, bold: isH || q.options.bold, color: isH ? X.W : q.options.color || cell.color || X.INK },
          })),
          options: {
            fill: { color: isH ? X.DK : cell.fill || (i % 2 ? X.W : X.LT) },
            bold: isH,
            align: cell.align || (o.align && o.align[j]) || 'left',
            valign: 'middle',
            margin: [0.05, 0.1, 0.05, 0.1],
          },
        };
      }),
    );
    s.addTable(T, {
      x: o.x,
      y: o.y,
      w: o.w,
      colW: o.colW,
      rowH: o.rowH,
      fontSize: o.fs || 14,
      color: X.INK,
      border: { type: 'none' },
      objectName: o.name || 'Table',
    });
  };
  // equation image rendered by lib/eq.py; fs = font size in points; o.w = box to centre in (shrinks if too wide)
  const EQ = () => (D._eq ??= JSON.parse(require('fs').readFileSync(R + 'equations/sizes.json')));
  D.eq = (s, n, x, y, o = {}) => {
    const e = EQ()[n];
    if (!e) throw new Error('no equation ' + n);
    let k = (o.fs || 18) / 10;
    if (o.w && e.w * k > o.w) k = o.w / e.w;
    if (o.h && e.ht * k > o.h) k = o.h / e.ht;
    const w = e.w * k,
      h = e.ht * k;
    const X0 = x + (o.w && o.align !== 'left' ? (o.w - w) / 2 : 0),
      Y0 = y + (o.h ? (o.h - h) / 2 : 0);
    s.addImage({
      path: R + 'equations/' + n + '.png',
      x: X0,
      y: Y0,
      w,
      h,
      altText: 'Equation (LaTeX): ' + e.tex.replace(/\\c[a-z]\{/g, '{').replace(/\s+/g, ' '),
      objectName: 'Equation ' + n,
    });
    return { x: X0, y: Y0, w, h };
  };
  // code panel with light syntax colours
  D.code = (s, src, x, y, w, h, fs = 14) => {
    D.card(s, x, y, w, h, { fill: X.DK, r: 0.06, name: 'Code panel' });
    const L = src.replace(/\s+$/, '').split('\n'),
      o = [];
    L.forEach((l, i) => {
      const m = l.match(/^(.*?)(#.*)?$/);
      const a = [
        [m[1], X.W],
        [m[2], 'c'],
      ].filter((q) => q[0]);
      if (!a.length) a.push([' ', X.W]);
      a.forEach((q, j) =>
        o.push({
          text: q[0],
          options: { fontFace: 'Courier New', fontSize: fs, color: q[1] === 'c' ? X.P : X.W, breakLine: j === a.length - 1 && i < L.length - 1 },
        }),
      );
    });
    s.addText(o, { x: x + 0.22, y: y + 0.12, w: w - 0.4, h: h - 0.24, margin: 0, valign: 'middle', isTextBox: true, objectName: 'Code' });
  };
  D.chartFonts = {
    catAxisLabelFontFace: '+mn-lt',
    valAxisLabelFontFace: '+mn-lt',
    dataLabelFontFace: '+mn-lt',
    titleFontFace: '+mn-lt',
    legendFontFace: '+mn-lt',
    catAxisTitleFontFace: '+mn-lt',
    valAxisTitleFontFace: '+mn-lt',
    catAxisLabelFontSize: 12,
    valAxisLabelFontSize: 12,
    dataLabelFontSize: 12,
    catAxisLabelColor: X.G,
    valAxisLabelColor: X.G,
    dataLabelColor: X.INK,
    valGridLine: { color: 'E3E8EC', size: 0.75 },
    catGridLine: { style: 'none' },
  };
  D.save = async (f) => {
    require('fs').mkdirSync(path.dirname(f), { recursive: true });
    await pres.writeFile({ fileName: f });
    await applyTheme(f, THEME);
    // scatter charts: pptxgenjs hard-codes the x labels next to the zero line and links the number format to the data
    const fs = require('fs'),
      Z = require('module').createRequire(require.resolve('pptxgenjs'))('jszip'),
      z = await Z.loadAsync(fs.readFileSync(f));
    let n = 0;
    // links between slides: shapes named "goto:<id>" or "goto:slide:<n>" become clickable
    for (const k of Object.keys(z.files).filter((k) => /^ppt\/slides\/slide\d+\.xml$/.test(k))) {
      let x = await z.file(k).async('string');
      if (!x.includes('name="goto:')) continue;
      const rk = k.replace('slides/slide', 'slides/_rels/slide') + '.rels';
      let rel = await z.file(rk).async('string'),
        id = 900;
      x = x.replace(/<p:cNvPr id="(\d+)" name="goto:([^"]+)"([^>]*?)(?:\/>|>([\s\S]*?)<\/p:cNvPr>)/g, (_, i, target, rest) => {
        const to = target.startsWith('slide:') ? +target.slice(6) : anchors[target];
        if (!to) throw new Error(`${k}: link to ${target}, but there is no Go deeper slide with this id`);
        rel = rel.replace(
          '</Relationships>',
          `<Relationship Id="rId${++id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slide${to}.xml"/></Relationships>`,
        );
        const label = target.startsWith('slide:') ? 'Back to slide ' + to : 'Go deeper ' + target;
        return `<p:cNvPr id="${i}" name="${label}"${rest}><a:hlinkClick r:id="rId${id}" action="ppaction://hlinksldjump" tooltip="${label}"/></p:cNvPr>`;
      });
      z.file(k, x);
      z.file(rk, rel);
      n++;
    }
    const lost = Object.keys(anchors).filter((a) => !callers[a]);
    if (lost.length) console.log('  note: no main slide points to', lost.join(', '));
    for (const k of Object.keys(z.files).filter((k) => /^ppt\/charts\/chart\d+\.xml$/.test(k))) {
      let x = await z.file(k).async('string');
      if (!x.includes('<c:scatterChart>')) continue;
      const max = +(x.match(/<c:max val="([\d.]+)"/) || [0, 0])[1];
      x = x.replace(/<c:valAx>(?:(?!<\/c:valAx>)[\s\S])*?<c:axPos val="b"\/>[\s\S]*?<\/c:valAx>/, (a) =>
        a
          .replace('<c:tickLblPos val="nextTo"/>', '<c:tickLblPos val="low"/>')
          .replace(/<c:numFmt [^>]*>/, `<c:numFmt formatCode="${max >= 8 ? '0' : '0.0'}" sourceLinked="0"/>`),
      );
      z.file(k, x);
      n++;
    }
    if (n)
      fs.writeFileSync(
        f,
        await (Object.keys(z.files)
          .filter((k) => z.files[k].dir)
          .forEach((k) => delete z.files[k]),
        z).generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }),
      );
  };
  return D;
};
