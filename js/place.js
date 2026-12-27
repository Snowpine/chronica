// How far the reader has come in each chapter told at length. Kept in the browser (localStorage) and nowhere else, and
// shared by the atlas's reading view (index.html) and the plain pages (js/read.js), in every language: a place is the step
// and the block of text in it, and the blocks of a chapter are the same in both views and all languages.
// { "china/tang": { s: step from 1, k: block, f: how much of the chapter lies behind, t: when } }
const KEY = "chronica.read";
const NOT_TEXT = "h2, .when, .map, .rd-k, .rd-step > h3, figure, dl, details";
const all = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } };
const save = places => { try { localStorage.setItem(KEY, JSON.stringify(places)); } catch (e) { /* storage unavailable: nothing is kept */ } };

// a step's text in order: its first sentence, then the paragraphs, headings, quotations, lives and questions
export const blocks = step => [...step.children].filter(n => !n.matches(NOT_TEXT));
export const place = chapter => all()[chapter] || null;
// the chapter read last, of all of them or of one region: { id, …place }
export function latest(region = "") {
  const rows = Object.entries(all()).filter(([id]) => id.startsWith(region)).sort((a, b) => b[1].t - a[1].t);
  return rows.length ? { id: rows[0][0], ...rows[0][1] } : null;
}
// the block of a place among the steps' elements, and the heading it stands under
export function blockAt(steps, p) {
  const step = steps[p.s - 1], list = step ? blocks(step) : [];
  return list[Math.min(p.k, list.length - 1)] || null;
}
export function headingOf(block) {
  for (let n = block; n; n = n.previousElementSibling) if (n.matches("h3, h4")) return n.textContent;
  return block.parentNode.querySelector("h2, h3").textContent;
}
// Notes the block at the reading line (a height in the window). The very start is no place yet; whoever has read the last
// step to its end has finished the chapter, and its place is let go.
export function note(chapter, steps, line) {
  let at = null, before = 0, sum = 0;
  steps.forEach((step, i) => blocks(step).forEach((n, k) => {
    if (n.getBoundingClientRect().top <= line) { at = { s: i + 1, k }; before = sum; }
    sum++;
  }));
  const places = all(), was = places[chapter], last = steps[steps.length - 1];
  if (!at) return;
  if (last.getBoundingClientRect().bottom < line) {
    if (!was || was.s < steps.length) return; // gone past the text through the contents: where it was read to still counts
    delete places[chapter];
  } else if (at.s > 1 || at.k) places[chapter] = { ...at, f: +(before / sum).toFixed(3), t: Date.now() };
  else return;
  save(places);
}
