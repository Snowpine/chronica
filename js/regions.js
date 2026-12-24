// The region picker under the title. It works like the index map at the front of a printed atlas: a small map with a
// frame round every region, and below it a card for each, saying what its map shows in the year on screen. The map is cut
// to the regions there are, so it widens by itself as they are added. index.html fetches this file when the picker is
// first wanted. Built from globe/text.<lang>.json and globe/world.webp.

const FLAT = .82;            // a degree of longitude against one of latitude: true to shape at 35 degrees
const PAD = 7;               // degrees of map left free round the frames
const LIMITS = [-180, -58, 180, 84];
const ASPECT = [1.9, 2.5];   // the map's width to height, at least and at most

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const rgb = h => [1, 3, 5].map(i => parseInt(h.trim().slice(i, i + 2), 16));

// west, south, east, north of the map that shows all these windows
function extent(windows) {
  const side = (i, j, f) => f(...windows.map(w => w[i][j]));
  let [w, s, e, n] = [side(0, 0, Math.min) - PAD, side(0, 1, Math.min) - PAD, side(1, 0, Math.max) + PAD, side(1, 1, Math.max) + PAD];
  const ratio = (e - w) * FLAT / (n - s), more = (len, by) => len * (by - 1) / 2;
  if (ratio < ASPECT[0]) { const d = more(e - w, ASPECT[0] / ratio); w -= d; e += d; }
  if (ratio > ASPECT[1]) { const d = more(n - s, ratio / ASPECT[1]); s -= d; n += d; }
  return [Math.max(w, LIMITS[0]), Math.max(s, LIMITS[1]), Math.min(e, LIMITS[2]), Math.min(n, LIMITS[3])];
}

let world = null; // globe/world.webp: shading in the upper half, coast in the lower (scripts/build_relief.py)
const loadWorld = () => world = world || fetch("globe/world.webp").then(r => { if (!r.ok) throw new Error(`world.webp: HTTP ${r.status}`); return r.blob(); })
  .then(b => createImageBitmap(b, { colorSpaceConversion: "none" })).catch(e => { world = null; throw e; });

