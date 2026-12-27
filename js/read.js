// The stories as plain pages (read/, written by scripts/build_pages.py): the contents follow the reader, and on a phone
// open from a button. Without this script they are a plain list under the title. And the place where the reader left off
// is kept (js/place.js) and offered again. The index of people has a field to find them by name or calling.
import { blockAt, headingOf, latest, note, place } from "./place.js";

const root = document.documentElement, toc = document.querySelector(".toc");
if (toc) {
  root.classList.add("js");
  const rows = [...toc.querySelectorAll(":scope > ol > li")], subs = [...toc.querySelectorAll("li li")];
  const place = li => document.getElementById(decodeURIComponent(li.firstElementChild.hash.slice(1)));
  const marks = li => ({ li, at: place(li) });
  const tops = rows.map(marks).filter(m => m.at), under = subs.map(marks).filter(m => m.at);
  const last = (list, line) => list.reduce((on, m) => m.at.getBoundingClientRect().top <= line ? m : on, null);
  const more = document.querySelector(".more");
  let on = null, sub = null;

  // on a phone: a button at the foot, there once the list itself has gone by, and the list again in a sheet
  const label = toc.querySelector("h2").textContent;
  const btn = Object.assign(document.createElement("button"), { className: "toc-btn", type: "button", textContent: label, hidden: true });
  const sheet = Object.assign(document.createElement("dialog"), { className: "toc-sheet" });
  sheet.setAttribute("aria-label", label);
  document.body.append(btn, sheet);
  btn.addEventListener("click", () => {
    sheet.replaceChildren(toc.cloneNode(true));
    sheet.showModal();
    const li = sheet.querySelector(".on");
    if (li) li.scrollIntoView({ block: "center" });
  });
  sheet.addEventListener("click", e => { if (e.target === sheet || e.target.closest("a")) sheet.close(); });

  function follow() {
    const line = Math.min(140, innerHeight * .2), end = innerHeight + scrollY >= root.scrollHeight - 4;
    const a = end && tops.length ? tops[tops.length - 1] : last(tops, line);
    const b = last(under.filter(m => a && a.li.contains(m.li)), line);
    if (a !== on) {
      if (on) { on.li.classList.remove("on"); on.li.firstElementChild.removeAttribute("aria-current"); }
      if (a) { a.li.classList.add("on"); a.li.firstElementChild.setAttribute("aria-current", "true"); }
      on = a;
      if (a) { // keep the row in view, should the list be longer than the window
        const r = a.li.getBoundingClientRect(), t = toc.getBoundingClientRect();
        if (r.top < t.top || r.bottom > t.bottom) toc.scrollTop += r.top - t.top - t.height / 3;
      }
    }
    if (b !== sub) {
      if (sub) sub.li.classList.remove("on");
      if (b) b.li.classList.add("on");
      sub = b;
    }
    btn.hidden = toc.getBoundingClientRect().bottom > 0 || !!more && more.getBoundingClientRect().top < innerHeight - 40; // out of the way of the links to the next chapter
  }
  let waiting = false;
  const soon = () => { if (!waiting) { waiting = true; requestAnimationFrame(() => { waiting = false; follow(); }); } };
  addEventListener("scroll", soon, { passive: true });
  addEventListener("resize", soon);
  follow();
}

