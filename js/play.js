// "Find the place" (#play): five events, one after the other. The reader marks on the map where each took place, and is
// then shown the place, how far off the mark was, and the event's own text. index.html loads this when it is first
// opened and hands over what the map can do (h). The events asked for are the "clues" of regions/<id>/play/<lang>.json,
// in order of time, each with [a sentence that helps to work out the place without naming it, the part of today's world
// it lies in], and a map year where the latest map before the event is out of date. To go by, the map names today's
// provinces and countries as well: "areas" there, and where they stand in play/areas.json, { "views": parts of the
// map, of which a question opens with the first that has its place well inside, "areas": { key: [lon, lat, degrees of
// latitude by which the name may move aside] } }.
const ROUND = 5, KEY = "chronica.play";
const NEAR = [40, 100, 200]; // km: spot on, close, not far; the coordinates themselves are good to some ten km
const EARTH = 6371; // km
const ASIDE = [[0, 0]].concat(...[.35, .7, 1].map(d => [0, 4, 2, 6, 1, 3, 5, 7].map(q => [d * Math.sin(q * Math.PI / 4), -d * Math.cos(q * Math.PI / 4)])));

export function createPlay(h) {
  const { tr, esc, d3 } = h;
  let clues = {}, areas = {}, today = null, round = [], got = [], i = 0, pin = null, view = "wait"; // view: wait, ask, told, sum
  const ev = () => round[i];

  // what is remembered in this browser, for each region: the events asked so far, and the best round
  const kept = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } };
  const mine = () => ({ seen: [], best: null, ...kept()[h.region] });
  const keep = v => { try { localStorage.setItem(KEY, JSON.stringify({ ...kept(), [h.region]: { ...mine(), ...v } })); } catch (e) { /* storage unavailable */ } };

  // One event from each fifth of the list, so that a round runs through the ages; those already asked come back only
  // when their fifth has no others left.
  function draw() {
    const all = h.events.filter(e => clues[e.key]);
    let { seen } = mine();
    round = Array.from({ length: ROUND }, (_, n) => {
      const part = all.slice(Math.round(n * all.length / ROUND), Math.round((n + 1) * all.length / ROUND));
      let left = part.filter(e => !seen.includes(e.key));
      if (!left.length) { seen = seen.filter(k => !part.some(e => e.key === k)); left = part; }
      const e = left[Math.floor(Math.random() * left.length)];
      seen = [...seen, e.key];
      return e;
    });
    keep({ seen });
    got = [];
    ask(0);
  }

  const tens = km => Math.max(10, Math.round(km / 10) * 10); // no finer than the places are known
  const num = km => new Intl.NumberFormat(h.lang()).format(tens(km));
  const far = km => tr(km < 10 ? "play.under" : "play.km", { n: num(km) });
  const word = km => tr(`play.near${NEAR.filter(v => km > v).length}`);
  const mean = () => got.reduce((n, g) => n + g.km, 0) / got.length;

  function ask(n) {
    i = n;
    pin = null;
    view = "ask";
    h.year(clues[ev().key][2] ?? ev().year);
    const { lon, lat } = ev();
    h.look(today.views.find(([[w, s], [e, n]]) => lon > w + 1 && lon < e - 1 && lat > s + 1 && lat < n - 1) || today.views[0]);
    h.show();
    h.say([tr("play.count", { n: i + 1, m: ROUND }), tr("yearAria", { y: h.fy(ev().year) }), ev().title, clues[ev().key][0]].join(tr("say.sep")));
  }
  function mark(at) {
    if (view !== "ask") return;
    pin = at;
    h.show();
  }
  function tell() {
    if (view !== "ask" || !pin) return;
    const km = d3.geoDistance(pin, [ev().lon, ev().lat]) * EARTH;
    got[i] = { at: pin, km };
    if (got.length === ROUND) {
      const { best } = mine();
      if (best == null || mean() < best) keep({ best: mean() });
    }
    see(i);
    h.say([far(km), word(km), tr("play.area", { a: clues[ev().key][1] }), ev().note].join(tr("say.sep")));
  }
  function see(n) { // the answer to question n
    i = n;
    pin = got[n].at;
    view = "told";
    h.year(clues[ev().key][2] ?? ev().year);
    h.both(pin, [ev().lon, ev().lat]);
    h.show();
  }
  function sum() {
    view = "sum";
    pin = null;
    h.home();
    h.show();
    h.say(tr("play.mean", { n: num(mean()) }));
  }

  function html() {
    if (view === "wait") return `<p class="empty">${esc(tr("loading"))}</p>`;
    const top = `<div class="pl-top"><b>${esc(tr("play.name"))}</b><span>${view === "sum" ? "" : esc(tr("play.count", { n: i + 1, m: ROUND }))}</span><button class="x" data-act="pl-x" aria-label="${esc(tr("close"))}">×</button></div>`;
    if (view === "sum") {
      const { best } = mine();
      return `<section class="pl">${top}<h2 class="pl-mean">${esc(tr("play.mean", { n: num(mean()) }))}</h2>
        ${best == null || tens(best) >= tens(mean()) ? "" : `<p class="pl-best">${esc(tr("play.best", { n: num(best) }))}</p>`}
        <button class="pl-go" data-act="pl-again">${esc(tr("play.again"))}</button>
        <div class="pl-rows">${round.map((e, n) => `<button class="row" data-act="pl-see" data-i="${n}"><span class="yr">${esc(h.fy(e.year))}</span><b>${esc(e.title)}</b><span class="pl-d">${esc(far(got[n].km))}</span></button>`).join("")}</div></section>`;
    }
    const e = ev(), shown = h.shown(), head = `${top}<p class="pl-when"><b>${esc(h.fy(e.year))}</b><small>${esc(tr("yearUnit"))}</small>${shown === e.year ? "" : `<span>${esc(tr("story.map", { y: h.fy(shown) }))}</span>`}</p><h2>${esc(e.title)}</h2>`;
    if (view === "ask") return `<section class="pl">${head}<p class="pl-clue">${esc(clues[e.key][0])}</p><p class="pl-key"><i>${esc(tr("play.sample"))}</i>${esc(tr("play.key"))}</p>
      <button class="pl-go" data-act="pl-ok"${pin ? "" : " disabled"}>${esc(tr(pin ? "play.ok" : "play.point"))}</button></section>`;
    const { km } = got[i], last = got.length === ROUND;
    return `<section class="pl">${head}<p class="pl-km"><b>${esc(far(km))}</b><span>${esc(word(km))}</span></p>
      <p class="pl-area">${esc(tr("play.area", { a: clues[e.key][1] }))}</p>
      <button class="pl-go" data-act="pl-next">${esc(tr(last ? "play.result" : "play.next"))}</button>
      <p class="pl-note">${esc(e.note)}</p>${h.link(e)}</section>`;
  }

  // on the map: the mark, and once the place is told the line from one to the other (the place itself is the event's own mark)
  function overlay(on) {
    const p = on && pin ? h.at(...pin) : null, to = p && view === "told" ? h.at(ev().lon, ev().lat) : null;
    h.g.selectAll("line").data(to ? [0, 1] : []).join("line").attr("class", d => d ? "pl-line" : "pl-line halo")
      .attr("x1", to && p[0]).attr("y1", to && p[1]).attr("x2", to && to[0]).attr("y2", to && to[1]);
    h.g.selectAll(".pl-pin").data(p ? [pin] : [], d => d.join()).join("path").attr("class", "pl-pin")
      .attr("d", "M0 0C-2-6-9-10-9-17A9 9 0 1 1 9-17C9-10 2-6 0 0ZM0-13.6A3.4 3.4 0 1 0 0-20.4A3.4 3.4 0 1 0 0-13.6Z").attr("transform", p && `translate(${p[0]},${p[1]})`).raise();
  }

  // today's provinces and countries, named where there is room: clear of what already has a name there (boxes) and, if it
  // can be, of the towns. A name moves aside no further than its area goes, and one that is far too long for its area
  // waits until the map is closer. Where a state on the map bears the same name, that will do.
  function names(on, boxes, towns) {
    const out = [], hit = (b, q) => q.some(o => o[0] < b[2] && b[0] < o[2] && o[1] < b[3] && b[1] < o[3]);
    for (const [key, [lon, lat, r]] of on && today ? Object.entries(today.areas).sort((a, b) => b[1][2] - a[1][2]) : []) {
      const [x0, y0] = h.at(lon, lat), [x1, y1] = h.at(lon, lat + r), px = Math.hypot(x1 - x0, y1 - y0), txt = areas[key];
      const w = h.textW(txt, 12) + txt.length * .6 + 10; // with its plate
      if (px * 2 < Math.max(9, w * .18) || !h.inside(x0, y0) || h.named(txt, lon, lat)) continue;
      const spots = ASIDE.map(([a, b]) => [x0 + a * px, y0 + b * px]).map(([x, y]) => [x - w / 2, y - 9, x + w / 2, y + 9]).filter(b => h.inside(b[0], b[1]) && h.inside(b[2], b[3]) && !hit(b, boxes));
      const b = spots.find(b => !hit(b, towns)) || spots.find(b => !hit(b, towns.map(t => [t[0], t[1] + 4, t[0] + 8, t[3] - 4]))) || spots[0];
      if (!b) continue;
      boxes.push(b);
      out.push({ key, txt, x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2, w });
    }
    const g = h.under.selectAll("g").data(out, d => d.key).join(enter => {
      const e = enter.append("g").attr("class", "today");
      e.append("rect").attr("y", -9).attr("height", 18).attr("rx", 5);
      e.append("text");
      return e;
    });
    g.attr("transform", d => `translate(${d.x},${d.y})`);
    g.select("rect").attr("x", d => -d.w / 2).attr("width", d => d.w);
    g.select("text").text(d => d.txt);
  }

  // where names must not stand: the mark, the place and its title
  function boxes() {
    const out = [];
    if (pin) { const [x, y] = h.at(...pin); out.push([x - 12, y - 30, x + 12, y + 4]); }
    if (view === "told") { const [x, y] = h.at(ev().lon, ev().lat); out.push([x - 10, y - 10, x + 10, y + 10]); }
    return out;
  }

  // whether the question's clue speaks of this town, river, mountain or sea
  function says(label) {
    if (view !== "ask") return false;
    const clue = clues[ev().key][0];
    if (/[\u2e80-\uffff]/.test(label)) return clue.includes(label.replace(/脉$/, ""));
    const at = clue.indexOf(label), word = c => /\p{L}/u.test(c || "");
    return at >= 0 && !word(clue[at - 1]) && !word(clue[at + label.length]);
  }

  return {
    html, overlay, says, names, mark, boxes,
    told: () => view === "told" ? ev().id : -1,
    // the towns are there to go by, but for the one that would give the place away
    hides: c => view === "ask" && d3.geoDistance([c.lon, c.lat], [ev().lon, ev().lat]) * EARTH < 12,
    // opened, or opened again after a look at a story: the round goes on where it was
    async open(texts) {
      [{ clues, areas }, today] = await texts;
      if (!round.length) return draw();
      if (view === "ask") { const at = pin; ask(i); if (at) mark(at); } else if (view === "told") see(i); else sum();
    },
    words(texts) { ({ clues, areas } = texts); }, // in another language
    act(act, b) {
      if (act === "pl-ok") tell();
      else if (act === "pl-next") got.length === ROUND ? sum() : ask(got.length);
      else if (act === "pl-again") draw();
      else if (act === "pl-see") see(+b.dataset.i);
    },
    // without a mouse: the arrow keys move the mark (with Shift, finely), Enter sets it and goes on
    key(e, onButton) {
      const by = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      if (by && view === "ask") {
        e.preventDefault();
        const [x, y] = pin ? h.at(...pin) : h.mid(), step = e.shiftKey ? 3 : 20;
        mark(h.place(pin ? x + by[0] * step : x, pin ? y + by[1] * step : y));
      } else if (e.key === "Enter" && !onButton) {
        e.preventDefault();
        if (view === "ask") tell(); else if (view === "told") this.act("pl-next"); else if (view === "sum") draw();
      }
    },
  };
}
