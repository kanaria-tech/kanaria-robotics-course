"use strict";
// The card "Inside the network". It is added to the control panel of the course and uses its colours and its small helpers.
// The program sends its weights about eight times per second. Everything else is calculated here, with the same formulas as in
// kitchen.py (picture_of) and sixteen_pixels.py (Network.guess).
(() => {
  const PIXELS = 16, WIDE = 20, CUP = 80, BOX = 40, ROOM = 10, MIDDLE = 160, UNIT = 100, TABLE = [0.45, 0.42, 0.38];
  const COLOURS = { red: [0.80, 0.15, 0.12], blue: [0.12, 0.25, 0.80], white: [0.92, 0.92, 0.90], black: [0.08, 0.08, 0.09], green: [0.15, 0.60, 0.30] };
  const NAMES = ["red", "green", "blue"];
  let net = null, place = 200, colour = "red", box = false, boxAt = 60, shadow = false, chosen = null;

  // ---------------------------------------------------------------- the same calculation as in the program
  const covered = (left, right) => Array.from({ length: PIXELS }, (_, i) => Math.max(0, Math.min(right, (i + 1) * WIDE) - Math.max(left, i * WIDE)) / WIDE);
  function picture() {
    const cup = covered(place - CUP / 2, place + CUP / 2), side = box ? covered(boxAt - BOX / 2, boxAt + BOX / 2) : Array(PIXELS).fill(0);
    const dark = shadow ? covered(130, 250) : Array(PIXELS).fill(0), numbers = [];
    for (let c = 0; c < 3; c++) for (let i = 0; i < PIXELS; i++) {
      const under = TABLE[c] * (1 - side[i]) + COLOURS.red[c] * side[i];
      numbers.push((under * (1 - cup[i]) + COLOURS[colour][c] * cup[i]) * (1 - 0.5 * dark[i]));
    }
    return numbers;
  }
  const addUp = (w, x) => w.reduce((s, v, i) => s + v * x[i], 0);
  function think(x) {
    if (net.too_large) return { values: Array(net.first.length).fill(NaN), answer: NaN };      // a training that has failed gives no answer
    const values = net.first.length ? net.first.map((w, n) => Math.max(0, addUp(w, x) + net.first_bias[n])) : x;
    return { values, answer: MIDDLE + UNIT * (addUp(net.last, values) + net.last_bias) };
  }
  window.courseInside = { set: v => { ({ place, colour, box, boxAt, shadow } = { place, colour, box, boxAt, shadow, ...v }); paint(); }, picture, answer: () => think(picture()).answer };

  // ---------------------------------------------------------------- the card
  const style = document.createElement("style");
  style.textContent = `
    #inside .cells rect.cell { stroke: var(--line); stroke-width: .6; } #inside .cells rect.cell.on { stroke: var(--ink); stroke-width: 2; }
    #inside svg text { font: 12px system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; fill: var(--soft); }
    #inside svg text.strong { fill: var(--ink); font-weight: 600; } #inside svg { display: block; width: 100%; touch-action: pan-y; }
    #inside .said { font-size: 1.02rem; margin: .5rem 0 .6rem; } #inside h3 { font-size: .92rem; font-weight: 600; margin-top: 1rem; }
    #inside .row { display: flex; flex-wrap: wrap; gap: .5rem .9rem; align-items: center; margin-top: .5rem; }
    #inside .row > label { display: flex; gap: .4rem; align-items: center; cursor: pointer; } #inside .slide-row { display: grid; grid-template-columns: 5.4rem 1fr; gap: .6rem; align-items: center; }
    #inside .key { font-size: .84rem; color: var(--soft); display: flex; flex-wrap: wrap; gap: .1rem 1rem; margin: .1rem 0 .3rem; }
    #inside .key i { display: inline-block; width: 11px; height: 11px; border-radius: 2px; margin-right: .35rem; vertical-align: -1px; }
    #inside .one { min-height: 2.9em; font-size: .88rem; background: var(--field); border-radius: 8px; padding: .4rem .65rem; margin-top: .5rem; }
    #inside pre { overflow: auto; max-height: 15rem; font: .78rem/1.5 ui-monospace, Menlo, Consolas, monospace; background: var(--field); border-radius: 8px; padding: .6rem .8rem; margin: .5rem 0 0; }
    #inside summary { cursor: pointer; font-size: .9rem; margin-top: .8rem; }`;
  document.head.append(style);

  const text = (x, y, words, more = {}) => Object.assign(svg("text", { x, y, ...more }), { textContent: words });
  const paintOf = c => `rgb(${c.map(v => Math.round(255 * Math.min(1, v))).join(" ")})`;
  const mm = v => word(v, 0) + " mm";
  const miss = v => {                                       // at 10 mm the number of digits decides: 10.007 mm is not shown as 10.0 mm
    let digits = 1;
    while (digits < 4 && v !== ROOM && +v.toFixed(digits) === ROOM) digits++;
    return word(v, digits) + " mm";
  };
  let card, scene, said, apart, grid, sum, one, title, table, cells = [], shape = "", slider, sliderBox, boxRow;

  function make() {
    const pick = Object.keys(COLOURS).map(n => el("label", null, el("input", { type: "radio", name: "inside_colour", value: n, checked: n === colour, onchange: () => { colour = n; paint(); } }), n));
    slider = el("input", { type: "range", id: "inside_place", min: 40, max: 280, step: 1, value: place, oninput: () => { place = +slider.value; paint(); } });
    sliderBox = el("input", { type: "range", id: "inside_box_place", min: 20, max: 300, step: 1, value: boxAt, oninput: () => { boxAt = +sliderBox.value; paint(); } });
    boxRow = el("div", { class: "slide-row hidden" }, el("label", { htmlFor: "inside_box_place" }, "Red box"), sliderBox);
    scene = svg("svg", { role: "img", viewBox: "0 0 640 190" });
    grid = el("div", { class: "cells" });
    card = el("section", { id: "inside", "aria-label": "Inside the network" }, el("h2", null, "Inside the network"),
      el("p", { class: "small quiet" }, "Your own test picture, calculated with the newest weights. Drag the cup, also while the program learns. The light is always the same here, and the camera has no noise."),
      scene, said = el("p", { class: "said", role: "status" }), apart = el("p", { class: "small quiet", id: "inside_apart" }),
      el("div", { class: "slide-row" }, el("label", { htmlFor: "inside_place" }, "Cup"), slider), boxRow,
      el("div", { class: "row" }, el("div", { class: "segments", role: "radiogroup", "aria-label": "Colour of the cup" }, pick),
        el("label", null, el("input", { type: "checkbox", id: "inside_box", onchange: e => { box = e.target.checked; boxRow.classList.toggle("hidden", !box); paint(); } }), "red box"),
        el("label", null, el("input", { type: "checkbox", id: "inside_shadow", onchange: e => { shadow = e.target.checked; paint(); } }), "shadow")),
      title = el("h3"), el("div", { class: "key" }, el("span", null, el("i", { style: "background:var(--act)" }), "plus"), el("span", null, el("i", { style: "background:var(--think)" }), "minus"), el("span", null, "stronger colour: larger weight")),
      grid, sum = el("p", { class: "small quiet", style: "margin-top:.4rem" }), one = el("p", { class: "one quiet", role: "status" }, "Point at a square, or click it, to see its number."),
      el("details", { ontoggle: numbers }, el("summary", null, "All weights as numbers"), table = el("pre", { tabIndex: 0, "aria-label": "All weights as numbers" })));
    let hold = false;
    const move = e => { const r = scene.getBoundingClientRect(); place = Math.min(280, Math.max(40, ((e.clientX - r.left) / r.width * 640 - 40) / 560 * 320)); paint(); };
    scene.addEventListener("pointerdown", e => { hold = true; scene.setPointerCapture(e.pointerId); move(e); });
    scene.addEventListener("pointermove", e => { if (hold) move(e); });
    scene.addEventListener("pointerup", () => { hold = false; });
  }
  const X = v => 40 + v / 320 * 560;

  function drawScene(x, answer) {
    const out = [], known = Number.isFinite(answer), hand = known ? Math.min(330, Math.max(-10, answer)) : 160, good = known && Math.abs(answer - place) <= ROOM;
    const colourOfHand = good ? "var(--ok)" : "var(--act)";
    // hand
    const h = X(hand), half = 50 / 320 * 560;
    if (known) out.push(svg("path", { d: `M${h} 4V20M${h - half} 20H${h + half}M${h - half} 20V48M${h + half} 20V48`, fill: "none", stroke: colourOfHand, "stroke-width": 7, "stroke-linecap": "round" }));
    // table, box, shadow, cup
    out.push(svg("rect", { x: 40, y: 84, width: 560, height: 10, rx: 2, fill: paintOf(TABLE) }));
    if (box) out.push(svg("rect", { x: X(boxAt) - 35, y: 58, width: 70, height: 26, rx: 2, fill: paintOf(COLOURS.red), stroke: "var(--edge)" }));
    out.push(svg("path", { d: `M${X(place) - 70} 40H${X(place) + 70}L${X(place) + 62} 84H${X(place) - 62}Z`, fill: paintOf(COLOURS[colour]), stroke: "var(--edge)", "stroke-width": 1.2, "stroke-linejoin": "round" }));
    if (shadow) out.push(svg("rect", { x: X(130), y: 36, width: X(250) - X(130), height: 58, fill: "#000", opacity: .35 }));
    // the sixteen pixels
    for (let i = 0; i < PIXELS; i++) out.push(svg("rect", { x: X(i * WIDE) + 1, y: 108, width: 33, height: 30, rx: 3, fill: paintOf([x[i], x[16 + i], x[32 + i]]), stroke: "var(--line)" }));
    out.push(text(320, 156, "what the camera sees: 16 pixels", { "text-anchor": "middle" }));
    for (const v of [0, 80, 160, 240, 320]) out.push(text(X(v), 178, v + (v === 320 ? " mm" : ""), { "text-anchor": "middle" }), svg("path", { d: `M${X(v)} 160v5`, stroke: "var(--edge)" }));
    out.push(svg("path", { d: `M${X(place)} 98v6`, stroke: "var(--ink)", "stroke-width": 3 }));
    scene.replaceChildren(...out);
    const far = Math.abs(answer - place);
    const words = !known ? "The training has failed: the weights have become too large for the computer. There is no answer." :
      `The cup is at ${mm(place)}, the hand arrives at ${word(answer, 1)} mm. That is ${miss(far)} ` + (good ? "beside the middle: the cup fits between the fingers." :
        `too far to the ${answer > place ? "right" : "left"}: ` + (far < 90 ? "a finger comes down on the cup." : "both fingers come down beside the cup."));
    if (said.textContent !== words) said.textContent = words;
    const other = [place < 60 || place > 260 ? "the cup stands further out (there it is always between 60 and 260 mm)" : "", colour === "green" ? "green is not one of the four colours" : "",
      box && Math.abs(boxAt - place) < 80 ? "the box is closer to the cup (there it is at least 80 mm from middle to middle)" : "", box && shadow ? "a box and a shadow never come together there" : ""].filter(Boolean);
    const note = other.length ? "Different from the pictures of the program: " + other.join("; ") + "." : "";
    if (apart.textContent !== note) apart.textContent = note;
    scene.setAttribute("aria-label", "A table with a cup, a hand and sixteen pixels. " + words);
  }

  function build() {                                       // the squares are made once and only painted again
    cells = [];
    const n = net.first.length, make48 = (parent, x0, y0, w, h, layer, k) => {
      for (let i = 0; i < 48; i++) {
        const r = svg("rect", { class: "cell", x: x0 + (i % 16) * w, y: y0 + Math.floor(i / 16) * h, width: w - 1, height: h - 1, rx: 2 });
        r.addEventListener("pointerenter", () => { chosen = [layer, k, i]; explain(); });
        r.addEventListener("click", () => { chosen = [layer, k, i]; explain(); });
        cells.push([r, layer, k, i]);
        parent.append(r);
      }
    };
    title.textContent = n ? `${n} neurons: 48 weights each, and one weight for the answer` : "48 weights: one for each number of the picture";
    if (!n) {
      const s = svg("svg", { viewBox: "0 0 640 200", role: "img", "aria-label": "The 48 weights as coloured squares. The list below has the numbers" });
      NAMES.forEach((c, i) => s.append(text(34, 21 + i * 28, c, { "text-anchor": "end" })));
      make48(s, 40, 2, 35, 28, "last", 0);
      s.append(text(40, 112, "what each pixel adds to the answer in mm (weight × value × 100, all three colours)"));
      s.append(svg("path", { d: "M40 156H600", stroke: "var(--edge)" }));
      for (let i = 0; i < 16; i++) { const b = svg("rect", { x: 44 + i * 35, width: 27, rx: 2 }); s.append(b); cells.push([b, "bar", 0, i]); }
      grid.replaceChildren(s);
    } else {
      const H = 46, s = svg("svg", { viewBox: `0 0 640 ${n * H + 22}`, role: "img", "aria-label": `The weights of ${n} neurons as coloured squares. The list below has the numbers` });
      s.append(text(75, 13, "weights: red, green, blue"), text(382, 13, "says", { "text-anchor": "end" }), text(452, 13, "× weight", { "text-anchor": "end" }), text(640, 13, "moves the hand by", { "text-anchor": "end" }));
      for (let k = 0; k < n; k++) {
        const y = 20 + k * H;
        s.append(text(0, y + 24, "Neuron " + (k + 1)));
        make48(s, 75, y, 16.500, 13, "first", k);
        const a = text(382, y + 24, "", { "text-anchor": "end", class: "strong" }), b = text(452, y + 24, "", { "text-anchor": "end" }), c = text(640, y + 24, "", { "text-anchor": "end", class: "strong" });
        const bar = svg("rect", { y: y + 13, height: 14, rx: 2 });
        s.append(svg("path", { d: `M525 ${y + 8}v24`, stroke: "var(--edge)" }), bar, a, b, c);
        cells.push([a, "says", k], [b, "weight", k], [c, "moves", k], [bar, "movebar", k]);
      }
      grid.replaceChildren(s);
    }
  }
  function explain() {
    if (!chosen || !net) return;
    if (net.too_large) { one.textContent = "The weights of this training are too large to be shown."; return; }
    const [layer, k, i] = chosen, w = layer === "last" ? net.last[i] : (net.first[k] || [])[i], x = picture()[i];
    if (w === undefined || (layer === "last" && net.first.length)) { chosen = null; one.textContent = "Point at a square, or click it, to see its number."; return; }
    one.replaceChildren(el("strong", null, (layer === "first" ? `Neuron ${k + 1}, ` : "") + `${NAMES[Math.floor(i / 16)]} of pixel ${i % 16 + 1}. `), `Weight ${word(w, 3)} × value ${word(x, 2)} = ${word(w * x, 3)}`,
      layer === "last" ? `. Times ${UNIT} mm: this moves the hand by ${word(UNIT * w * x, 1)} mm.` : ".");
    for (const c of cells) if (c[1] === "first" || c[1] === "last") c[0].classList.toggle("on", c[1] === layer && c[2] === k && c[3] === i);
  }
  function numbers() {
    if (!net || !table.parentNode.open) return;
    const line = w => w.map(v => (v === null || net.too_large ? "–" : v.toFixed(3)).replace("-", "−").padStart(Math.abs(v) < 100 ? 7 : 12)).join("");
    const block = (w, name) => name + "\n" + NAMES.map((c, i) => c.padEnd(6) + line(w.slice(16 * i, 16 * i + 16))).join("\n");
    table.textContent = (net.first.length ? net.first.map((w, k) => block(w, `Neuron ${k + 1}, bias ${word(net.first_bias[k], 3)}`)).join("\n\n") + "\n\nThe answer: one weight for each neuron\n" + line(net.last) : block(net.last, "Pixels 1 to 16")) +
      `\nbias of the answer ${word(net.last_bias, 3)}`;
  }
  const fill = s => { const f = (s.value - s.min) / (s.max - s.min); s.style.setProperty("--at", `calc(${f * 100}% + ${(0.5 - f) * 20}px)`); };
  function paint() {
    if (!net || !card) return;
    const x = picture(), { values, answer } = think(x), n = net.first.length;
    slider.value = place; sliderBox.value = boxAt; fill(slider); fill(sliderBox);
    drawScene(x, answer);
    const all = (n ? net.first.flat() : net.last).filter(Number.isFinite), largest = Math.max(1e-9, ...all.map(Math.abs)), moves = n ? net.last.map((w, k) => UNIT * w * values[k]) : [], most = Math.max(1, ...moves.filter(Number.isFinite).map(Math.abs));
    for (const [r, kind, k, i] of cells) {
      if (net.too_large) {                                   // no colours, bars and numbers for a training that has failed
        if (kind === "first" || kind === "last") r.setAttribute("fill-opacity", 0);
        else if (kind === "bar" || kind === "movebar") { r.setAttribute("width", 0); r.setAttribute("height", 0); }
        else r.textContent = "–";
      } else if (kind === "first" || kind === "last") {
        const w = kind === "first" ? net.first[k][i] : net.last[i];
        r.setAttribute("fill", w >= 0 ? "var(--act)" : "var(--think)"); r.setAttribute("fill-opacity", Math.min(1, Math.abs(w) / largest).toFixed(3));
      } else if (kind === "bar") {
        const v = UNIT * (net.last[i] * x[i] + net.last[16 + i] * x[16 + i] + net.last[32 + i] * x[32 + i]), h = Math.min(38, Math.abs(v) * .8);
        r.setAttribute("y", v >= 0 ? 156 - h : 156); r.setAttribute("height", h); r.setAttribute("width", 27); r.setAttribute("fill", v >= 0 ? "var(--act)" : "var(--think)");
      } else if (kind === "says") r.textContent = word(values[k], 2);
      else if (kind === "weight") r.textContent = "× " + word(net.last[k], 2);
      else if (kind === "moves") r.textContent = mm(moves[k]);
      else { const v = moves[k] / most * 48; r.setAttribute("x", v >= 0 ? 525 : 525 + v); r.setAttribute("width", Math.abs(v)); r.setAttribute("height", 14); r.setAttribute("fill", v >= 0 ? "var(--act)" : "var(--think)"); }
    }
    const bias = UNIT * net.last_bias;
    let words = Number.isFinite(answer) ? `Middle of the table ${mm(MIDDLE)}, bias ${mm(bias)}, ${n ? `${n} neurons` : "16 pixels"} together ${mm(answer - MIDDLE - bias)}. The sum is ${mm(answer)}.` : "";
    if (words && !n) {                                       // in the order of the lecture
      const change = [0, 1, 2].map(c => UNIT * x.slice(16 * c, 16 * c + 16).reduce((s, v, i) => s + net.last[16 * c + i] * (v - TABLE[c]), 0));
      words += ` The same sum in another order: the empty table gives ${mm(answer - change[0] - change[1] - change[2])}. What stands on it adds ${mm(change[0])} in red, ${mm(change[1])} in green and ${mm(change[2])} in blue.`;
    }
    sum.textContent = words;
    explain();
  }

  // ---------------------------------------------------------------- news from the program, and a place on the page
  const before = receive;
  receive = message => {
    if (message.t === "inside") {
      net = message;
      const now = `${net.first.length}`;
      if (!card) make();
      if (!card.isConnected) put();
      if (shape !== now) { shape = now; build(); }
      paint(); numbers();
      return;
    }
    before(message);
    if (card && !card.isConnected) put();
  };
  function put() { const place = $("now"); if (place) place.after(card); }
  wide.addEventListener("change", () => setTimeout(put, 0));
})();
