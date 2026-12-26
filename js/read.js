// The stories as plain pages (read/, written by scripts/build_pages.py): the contents follow the reader, and on a phone
// open from a button. Without this script they are a plain list under the title.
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
