"use strict";
// The card "The paper". It is added to the control panel of the course and uses its colours and its small helpers.
// The program sends the angles of the arm, the dots, the target, the turned axes and the sentence with the result. The page only draws them.
(() => {
  const WIDE = 660, TALL = 500;                                             // the drawing; 10 units are 1 cm, or fewer if the arm needs more room
  const view = { left: -27, high: 38, k: 10, reach: 30 };                   // the piece of the table that you see: left and upper edge in cm, units for 1 cm, length of the axes
  const X = x => (x - view.left) * view.k, Y = y => (view.high - y) * view.k, rad = a => a * Math.PI / 180;
  const minus = t => String(t).replace("-", "−"), cm = v => minus((Math.round(v * 10) / 10 || 0).toFixed(1)), pair = p => `(${cm(p[0])}, ${cm(p[1])})`;
  let news = null, guess = null, judged = false, large = false, card, paper, said, fields, whole;
  // guess: at = the place on the table, numbers = the same along the axes of the paper, typed = the numbers count, and not the place

  const style = document.createElement("style");
  style.textContent = `
    #paper svg { display: block; width: 100%; cursor: crosshair; border-radius: 8px; background: var(--field); margin-top: .5rem; }
    #paper svg text { font: 13px system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; fill: var(--soft); }
    #paper svg text.strong { font-weight: 700; font-size: 15px; } #paper .said { font-size: 1.02rem; margin: .6rem 0 .5rem; min-height: 3em; }
    #paper .row { display: flex; flex-wrap: wrap; gap: .5rem .8rem; align-items: center; } #paper .row label { display: flex; gap: .4rem; align-items: center; }
    #paper .row input[type=number] { width: 5.2rem; padding: .3rem .5rem; border: 1px solid var(--edge); border-radius: 7px; background: var(--field); }`;
  document.head.append(style);

  const text = (x, y, words, more = {}) => Object.assign(svg("text", { x, y, ...more }), { textContent: words });
  const path = (points, more) => svg("path", { d: "M" + points.map(p => `${X(p[0]).toFixed(1)} ${Y(p[1]).toFixed(1)}`).join("L"), fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round", ...more });
  const dot = (p, r, more) => svg("circle", { cx: X(p[0]).toFixed(1), cy: Y(p[1]).toFixed(1), r, ...more });
  const from = (p, a, l) => [p[0] + l * Math.cos(rad(a)), p[1] + l * Math.sin(rad(a))];
  const cross = (p, size, colour) => svg("path", { d: `M${X(p[0]) - size} ${Y(p[1]) - size}l${2 * size} ${2 * size}M${X(p[0]) - size} ${Y(p[1]) + size}l${2 * size} ${-2 * size}`, stroke: colour, "stroke-width": 3.5, "stroke-linecap": "round" });
  const far = (p, q = [0, 0]) => Math.hypot(p[0] - q[0], p[1] - q[1]);

  // a point on the table, measured along the axes of the paper, and the way back
  const seen = (p, axes = news.axes) => { const c = Math.cos(rad(axes)), s = Math.sin(rad(axes)); return [p[0] * c + p[1] * s, p[1] * c - p[0] * s]; };
  const table = (p, axes = news.axes) => { const c = Math.cos(rad(axes)), s = Math.sin(rad(axes)); return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; };

  function make() {
    paper = svg("svg", { viewBox: `0 0 ${WIDE} ${TALL}`, role: "img" });
    paper.addEventListener("click", e => {
      const r = paper.getBoundingClientRect(), k = WIDE / r.width / view.k;
      click([view.left + (e.clientX - r.left) * k, view.high - (e.clientY - r.top) * k]);
    });
    const field = (id, name) => el("input", { type: "number", id, step: "any", oninput: type, "aria-label": `Your guess for ${name}, in centimetres` });
    fields = [field("guess_x", "x"), field("guess_y", "y")];
    whole = el("input", { type: "checkbox", id: "paper_whole", onchange: paint });
    card = el("section", { id: "paper", "aria-label": "The paper" }, el("h2", null, "The paper"),
      el("p", { class: "small quiet" }, "Click where you expect the pencil to stop, or type the two numbers along the coloured axes. One square is 5 cm. A click is exact to about 1 mm."),
      paper, said = el("p", { class: "said", role: "status" }),
      el("div", { class: "row" }, el("strong", null, "Your guess"), el("label", { htmlFor: "guess_x" }, "x"), fields[0], el("label", { htmlFor: "guess_y" }, "y"), fields[1], "cm",
        el("button", { type: "button", id: "guess_away", onclick: () => { forget(); paint(); } }, "Remove"), el("label", { htmlFor: "paper_whole" }, whole, "Show everything that the arm can reach")));
  }

  // ---------------------------------------------------------------- the guess
  const rounded = p => p.map(v => Math.round(v * 10) / 10 || 0);
  function click(p) {                                       // a place on the table: it stays there when the axes turn
    guess = { at: p, numbers: rounded(seen(p)), typed: false }; judged = false; write(); paint();
  }
  function type() {                                         // numbers along the axes: they stay the same when the axes turn
    const numbers = fields.map(f => f.value.trim() === "" ? NaN : +f.value);
    guess = numbers.every(Number.isFinite) ? { at: table(numbers), numbers, typed: true } : null; judged = false; paint();
  }
  function turned(axes) {                                   // the next run has other axes
    if (!guess) return;
    if (guess.typed) guess.at = table(guess.numbers, axes);
    else { guess.numbers = rounded(seen(guess.at, axes)); write(); }
  }
  const write = () => fields.forEach((f, i) => { f.value = guess ? guess.numbers[i] : ""; });
  function forget() { guess = null; judged = false; write(); }
  window.coursePaper = { mark: p => click(table(p)), click, news: () => news, guess: () => guess, view };

  // ---------------------------------------------------------------- the drawing
  function fit(points) {                                    // the usual piece of the table, or all that the arm can reach
    const inside = p => p[0] > -26 && p[0] < 38 && p[1] > -11 && p[1] < 37;
    if (!points.every(inside)) large = true;
    if (!large && !whole.checked) return Object.assign(view, { left: -27, high: 38, k: 10, reach: 30 });
    const size = 4 + Math.min(150, Math.max(news.links[0] + news.links[1], ...points.map(p => far(p)))), k = TALL / 2 / size;
    Object.assign(view, { left: -WIDE / 2 / k, high: size, k, reach: Math.max(10, Math.floor((size - 5) / 10) * 10) });
  }

  function arc(at, start, angle, radius, colour) {          // the angle as a bow, with its value. Whole turns stand in the text only
    if (Math.abs(angle) < 0.5) return [];
    const turns = Math.trunc(angle / 360), rest = angle - 360 * turns, n = Math.max(2, Math.ceil(Math.abs(rest) / 5)), bow = [];
    for (let i = 0; i <= n; i++) bow.push(from(at, start + rest * i / n, radius));
    const middle = from(at, start + rest / 2, radius + 26 / view.k), whole = Math.abs(turns);
    const words = minus(Math.round(angle)) + "°" + (whole ? ` (${whole} full turn${whole > 1 ? "s" : ""} and ${minus(Math.round(rest))}°)` : "");
    return [path(bow, { stroke: colour, "stroke-width": 3 }), text(X(middle[0]), Y(middle[1]) + 5, words, { "text-anchor": "middle", class: "strong", style: `fill:${colour}` }), path([at, from(at, start, radius + 2)], { stroke: colour, "stroke-width": 1.5, "stroke-dasharray": "2 5" })];
  }

  function lens(arm) {                                      // the cloud of dots, enlarged, in the corner that is farthest from the arm
    const c = news.expected, size = 190, gap = 12, most = Math.max(...news.dots.map(p => Math.max(Math.abs(p[0] - c[0]), Math.abs(p[1] - c[1]))));
    const half = [2, 5, 10, 25, 50].find(h => most <= h) || 100, grid = half <= 5 ? 1 : half <= 25 ? 5 : 10, k = size / 2 / half;
    const corners = [[gap, gap], [WIDE - size - gap, gap], [gap, TALL - size - gap], [WIDE - size - gap, TALL - size - gap]];
    const room = q => Math.min(...arm.map(p => Math.hypot(X(p[0]) - q[0] - size / 2, Y(p[1]) - q[1] - size / 2)));
    const [left, top] = corners.reduce((a, b) => room(b) > room(a) + 1 ? b : a), x = p => left + size / 2 + (p[0] - c[0]) * k, y = p => top + size / 2 - (p[1] - c[1]) * k;
    const mean = [0, 1].map(i => news.dots.reduce((t, p) => t + p[i], 0) / news.dots.length), out = [svg("rect", { x: left, y: top, width: size, height: size, rx: 8, fill: "var(--card)", stroke: "var(--soft)", "stroke-width": 1.5 })];
    for (let i = -Math.floor(half / grid); i <= half / grid; i++) out.push(svg("path", { d: `M${left + size / 2 + i * grid * k} ${top}v${size}M${left} ${top + size / 2 + i * grid * k}h${size}`, stroke: "var(--line)", "stroke-width": 1 }));
    for (const p of news.dots) out.push(svg("circle", { cx: x(p).toFixed(1), cy: y(p).toFixed(1), r: 2.2, fill: "var(--ink)", "fill-opacity": .55 }));
    out.push(svg("circle", { cx: x(c), cy: y(c), r: 7, fill: "none", stroke: "var(--ok)", "stroke-width": 2.5 }), svg("path", { d: `M${x(mean) - 6} ${y(mean)}h12M${x(mean)} ${y(mean) - 6}v12`, stroke: "var(--act)", "stroke-width": 2.5 }));
    out.push(text(left + 8, top + 17, `enlarged: one square is ${grid} cm`), text(left + 8, top + size - 9, "+ mean", { style: "fill:var(--act)", class: "strong" }), text(left + size - 8, top + size - 9, "○ expected", { style: "fill:var(--ok)", class: "strong", "text-anchor": "end" }));
    return out;
  }

  function paint() {
    if (!news || !card) return;
    const out = [], [q1, q2] = news.angles, [l1, l2] = news.links, o = [0, 0], elbow = from(o, q1, l1), pencil = from(elbow, q1 + q2, l2);
    fit([elbow, pencil, ...news.trail, ...news.dots, ...[news.target, news.expected, guess && guess.at].filter(Boolean)]);
    const big = Math.ceil(1.7 * Math.max(-view.left, view.high, view.left + WIDE / view.k) / 5) * 5, off = 16 / view.k, thick = Math.max(7, 1.5 * view.k);
    for (let i = -big; i <= big; i += 5) for (const [p, q] of [[[i, -big], [i, big]], [[-big, i], [big, i]]]) out.push(path([table(p), table(q)], { stroke: "var(--line)", "stroke-width": 1 }));
    out.push(path([o, table([view.reach + 3, 0])], { stroke: "#D93B2B", "stroke-width": 3 }), path([o, table([0, view.reach + 3])], { stroke: "#2E9E5B", "stroke-width": 3 }));
    for (let i = 10; i <= view.reach; i += 10) { const a = table([i, -off]), b = table([-off, i]); out.push(text(X(a[0]), Y(a[1]) + 5, i, { "text-anchor": "middle" }), text(X(b[0]), Y(b[1]) + 5, i, { "text-anchor": "middle" })); }
    const ax = table([view.reach + 5, 0]), ay = table([0, view.reach + 5]);
    out.push(text(X(ax[0]), Y(ax[1]) + 5, "x", { "text-anchor": "middle", class: "strong", style: "fill:#D93B2B" }), text(X(ay[0]), Y(ay[1]) + 5, "y", { "text-anchor": "middle", class: "strong", style: "fill:var(--ok)" }));
    // the steps along the two axes
    const there = news.dots.length ? null : seen(pencil);
    if (there && !news.target) out.push(path([o, table([there[0], 0])], { stroke: "#D93B2B", "stroke-width": 5, "stroke-dasharray": "1 9" }), path([table([there[0], 0]), pencil], { stroke: "#2E9E5B", "stroke-width": 5, "stroke-dasharray": "1 9" }));
    // the arm
    out.push(path([o, elbow], { stroke: "var(--ink)", "stroke-width": thick }), path([elbow, pencil], { stroke: "var(--sense)", "stroke-width": .8 * thick }));
    out.push(...arc(o, 0, q1, 5.5, "var(--think)"), ...arc(elbow, q1, q2, 4.5, "var(--act)"));
    for (const p of [o, elbow]) out.push(dot(p, .6 * thick, { fill: "var(--act)" }), dot(p, .23 * thick, { fill: "var(--card)" }));
    if (news.trail.length > 1) out.push(path(news.trail, { stroke: "var(--act)", "stroke-width": 1.5, "stroke-dasharray": "4 4" }), ...news.trail.map(p => dot(p, 3, { fill: "var(--act)" })));
    for (const p of news.dots) out.push(dot(p, 2.2, { fill: "var(--ink)", "fill-opacity": .55 }));
    if (news.target) out.push(dot(news.target, 11, { fill: "none", stroke: "var(--ok)", "stroke-width": 3 }), dot(news.target, 2.5, { fill: "var(--ok)" }), text(X(news.target[0]) + 16, Y(news.target[1]) - 10, "target", { class: "strong", style: "fill:var(--ok)" }));
    const wrong = news.done && news.expected && !news.dots.length && far(news.expected, pencil) > .01;
    if (wrong) out.push(dot(news.expected, 5, { fill: "none", stroke: "var(--ink)", "stroke-width": 2 }));
    out.push(dot(pencil, news.dots.length ? 4 : 7, { fill: "var(--power)", stroke: "var(--ink)", "stroke-width": 1.5 }));
    if (news.dots.length) out.push(...lens([o, from(o, q1, l1 / 2), elbow, from(elbow, q1 + q2, l2 / 2), pencil]));
    if (guess) out.push(cross(guess.at, 7, "var(--think)"), text(X(guess.at[0]) + 12, Y(guess.at[1]) + 18, "your guess", { class: "strong", style: "fill:var(--think)" }));
    paper.replaceChildren(...out);
    said.textContent = sentence(pencil, wrong);
    paper.setAttribute("aria-label", "The arm on the paper, seen from above. " + said.textContent);
  }

  function sentence(pencil, wrong) {                        // the result comes from the program. Only the guess is measured here
    if (!news.done) return news.target ? "The loop looks for the angles." : "The arm moves.";
    const words = [news.words];
    if (wrong) words.push("The small circle marks the expected point.");
    if (guess && !judged) words.push(`Your guess ${pair(guess.numbers)} is marked. Now press Run.`);
    else if (guess && !news.target && !news.dots.length) { const d = far(guess.at, pencil); words.push(`Your guess ${pair(guess.numbers)} was ${d < 1 ? (10 * d).toFixed(1) + " mm" : d.toFixed(1) + " cm"} from the pencil.`); }
    return words.join(" ");
  }

  // ---------------------------------------------------------------- news from the program, and a place on the page
  const before = receive;
  receive = message => {
    if (message.t !== "paper") { before(message); if (card && !card.isConnected) put(); return; }
    if (!card) make();
    if (!message.done && news && news.done) { large = false; if (judged) forget(); }     // a new run. A guess counts for one run
    if (!news || message.axes !== news.axes) turned(message.axes);
    if (message.done && news && !news.done && guess) judged = true;
    news = message;
    if (!card.isConnected) put();
    const chart = charts[0] && charts[0].box;                                 // the curve is only for the loop
    if (chart) chart.classList.toggle("hidden", !news.target);
    paint();
  };
  function put() { const place = $("now"); if (place) place.before(card); }
  wide.addEventListener("change", () => setTimeout(put, 0));
})();