// nav: the element to fill; ids: the regions, here: the one on show; tr: the interface's texts; name(id): [title, subtitle];
// href(id, year): a region's address; warm(id): fetches its largest files ahead
export function regionPicker({ nav, ids, here, tr, name, href, warm }) {
  const fy = y => y < 0 ? tr("bc", { y: -y }) : String(y);
  let box, base = null, shown = [];

  // the snapshot and the era that stand for a year, or which side of the region's span it falls on
  function at(o, y) {
    if (y == null) return { line: "" };
    if (y < o.starts[0]) return { y: o.starts[0], out: tr("open.before", { y: fy(o.starts[0]) }) };
    if (y > o.end) return { y: o.end, out: tr("open.after", { y: fy(o.end) }) };
    const last = list => list.filter(v => v <= y).pop(), snap = last(Object.keys(o.overviews).map(Number).sort((a, b) => a - b));
    const era = o.eras[o.starts.slice(0, -1).filter(v => v <= y).length - 1];
    return { y, line: [era, snap != null && o.overviews[snap][0]].filter(Boolean).join(" · ") };
  }

  function render(texts, year) {
    const known = ids.filter(id => texts && texts[id]);
    // from west to east, as on the map; a region the globe's data does not have yet still gets its card
    shown = [...known.sort((a, b) => texts[a].window[0][0] - texts[b].window[0][0]), ...ids.filter(id => !known.includes(id))];
    const T0 = Math.min(...known.map(id => texts[id].starts[0])), T1 = Math.max(...known.map(id => texts[id].end)), X = v => ((v - T0) / (T1 - T0) * 100).toFixed(2);
    const size = id => { const [[a, b], [c, d]] = texts[id].window; return (c - a) * (d - b); };
    nav.classList.toggle("many", ids.length > 4);
    box = known.length ? extent(known.map(id => texts[id].window)) : null;
    const [w, s, e, n] = box || [0, 0, 1, 1], pct = (v, len) => (v / len * 100).toFixed(3) + "%";
    const link = (id, cls, inner, attrs = "") => id === here ? `<span class="${cls}" data-region="${id}" ${attrs}>${inner}</span>`
      : `<a class="${cls}" data-region="${id}" href="${esc(href(id, year == null || !texts || !texts[id] ? year : at(texts[id], year).y))}" ${attrs}>${inner}</a>`;
    nav.innerHTML = `<p class="rg-head"><b>${esc(year == null ? tr("region.pick") : tr("region.in", { y: fy(year) }))}</b><span>${year == null || known.some(id => at(texts[id], year).out) ? "" : esc(tr("region.keep"))}</span></p>
      ${box ? `<div class="rg-map" aria-hidden="true" style="aspect-ratio:${((e - w) * FLAT / (n - s)).toFixed(3)}"><canvas></canvas>${known.slice().sort((a, b) => size(b) - size(a)).map(id => { // small ones on top, where a pointer finds them
        const [[x0, y0], [x1, y1]] = texts[id].window;
        return link(id, `rg-frame${id === here ? " here" : ""}`, `<span>${esc(texts[id].place)}</span>`, `tabindex="-1" style="left:${pct(x0 - w, e - w)};top:${pct(n - y1, n - s)};width:${pct(x1 - x0, e - w)};height:${pct(y1 - y0, n - s)}"`);
      }).join("")}</div>` : ""}
      <ul class="rg-list">${shown.map(id => {
        const o = texts && texts[id], [title, sub] = name(id), now = o ? at(o, year) : {};
        return `<li>${link(id, `rg-card${id === here ? " here" : ""}`, `<b>${esc(title)}</b>
          <span class="rg-now${now.out ? " out" : ""}">${esc(now.out || now.line || "")}</span>
          ${o ? `<span class="rg-bar"><i style="left:${X(o.starts[0])}%;width:${(X(o.end) - X(o.starts[0])).toFixed(2)}%"></i>${year == null ? "" : `<u style="left:${X(clamp(year, T0, T1))}%"></u>`}</span>` : ""}
          <span class="rg-sub">${esc(sub || "")}${id === here ? `<em>${esc(tr("region.here"))}</em>` : ""}</span>`, id === here ? 'aria-current="true"' : "")}</li>`;
      }).join("")}</ul>`;
    base = null;
    if (box) loadWorld().then(img => { if (nav.isConnected && !nav.hidden) { sample(img); paint(null, texts); } }).catch(e => console.warn("index map not loaded:", e));
    nav.texts = texts;
  }

  // the part of the world the map shows, at the size of the screen's pixels
  function sample(img) {
    const cv = nav.querySelector("canvas"), dpr = Math.min(2, devicePixelRatio || 1), W = Math.round(cv.clientWidth * dpr), H = Math.round(cv.clientHeight * dpr);
    if (!W || !H) return;
    [cv.width, cv.height] = [W, H];
    const x = cv.getContext("2d", { willReadFrequently: true }), k = img.width / 360, half = img.height / 2, [w, s, e, n] = box;
    const [shade, coast] = [0, half].map(top => { x.drawImage(img, (w + 180) * k, top + (90 - n) * k, (e - w) * k, (n - s) * k, 0, 0, W, H); return x.getImageData(0, 0, W, H).data; });
    base = { cv, x, W, H, shade, coast };
  }
  // land in the colour of its region: the one on show, the others, and the one pointed at
  function paint(hot, texts = nav.texts) {
    if (!base) return;
    const { x, W, H, shade, coast } = base, css = getComputedStyle(nav), col = v => rgb(css.getPropertyValue(v)), out = x.createImageData(W, H), px = out.data;
    const [LAND, SHALLOW, DEEP, HERE, OTHER] = ["--g-low", "--g-shallow", "--g-deep", "--accent", "--n0"].map(col), [w, s, e, n] = box;
    const rects = shown.filter(id => texts[id]).map(id => { const [[a, b], [c, d]] = texts[id].window; return { id, x0: (a - w) / (e - w) * W, x1: (c - w) / (e - w) * W, y0: (n - d) / (n - s) * H, y1: (n - b) / (n - s) * H, tint: id === here ? HERE : OTHER, by: id === hot ? .9 : .64, area: (c - a) * (d - b) }; })
      .sort((a, b) => (b.id === hot) - (a.id === hot) || (b.id === here) - (a.id === here) || a.area - b.area); // where frames overlap, the first of these colours the land
    for (let j = 0, i = 0; j < H; j++) for (let k = 0; k < W; k++, i += 4) {
      const c = (coast[i] - 128) / 127, l = clamp(c * 11 + .5, 0, 1), sh = (shade[i] / 255 - .5) * 2, r = rects.find(q => k >= q.x0 && k < q.x1 && j >= q.y0 && j < q.y1), dp = clamp(-c * 1.3, 0, 1);
      for (let m = 0; m < 3; m++) {
        let g = LAND[m];
        if (r) g += (r.tint[m] - g) * r.by;
        const sea = SHALLOW[m] + (DEEP[m] - SHALLOW[m]) * dp;
        px[i + m] = sea + (g * (1 + sh * .75) - sea) * l;
      }
      px[i + 3] = 255;
    }
    x.putImageData(out, 0, 0);
  }

  // a card and its frame light up together
  let hot = null;
  const point = id => {
    if (id === hot) return;
    hot = id;
    nav.querySelectorAll("[data-region]").forEach(el => el.classList.toggle("hot", el.dataset.region === id));
    paint(id);
    if (id && id !== here) warm(id);
  };
  const over = ev => { const t = ev.target.closest && ev.target.closest("[data-region]"); point(t ? t.dataset.region : null); };
  nav.addEventListener("pointerover", over);
  nav.addEventListener("pointerleave", () => point(null));
  nav.addEventListener("focusin", over);
  return { render: (texts, year) => { hot = null; render(texts, year); } };
}