// a chapter: opened at its top, it offers the place where the reader left off; followed from "Continue" (#continue) it goes there
const text = document.querySelector("article[data-chapter]");
if (text) {
  const chapter = text.dataset.chapter, steps = [...text.querySelectorAll("section[id]")].filter(n => +n.id);
  const line = () => Math.min(140, innerHeight * .2);
  const go = p => { const n = blockAt(steps, p); if (n) scrollTo(0, n.getBoundingClientRect().top + scrollY - line() + 8); };
  let offer = null, timer = 0, ready = false, from = 0;
  const p = place(chapter), was = p && blockAt(steps, p) && p, on = location.hash === "#continue";
  if (on) history.replaceState(null, "", location.pathname + location.search);
  // opened at a place of its own (a person from the index, a step), it still offers the way back to where they were
  const start = () => {
    ready = true;
    from = scrollY;
    if (!was || on) return;
    const at = blockAt(steps, was).getBoundingClientRect();
    if (at.top < innerHeight && at.bottom > 0) return; // a page loaded again comes back to its place by itself
    offer = Object.assign(document.createElement("button"), { className: "go-on", type: "button" });
    offer.append(text.dataset.on, Object.assign(document.createElement("b"), { textContent: headingOf(blockAt(steps, was)) }));
    offer.addEventListener("click", () => { go(was); drop(); });
    document.body.append(offer);
  };
  if (was && on) go(was);
  if (document.readyState === "complete") start(); else addEventListener("load", () => setTimeout(start)); // once the browser has gone to its place
  const drop = () => { if (offer) offer.remove(); offer = null; };
  const keep = () => { clearTimeout(timer); timer = 0; if (ready && !offer) note(chapter, steps, line()); };
  addEventListener("scroll", () => {
    if (ready && Math.abs(scrollY - from) > innerHeight) drop(); // read on from here instead
    clearTimeout(timer);
    timer = setTimeout(keep, 900); // where the reader rests, not what flies past
  }, { passive: true });
  addEventListener("pagehide", () => { if (timer) keep(); });
}

// the page of all stories: the chapter read last, before the others
const list = document.querySelector("main.all");
if (list) {
  const show = () => {
    const p = latest(), card = p && list.querySelector(`a[href="${CSS.escape(p.id)}/"]`), old = list.querySelector(".go-on");
    if (old) old.remove();
    if (!card) return;
    const a = Object.assign(document.createElement("a"), { className: "go-on", href: `${p.id}/#continue` });
    a.append(list.dataset.on, Object.assign(document.createElement("b"), { textContent: card.querySelector("b").textContent }),
      Object.assign(document.createElement("small"), { textContent: list.dataset.done.replace("{n}", Math.max(1, Math.round(p.f * 100))) }));
    list.querySelector(".jump").after(a);
  };
  show();
  addEventListener("pageshow", ev => { if (ev.persisted) show(); });
}

// the index of people: what is typed is looked for in the name, in every language, and in the line on who they were
const folk = document.querySelector("main.people");
if (folk) {
  const FOLD = { ł: "l", ø: "o", æ: "ae", œ: "oe", ß: "ss", đ: "d", ı: "i" };
  const fold = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[łøæœßđı]/g, c => FOLD[c]).replace(/[·’'\-–—,，.、（）()《》“”]/g, "");
  const form = folk.querySelector(".find"), field = form.querySelector("input"), out = form.querySelector("output");
  const rows = [...folk.querySelectorAll("li")].map(li => ({ li, s: fold(`${li.textContent} ${li.dataset.s}`), tight: fold(`${li.textContent} ${li.dataset.s}`).replace(/\s/g, "") }));
  const parts = [...folk.querySelectorAll("section")];
  const look = () => {
    const q = fold(field.value).trim(), words = q.split(/\s+/).filter(Boolean), whole = q.replace(/\s/g, "");
    let n = 0;
    for (const r of rows) n += !(r.li.hidden = !(words.every(w => r.s.includes(w)) || r.tight.includes(whole)));
    for (const s of parts) s.hidden = !s.querySelector("li:not([hidden])");
    folk.classList.toggle("asked", !!whole);
    out.textContent = !whole ? "" : n ? folk.dataset.found.replace("{n}", n) : folk.dataset.none;
  };
  form.hidden = false;
  field.addEventListener("input", look);
  form.addEventListener("submit", ev => { ev.preventDefault(); field.blur(); });
  addEventListener("pageshow", look); // Back brings the word in the field with it
}
