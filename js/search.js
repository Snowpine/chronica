// Search in the texts: the story steps, the events, the descriptions of the states and of the maps. People and things
// that carry no name of their own on the map (Bismarck, the examinations) are found where they are told of. Fetched when
// the reader goes to the search field; index.html puts these results after those found by name.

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
  const longText = st => { const l = st && st[2]; return !l ? "" : [...(l.p || []), ...(l.voices || []).map(v => v.slice(1).join(" ")), ...(l.asides || []).map(a => a.join(" ")), ...(l.facts || []).map(f => f.join(" "))].join("\n"); };

  return {
    // locs: the texts to look in, the one on screen first; stories: [{ id, steps: [{ year }] }]; events: [{ key, year }];
    // states: [{ key, … }], maps: years. What is given with a story, event or state comes back with its result
    docs({ locs, stories = [], events = [], states = [], maps = [], aliases = () => [] }) {
      const out = [], [loc] = locs, each = f => locs.filter(Boolean).flatMap(f);
      for (const c of stories) c.steps.forEach((st, i) => {
        const own = steps(loc, c.id)[i];
        if (own) out.push({ kind: "step", id: c.id, step: i, year: st.year, name: own[0], base: 2, parts: each(l => {
          const t = steps(l, c.id)[i];
          return t ? [part(t[0], 8, { title: true }), part(t[1], 3), part(longText(t), 1, { long: true })] : [];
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
    // the best n for the folded queries nqs (the reader's, and the same with the atlas's own spelling of a name)
    find(docs, nqs, n, skip = () => false) {
      const res = [];
      for (const nq of nqs) {
        const han = HAN.test(nq);
        if (nq.length < (han ? 2 : 3)) continue;
        for (const d of docs) {
          if (skip(d) || res.some(r => r.d === d)) continue;
          let sc = 0, top = null;
          for (const p of d.parts) {
            const at = places(p, nq, han);
            if (!at.length) continue;
            sc += p.weight * (p.title ? 1 : Math.min(at.length, 4));
            if (!p.title && (!top || p.weight > top.p.weight)) top = { p, at: at[0] };
          }
          if (sc) res.push({ d, sc: sc + d.base, long: !!top && !!top.p.long, snip: top && around(top.p.raw, top.at, han) });
        }
      }
      res.sort((a, b) => b.sc - a.sc || a.d.year - b.d.year);
      return res.slice(0, n).map(r => ({ ...r.d, parts: null, long: r.long, snip: r.snip }));
    },
  };
}
