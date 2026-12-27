// Search in the texts: the story steps, the events, the descriptions of the states and of the maps, and the chapters told
// at length, section by section. People and things that carry no name of their own on the map (Bismarck, the examinations)
// are found where they are told of. Fetched when the reader goes to the search field; index.html puts these results after
// those found by name.

const HAN = /[\u3400-\u9fff]/, WORD = /[\p{L}\p{N}]/u;

// norm: how index.html folds case, accents and punctuation. A part is one piece of text with its weight; its folded
// form is made once, and the way back from a place in it to the text only where there is a hit
export function textSearch(norm) {
  const part = (raw, weight, extra) => ({ raw: String(raw || ""), weight, ...extra });
  function places(p, nq, han) {
    p.n ??= norm(p.raw);
    let i = p.n.indexOf(nq);
    if (i < 0) return [];
    if (!p.at) { // the place in the text of every folded character
      p.at = [];
      let k = 0;
      for (const ch of p.raw) { for (let j = norm(ch).length; j--;) p.at.push(k); k += ch.length; }
    }
    const out = [];
    for (; i >= 0; i = p.n.indexOf(nq, i + nq.length)) {
      const a = p.at[i], b = p.at[i + nq.length - 1] + 1;
      if (han || !a || !WORD.test(p.raw[a - 1])) out.push([a, b]); // in an alphabet, only from the start of a word
    }
    return out;
  }
  // the words around a hit: [before, the hit, after]
  function around(raw, [a, b], han) {
    let from = Math.max(0, a - (han ? 12 : 36)), to = Math.min(raw.length, b + (han ? 44 : 110));
    if (han) { // from the start of the sentence or clause, if that is near
      const s = Math.max(...["。", "；", "，", "：", "？", "！", "\n"].map(c => raw.lastIndexOf(c, a - 1)));
      if (a - s <= 24) from = s + 1;
    } else {
      while (from > 0 && from < a && !/\s/.test(raw[from - 1])) from++;
      while (to < raw.length && to > b && !/\s/.test(raw[to])) to--;
    }
    const cut = from > 0 && !/[。；？！.\n]\s*$/.test(raw.slice(0, from));
    return [(cut ? "…" : "") + raw.slice(from, a).trimStart(), raw.slice(a, b), raw.slice(b, to).trimEnd() + (to < raw.length ? "…" : "")];
  }
  const steps = (loc, id) => (loc && loc.stories && loc.stories[id] || {}).steps || [];
  // what a step's rows hold (index.html, stepRows): 0 the paragraphs, then one for each question; the facts stand open
  function rows(st) {
    const l = st && st[2];
    return !l ? [] : [part([...(l.p || []), ...(l.voices || []).map(v => v.slice(1).join(" "))].join("\n"), 1, { row: 0 }),
      ...(l.asides || []).map((a, n) => part(a.join(" "), 1, { row: n + 1 })), part((l.facts || []).map(f => f.join(" ")).join("\n"), 1)];
  }
  const deep = nq => nq.length >= (HAN.test(nq) ? 2 : 3); // long enough to look for in the texts
  // how well a text answers one folded query: its score, the part to show, and a title that says it where no text does
  function score(d, nq) {
    const han = HAN.test(nq);
    let sc = 0, top = null, head = null;
    for (const p of d.parts) {
      const at = places(p, nq, han);
      if (!at.length) continue;
      sc += p.weight * (p.title ? 1 : Math.min(at.length, 4));
      if (p.title) head = head || { p, at: at[0], han };
      else if (!top || p.weight > top.p.weight) top = { p, at: at[0], han };
    }
    return sc ? { sc, top, head } : null;
  }
  // The texts that answer, the best first. asked: { nqs, terms }: the folded query (and the same with the atlas's own
  // spelling of a name); where nothing holds it as it stands, the texts that hold all its words
  function rank(docs, { nqs, terms }, skip = () => false) {
    const res = new Map();
    for (const nq of nqs.filter(deep)) for (const d of docs) {
      const hit = !res.has(d) && !skip(d) && score(d, nq);
      if (hit) res.set(d, { d, sc: hit.sc + d.base, hits: [hit] });
    }
    if (!res.size && terms.length > 1 && terms.every(deep)) for (const d of docs) {
      const hits = skip(d) ? [] : terms.map(t => score(d, t));
      if (hits.length && hits.every(Boolean)) res.set(d, { d, sc: Math.min(...hits.map(h => h.sc)) + d.base, hits });
    }
    return [...res.values()].sort((a, b) => b.sc - a.sc || a.d.year - b.d.year);
  }
  // a result as the list shows it: snip, the words around the hit; words, what to mark in the text; row, the row it is in
  function shown({ d, hits }) {
    const best = hits.map(h => h.top).find(Boolean), head = hits.map(h => h.head).find(h => h && h.p.lead);
    const snip = best ? around(best.p.raw + (best.p.next || ""), best.at, best.han) : head ? [...around(head.p.raw, head.at, head.han).slice(0, 2), head.p.raw.slice(head.at[1]) + head.p.lead] : null;
    return { ...d, parts: null, snip, row: best ? best.p.row : undefined, words: [...new Set(hits.map(h => h.top || h.head).map(h => h.p.raw.slice(...h.at)))] };
  }

  return {
    // locs: the texts to look in, the one on screen first; stories: [{ id, steps: [{ year }] }]; events: [{ key, year }];
    // states: [{ key, … }], maps: years. What is given with a story, event or state comes back with its result
    docs({ locs, stories = [], events = [], states = [], maps = [], aliases = () => [] }) {
      const out = [], [loc] = locs, each = f => locs.filter(Boolean).flatMap(f);
      for (const c of stories) c.steps.forEach((st, i) => {
        const own = steps(loc, c.id)[i];
        if (own) out.push({ kind: "step", id: c.id, step: i, year: st.year, name: own[0], base: 2, parts: each(l => {
          const t = steps(l, c.id)[i];
          return t ? [part(t[0], 8, { title: true }), part(t[1], 3), ...rows(t)] : [];
        }) });
      });
      for (const e of events) {
        const own = loc.events[e.key];
        if (own) out.push({ kind: "event", id: e.key, year: e.year, name: own[0], base: 2, parts: each(l => {
          const t = l.events && l.events[e.key];
          return t ? [part(t[0], 8, { title: true }), part(t[1], 3)] : [];
        }).concat(aliases(e.key).map(a => part(a, 8, { title: true }))) });
      }
      for (const s of states) out.push({ kind: "ident", ...s, base: 0, parts: s.texts.filter(Boolean).map(t => part(t, 1.5)) });
      for (const y of maps) {
        const own = loc.overviews[y];
        if (own) out.push({ kind: "map", id: y, year: y, name: own[0], base: 0, parts: each(l => { const t = l.overviews && l.overviews[y]; return t ? [part(t[0], 4, { title: true }), part(t[1], 1.5)] : []; }) });
      }
      return out;
    },
    // A chapter told at length (regions/<id>/read/<language>/<chapter>.json): one text for each heading of each step, found
    // again by the number of the step and of the heading within it. Folded at once, so that typing need not wait for it.
    sections({ id, title, steps }, told) {
      return told.steps.flatMap((blocks, i) => {
        const out = [];
        for (const b of blocks) {
          const [kind, ...t] = typeof b === "string" ? ["p", b] : b, own = out[out.length - 1];
          if (kind === "h") out.push({ kind: "part", id, chapter: title, step: i, sec: out.length + 1, year: steps[i].year, name: t[0], base: 0, parts: [part(t[0], 8, { title: true })] });
          else if (!own || kind === "pic") continue;
          else if (kind === "w") own.parts.push(part(t[0], 6, { title: true, lead: ` ${t[1]} ${t[2]}` }), part(t[2], 1));
          else if (kind === "a") own.parts.push(part(t[0], 3, { title: true, lead: " " + t[1] }), part(t[1], 1));
          else if (kind === "q") {
            const before = own.parts[own.parts.length - 1];
            if (/[：:]$/.test(before.raw)) before.next = (HAN.test(before.raw) ? "" : " ") + (t[1] || t[0]); // it leads up to these words, so the list shows them after it
            own.parts.push(part(t[0], 1), part(t[1], 1), part(t[2], .5));
          }
          else own.parts.push(part(t[0], 1));
        }
        for (const d of out) for (const p of d.parts) p.n = norm(p.raw);
        return out;
      });
    },
    deep,
    // the best n
    find: (docs, asked, n, skip) => rank(docs, asked, skip).slice(0, n).map(shown),
    // the sections that answer: how many, and the first n of them, no more than two of one chapter before all have had a turn
    findSections(docs, asked) {
      const all = rank(docs, asked), of = new Map(), first = [], rest = [];
      for (const r of all) {
        const k = (of.get(r.d.id) || 0) + 1;
        of.set(r.d.id, k);
        (k > 2 ? rest : first).push(r);
      }
      return { total: all.length, take: n => [...first, ...rest].slice(0, n).map(shown) };
    },
  };
}
