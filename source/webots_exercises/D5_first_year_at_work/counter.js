"use strict";
// The card "At the counter". It is added to the control panel of the course and uses its colours and its small helpers.
// The program sends one message at the end of every week (report.py, function send). This file only draws it.
(() => {
  const SIGHT = 320, ROOM = 10, CUP = { red: "rgb(204 38 31)", blue: "rgb(31 64 204)" };
  const narrow = matchMedia("(max-width: 620px)");             // then: three cups in a row, five canteens in a row, a year of half the width
  let news = null, card, cups, said, year, books, exams, places;

  const style = document.createElement("style");
  style.textContent = `
    #counter svg { display: block; width: 100%; } #counter svg text { font: 12px system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; fill: var(--soft); }
    #counter svg text.strong { fill: var(--ink); font-weight: 600; } #counter h3 { font-size: .92rem; font-weight: 600; margin: 1rem 0 .3rem; }
    #counter .said { font-size: 1.02rem; margin: .4rem 0 .5rem; min-height: 1.4em; }
    #counter .key { font-size: .84rem; color: var(--soft); display: flex; flex-wrap: wrap; gap: .1rem 1rem; margin: .1rem 0 .3rem; }
    #counter .key i { display: inline-block; width: 11px; height: 11px; border-radius: 2px; margin-right: .35rem; vertical-align: -1px; }`;
  document.head.append(style);

  const text = (x, y, words, more = {}) => Object.assign(svg("text", { x, y, ...more }), { textContent: words });
  const paintOf = c => `rgb(${c.map(v => Math.round(255 * Math.min(1, Math.max(0, v)))).join(" ")})`;
  const picture = () => svg("svg", { role: "img" });
  const show = (what, box, label, parts) => { what.setAttribute("viewBox", box); what.setAttribute("aria-label", label); what.replaceChildren(...parts); };
  const exact = v => Number.isInteger(v) ? word(v, 0) : word(v, 1);        // 200 cups in an exam: half points count
  const average = list => list.reduce((a, b) => a + b, 0) / list.length;

  function make() {
    card = el("section", { id: "counter", "aria-label": "At the counter" }, el("h2", null, "At the counter"),
      el("p", { class: "small quiet" }, "The first twelve of the 100 cups of this week, seen from the side. Below each cup: the 16 pixels that the network gets."),
      cups = picture(), said = el("p", { class: "said", role: "status" }),
      el("h3", null, "The year"),
      el("div", { class: "key" }, el("span", null, el("i", { style: "background:var(--act)" }), "missed cups"), el("span", null, "! alarm"), el("span", null, "▲ a new version goes to all ten canteens"), el("span", null, "△ only to this one"), el("span", null, "✕ to none")),
      year = picture(),
      el("h3", null, "The newest version, compared with the one before"), exams = picture(),
      el("h3", null, "The notebook: cups from work that it learns from"), books = el("p", { class: "small" }),
      el("h3", null, "Ten canteens"), places = picture(), el("p", { class: "small quiet" }, "How many of 100 dry cups would it grasp? In the nine others every week is like the first day."));
  }

  function drawCups() {
    const out = [], n = narrow.matches ? 3 : 6;
    news.cups.forEach((c, i) => {
      const x0 = 6 + (i % n) * 106, y0 = 90 * Math.floor(i / n), s = 94 / SIGHT, X = v => x0 + Math.min(SIGHT + 6, Math.max(-6, v)) * s;
      const line = c.ok ? "var(--ok)" : "var(--act)", half = (40 + ROOM) * s;
      out.push(svg("path", { d: `M${X(c.hand)} 1v7M${X(c.hand) - half} 8h${2 * half}M${X(c.hand) - half} 8v17M${X(c.hand) + half} 8v17`, fill: "none", stroke: line, "stroke-width": 3.2, "stroke-linecap": "round", transform: `translate(0 ${y0 + 1})` }));
      out.push(svg("path", { d: `M${X(c.place - 40)} ${y0 + 21}H${X(c.place + 40)}L${X(c.place + 34)} ${y0 + 45}H${X(c.place - 34)}Z`, fill: CUP[c.colour], stroke: "var(--edge)" }));
      if (c.wet) out.push(text(X(c.place), y0 + 38, "wet", { "text-anchor": "middle", style: "fill:#fff;font-size:11px;font-weight:600" }));
      out.push(svg("rect", { x: x0, y: y0 + 45, width: 94, height: 4, fill: paintOf([0.45, 0.42, 0.38]) }));
      for (let p = 0; p < 16; p++) out.push(svg("rect", { x: x0 + p * 94 / 16, y: y0 + 53, width: 94 / 16 + .2, height: 9, fill: paintOf([c.picture[p], c.picture[16 + p], c.picture[32 + p]]) }));
      out.push(text(x0 + 47, y0 + 76, c.ok ? "in the hand" : c.beside ? `${word(c.beside, 1)} mm beside` : "wet, slipped", { "text-anchor": "middle", ...(c.ok ? {} : { class: "strong" }) }));
    });
    show(cups, `0 0 ${n * 106 + 4} ${90 * 12 / n - 2}`, "Twelve cups of this week. In the hand: " + news.cups.filter(c => c.ok).length, out);
  }

  function drawYear() {
    const out = [], wide = narrow.matches ? 326 : 640, w = (wide - 40) / 40, Y = v => 88 - v * .7, X = week => 34 + (week - 1) * w, gap = w / 5;
    for (const v of [0, 50, 100]) out.push(svg("path", { d: `M34 ${Y(v)}H${wide - 6}`, stroke: "var(--line)" }), text(28, Y(v) + 4, v, { "text-anchor": "end" }));
    news.missed.forEach((v, i) => out.push(svg("rect", { x: X(i + 1) + gap / 2, y: Y(v), width: w - gap, height: 88 - Y(v), rx: Math.min(1.5, w / 8), fill: "var(--act)" })));
    for (const week of news.alarms) out.push(text(X(week) + w / 2, Math.max(10, Y(news.missed[week - 1]) - 4), "!", { "text-anchor": "middle", class: "strong", style: "font-size:14px;font-weight:700" }));
    for (const v of news.versions) out.push(text(X(v.week) + w / 2, 102, v.there ? "▲" : v.here ? "△" : "✕", { "text-anchor": "middle", style: `fill:var(--${v.here ? "think" : "act"});font-size:${Math.min(12, w * 1.15)}px` }));
    for (const week of [1, 10, 20, 30, 40]) out.push(text(X(week) + w / 2, 116, (week === 1 ? "week " : "") + week, { "text-anchor": week === 1 ? "start" : "middle" }));
    show(year, `0 0 ${wide} 118`, `Missed cups in every week so far: ${news.missed.join(", ")}. Alarms in week ${news.alarms.join(", ") || "none"}.`, out);
  }

  function drawExams() {
    const v = news.versions[news.versions.length - 1], out = [], small = narrow.matches, wide = small ? 326 : 640, x0 = small ? 0 : 150, long = small ? 1.9 : 2.6;
    if (!v) return show(exams, `0 0 ${wide} 26`, "It has not learned again yet.", [text(0, 18, "It has not learned again yet.")]);
    let y = 0;
    const row = (name, pair, needed, words) => {
      out.push(text(0, y + (small ? 12 : 17), name));
      if (small) y += 18;
      if (pair) {
        pair.forEach((p, i) => out.push(svg("rect", { x: x0, y: y + 1 + i * 13, width: Math.max(1, p * long), height: 11, rx: 2, fill: i ? "var(--think)" : "var(--edge)" }),
          text(x0 + 6 + Math.max(p, needed || 0) * long, y + 11 + i * 13, `${i ? "new" : "old"} version ${exact(p)}`, i ? { class: "strong" } : {})));
        if (needed) out.push(svg("path", { d: `M${x0 + needed * long} ${y - 2}v31`, stroke: "var(--ink)", "stroke-width": 2, "stroke-dasharray": "3 2" }));
        y += 26;
      }
      if (words) out.push(text(x0, y + 14, words));
      y += words ? 26 : 8;
    };
    const day = v.old[1] >= v.needed, today = v.today && v.today[1] > v.today[0];
    row("Cups of the first day", v.old, v.needed, v.needed === null ? "" : `Exam 2, needed: ${exact(v.needed)} (first day minus 2). ` + (day ? "Passed." : "Not passed."));
    row("50 cups of this week", v.today, null, v.today ? "Exam 1, needed: more than the old version. " + (today ? "Passed." : "Not passed.") : "Not tested: the two exams are off.");
    const words = `Week ${v.week}: ` + (v.there ? "the new version goes to all ten canteens." : v.here ? "the new version works only here." : "the new version goes nowhere.");
    out.push(text(0, y + 12, words, { class: "strong" }));
    show(exams, `0 0 ${wide} ${y + 18}`, `${words} Of 100 cups of the first day the old version grasps ${exact(v.old[0])}, the new one ${exact(v.old[1])}` + (v.needed === null ? "." : `, needed ${exact(v.needed)}.`)
      + (v.today ? ` Of 100 cups of this week: old version ${exact(v.today[0])}, new version ${exact(v.today[1])}.` : ""), out);
  }

  function drawPlaces() {
    const out = [], n = narrow.matches ? 5 : 10;
    [news.here, ...news.others].forEach((v, i) => {
      const x = 6 + (i % n) * 63.5, y = 72 * Math.floor(i / n);
      out.push(svg("path", { d: `M${x} ${y + 18}L${x + 26} ${y + 4}L${x + 52} ${y + 18}V${y + 52}H${x}Z`, fill: "var(--field)", stroke: i ? "var(--edge)" : "var(--ink)", "stroke-width": i ? 1 : 2, "stroke-linejoin": "round" }),
        svg("rect", { x: x + 3, y: y + 49 - v * .28, width: 46, height: v * .28, fill: v >= 90 ? "var(--ok)" : "var(--act)", opacity: .45 }), text(x + 26, y + 41, word(v, 0), { "text-anchor": "middle", class: "strong" }));
      if (!i) out.push(text(x + 26, y + 68, "here", { "text-anchor": "middle", class: "strong" }));
    });
    const mean = `average of the nine others: ${word(average(news.others), 1)}`;
    out.push(text(n === 5 ? 6 : 355, n === 5 ? 140 : 68, mean, { "text-anchor": n === 5 ? "start" : "middle", class: "strong" }));
    show(places, `0 0 ${n * 63.5 + 4} ${n === 5 ? 146 : 74}`, `Here the robot would grasp ${word(news.here, 0)} of 100 cups. In the nine other canteens: ${news.others.map(v => word(v, 0)).join(", ")}, ${mean}.`, out);
  }

  function paint() {
    drawCups(); drawYear(); drawExams(); drawPlaces();
    if (said.textContent !== news.words) said.textContent = news.words;
    const m = news.notebook, work = ` A person has measured ${news.measured} cups in this year, about ${word(news.measured / 4, 0)} minutes of work.`;
    books.textContent = m.red + m.blue ? `${m.red} red and ${m.blue} blue cups are in it now. It has room for 160, then the oldest go.` + work : "Empty.";
  }

  // ---------------------------------------------------------------- news from the program, and a place on the page
  const before = receive;
  receive = message => {
    if (message.t === "counter") {
      news = message;
      if (!card) make();
      if (!card.isConnected) put();
      paint();
      return;
    }
    before(message);
    if (card && !card.isConnected) put();
  };
  function put() { const place = $("now"); if (place) place.after(card); }
  wide.addEventListener("change", () => setTimeout(put, 0));
  narrow.addEventListener("change", () => { if (news) paint(); });
})();
