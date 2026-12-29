// The opening: a globe that shows the states of every region at once, moving through time together, and the way into each
// region at the year on show. Built from globe/atlas.json and globe/text.<lang>.json (scripts/build_globe.py) and the
// terrain images beside them (scripts/build_relief.py globe). Texts of its own are in the interface locale ("open.…").

const RAD = Math.PI / 180;
const OLD_WORLD = [-35, -5, 157, 79]; // globe/old-world.webp, as in build_relief.py
const EDGE = 1.2, BLEND = 5;            // degrees: where two regions meet, their colours run on and blend over twice BLEND
const DIST = 3.4;                     // the camera's distance from the globe's centre, in radii
const LAND = "#54513f", PEOPLE = "#7d7762", NEUTRAL = ["#a8924f", "#8f7d63", "#7f9960", "#b0806c", "#6f8c92"];
const FIRST = 100; // the year it opens on
// the Silk Road's trunk, Chang'an to Rome, and the centuries it was in use
const SILK = [[108.9, 34.3], [103.8, 36.1], [100.4, 38.9], [94.7, 40.1], [89.2, 42.9], [82.9, 41.7], [76, 39.5], [71.8, 40.4], [67, 39.7], [62.2, 37.7],
  [58.8, 36.2], [51.4, 35.6], [48.5, 34.8], [44.5, 33.1], [40.9, 35], [38.3, 34.6], [36.2, 36.2], [32.4, 34.2], [27.5, 34.6], [21.5, 36], [16, 37.4], [14.2, 40.6], [12.5, 41.9]];
const SILK_YEARS = [-120, 1450];

const VS = `#version 300 es
in vec2 a; void main() { gl_Position = vec4(a, 0, 1); }`;
const FS = `#version 300 es
precision highp float;
uniform vec2 uC, uView; uniform vec4 uOld, uPaint; uniform float uF, uD, uMix, uSeed, uT, uDpr, uFine;
uniform sampler2D uShade, uCoast, uWShade, uWCoast, uA, uB;
out vec4 o;
const float PI = 3.14159265;
float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float vnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
void main() {
  vec2 q = gl_FragCoord.xy - uC;
  vec3 dir = normalize(vec3(q, -uF)), org = vec3(0, 0, uD);
  float b = dot(org, dir), disc = b * b - uD * uD + 1.;
  float miss = sqrt(max(0., uD * uD - b * b)) - 1.;
  vec3 sky = mix(vec3(.018, .036, .05), vec3(.03, .06, .078), smoothstep(-.6, 1., q.y / uF));
  // a few stars
  vec2 g = gl_FragCoord.xy / uDpr / 34., gi = floor(g);
  float h = hash(gi + 7.), sr = length(fract(g) - vec2(hash(gi + 1.3), hash(gi + 4.7)) * .8 - .1);
  sky += vec3(.75, .82, .85) * step(.86, h) * smoothstep(.045, 0., sr) * (.3 + .5 * hash(gi + 9.));
  float air = exp(-max(miss, 0.) * 13.) * .5 + exp(-max(miss, 0.) * 55.) * .5;
  vec3 glow = mix(vec3(.2, .46, .52), vec3(.83, .6, .36), smoothstep(.1, 1.1, q.x / uF * uD) * .55);
  vec3 outside = sky + glow * air * .8;
  if (disc <= 0.) { o = vec4(outside, 1); return; }

  vec3 p = org + dir * (-b - sqrt(disc));
  float sp = sin(uView.y), cp = cos(uView.y);
  float lat = asin(clamp(p.y * cp + p.z * sp, -1., 1.)), lon = uView.x + atan(p.x, p.z * cp - p.y * sp);
  vec2 ll = vec2(lon, lat) / PI * 180.;
  vec2 wu = vec2(fract(ll.x / 360. + .5), .5 - ll.y / 180.);
  vec2 ou = vec2((ll.x - uOld.x) / (uOld.z - uOld.x), (uOld.w - ll.y) / (uOld.w - uOld.y));
  vec2 e = min(ou, 1. - ou);
  float fine = smoothstep(0., .03, min(e.x, e.y)) * uFine;
  float s = mix(textureLod(uWShade, wu, 0.).r, texture(uShade, ou).r, fine);
  float c = mix(textureLod(uWCoast, wu, 0.).r, texture(uCoast, ou).r, fine) * 255. / 127. - 128. / 127.;
  float facing = clamp(-dot(p, dir), 0., 1.);
  float fw = max(fwidth(c), .012), land = smoothstep(-fw * .7, fw * .7, c);

  vec2 pu = vec2((ll.x - 360. * floor((ll.x - uPaint.x) / 360.) - uPaint.x) / (uPaint.z - uPaint.x), (uPaint.w - ll.y) / (uPaint.w - uPaint.y));
  vec4 pa = texture(uA, pu), pb = texture(uB, pu);
  float n = vnoise(ll * .32 + uSeed) * .62 + vnoise(ll * 1.3 + uSeed) * .38;
  float k = smoothstep(n - .12, n + .12, uMix * 1.24 - .12);
  vec4 paint = mix(pa, pb, k);
  // the front of the change glimmers as it passes
  float front = (1. - abs(k * 2. - 1.)) * step(.001, uMix) * step(uMix, .999) * smoothstep(.02, .3, distance(pa.rgb, pb.rgb));

  float shade = (s - .5) * 2.;
  vec3 ground = vec3(.255, .245, .19) * (1. + shade * 1.5);
  vec3 lit = paint.a > 0. ? paint.rgb / paint.a : vec3(0);
  vec3 col = mix(ground, lit * (1. + shade * 1.15), paint.a);
  col += vec3(.95, .74, .42) * front * .28;
  float deep = clamp(-c, 0., 1.);
  vec3 sea = mix(vec3(.082, .2, .235), vec3(.03, .085, .115), smoothstep(.1, .95, deep)) * (1. + shade * .5);
  // engraved water lines
  float wl = 0.;
  for (int i = 1; i < 4; i++) { float at = .16 * float(i); wl += (1. - smoothstep(0., max(fw * .9, .012), abs(deep - at))) * (.3 - .075 * float(i)); }
  sea += vec3(.32, .6, .62) * wl * .55;
  // graticule
  vec2 gr = abs(fract(ll / 15. + .5) - .5) * 15., gw = fwidth(ll);
  sea += vec3(.2, .36, .4) * (1. - smoothstep(0., 1., min(gr.x / gw.x, gr.y / gw.y))) * .16 * step(gw.x, 4.);
  col = mix(sea, col, land);
  col = mix(col, col * .45, (1. - smoothstep(0., 1.3, abs(c) / fw)) * .6);

  float sun = dot(p, normalize(vec3(-.38, .62, .72)));
  col *= .3 + .92 * smoothstep(-.25, .85, sun);
  float rim = pow(1. - facing, 3.2);
  col = mix(col, glow * 1.05, rim * .72);
  float edge = smoothstep(0., .02, disc);
  o = vec4(mix(outside, col, clamp(edge, 0., 1.)) + (hash(gl_FragCoord.xy + uT) - .5) * .012, 1);
}`;

const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mixed = (a, b, t) => { const p = rgb(a), q = rgb(b); return `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * t))})`; };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = t => t < .5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2;

export async function opening({ lang, langKey, locales, regions, params, json, blob, warm }) {
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const narrow = matchMedia("(max-width: 860px)");
  let UI, TEXT;
  const loadText = async code => {
    const [base, text] = await Promise.all([json(`locales/${code}.json`), json(`globe/text.${code}.json`)]);
    lang = code; UI = base; TEXT = text;
  };
  const pAtlas = json("globe/atlas.json");
  pAtlas.catch(() => {});
  await loadText(lang);
  const tr = (k, p) => String(UI.ui[k] ?? k).replace(/\{(\w+)\}/g, (m, n) => p && p[n] != null ? p[n] : "");
  window.BOOT.words = { lost: tr("load.lost"), again: tr("load.again") }; // should the rest not arrive (index.html, at its end)
  const fy = y => y < 0 ? tr("bc", { y: -y }) : String(y);
  // everything about a region's place follows from its window: the order from west to east, where the camera looks, and
  // what the painted states cover. Two regions have their cards left and right of the globe; more stand in a row, where
  // one is marked: the globe turns to it, and its strip on the time axis is the tall one
  const box = id => TEXT[id].window, mid = id => ({ lon: (box(id)[0][0] + box(id)[1][0]) / 2, lat: (box(id)[0][1] + box(id)[1][1]) / 2 });
  const order = regions.filter(id => TEXT[id]).sort((a, b) => mid(a).lon - mid(b).lon), many = order.length > 2;
  const PAINT = [[0, 0, -2], [0, 1, -2], [1, 0, 2], [1, 1, 2]].map(([i, j, by]) => Math[by < 0 ? "min" : "max"](...order.map(id => box(id)[i][j])) + by); // west, south, east, north
  const [west, east] = [mid(order[0]).lon, mid(order[order.length - 1]).lon], middle = order[order.length - 1 >> 1];
  const VIEW = { lon: east - west < 120 ? (west + east) / 2 : mid(middle).lon, lat: 25 };
  const turnTo = (lon, lat) => { cam.lon = clamp(lon, PAINT[0] - 2, PAINT[2]); cam.lat = clamp(lat, -20, 62); };

  // ---------- the page ----------
  document.querySelector(".app").remove();
  const root = document.createElement("main");
  root.className = `op${many ? " many" : ""}`;
  root.innerHTML = `<canvas class="op-globe" role="img"></canvas><canvas class="op-road" aria-hidden="true"></canvas>
    <div class="op-names" aria-hidden="true"></div>
    <header class="op-head"><h1></h1><p class="op-sub"></p><p class="op-line"></p><div class="op-ways"><a class="op-read"></a><a class="op-quiz"></a></div></header>
    <button class="op-lang" type="button"></button>
    <nav class="op-cards">${order.map(id => `<a class="op-card ${many ? "" : id === order[0] ? "left" : "right"}" data-region="${id}"><span class="op-place"></span><b></b><p></p><span class="op-go"></span></a>`).join("")}</nav>
    <section class="op-deck">
      <button class="op-play" type="button"></button>
      <div class="op-year"><b></b><span></span></div>
      <div class="op-time" role="slider" tabindex="0"><div class="op-tracks"></div><div class="op-ticks"></div><i class="op-now"></i></div>
    </section><div class="op-veil"></div>`;
  document.body.prepend(root);
  const $ = s => root.querySelector(s);
  const [cv, road, names, timeEl, tracks, ticks, now, yearB, yearU, play] = [".op-globe", ".op-road", ".op-names", ".op-time", ".op-tracks", ".op-ticks", ".op-now", ".op-year b", ".op-year span", ".op-play"].map($);

  const ATLAS = await pAtlas;
  const T0 = Math.min(...order.map(id => ATLAS[id].eras[0])), T1 = Math.max(...order.map(id => ATLAS[id].end));
  const STOPS = [...new Set([T0, ...order.flatMap(id => ATLAS[id].years), ...order.map(id => ATLAS[id].end)])].sort((a, b) => a - b);
  const snapOf = (id, y) => { // the snapshot that stands for the year, or null outside the region's span
    const a = ATLAS[id];
    if (y < a.eras[0] || y > a.end) return null;
    let s = a.years[0];
    for (const v of a.years) if (v <= y) s = v;
    return s;
  };
  const eraOf = (id, y) => { const e = ATLAS[id].eras; let i = 0; while (i + 1 < e.length - 1 && e[i + 1] <= y) i++; return i; };
  const place = y => (y - T0) / (T1 - T0);

  const asked = parseInt(params.get("y"), 10); // ?y=800 opens on a year
  let year = Number.isFinite(asked) ? clamp(asked, T0, T1) : FIRST, playing = false, run = null;

  function applyText() {
    document.documentElement.lang = UI.meta.lang;
    document.title = lang === "zh" ? "寰宇古今 · Chronica" : "Chronica · 寰宇古今";
    root.classList.toggle("zh", lang === "zh");
    $("h1").textContent = tr("open.title");
    $(".op-sub").textContent = tr("open.sub");
    const places = new Intl.ListFormat(UI.meta.lang, { type: "conjunction" }).format(order.map(id => TEXT[id].place));
    $(".op-line").textContent = tr("open.line", { places: order.length > 4 ? tr("open.world") : places });
    const told = order.reduce((n, id) => n + (ATLAS[id].stories || 0), 0);
    $(".op-read").hidden = !told;
    $(".op-read").href = `read/${lang}/`;
    $(".op-read").innerHTML = `${esc(tr("open.stories"))}<small>${esc(tr("stories.count", { n: told }))}</small>`;
    // the game is played on one region's map, first on the one the language puts first
    const home = Object.keys(UI.regions || {}).find(id => order.includes(id)) || order[0], q = new URLSearchParams(params);
    q.delete("y");
    q.set("region", home);
    $(".op-quiz").href = `?${q}#play`;
    $(".op-quiz").textContent = tr("play.name");
    cv.setAttribute("aria-label", tr("open.globe", { places }));
    timeEl.setAttribute("aria-label", tr("timeline"));
    timeEl.title = "";
    const codes = Object.keys(locales), next = codes[(codes.indexOf(lang) + 1) % codes.length], b = $(".op-lang");
    [b.textContent, b.lang] = locales[next];
    b.dataset.next = next;
    b.setAttribute("aria-label", `${tr("lang")}: ${locales[next][0]}`);
    root.querySelectorAll(".op-go").forEach(el => { el.innerHTML = `<span>${esc(tr("open.enter"))}</span> →`; });
    tracks.innerHTML = (many ? order : order.slice().reverse()).map(id => {
      const a = ATLAS[id];
      return `<div class="op-track" data-region="${id}"><span class="op-of">${esc(TEXT[id].place)}</span>${a.eras.slice(0, -1).map((y0, i) => {
        const l = place(y0) * 100, w = (place(a.eras[i + 1]) - place(y0)) * 100;
        return `<span class="op-era" data-i="${i}" style="left:${l.toFixed(3)}%;width:${w.toFixed(3)}%" title="${esc(TEXT[id].eras[i])} ${fy(y0)}–${fy(a.eras[i + 1])}"><em>${esc(TEXT[id].eras[i])}</em></span>`;
      }).join("")}</div>`;
    }).join("");
    ticks.innerHTML = [-2000, -1500, -1000, -500, 1, 500, 1000, 1500, 2000].map(y => `<span style="left:${(place(y) * 100).toFixed(3)}%">${esc(fy(y))}</span>`).join("");
    root.style.setProperty("--of", `${Math.max(...[...tracks.querySelectorAll(".op-of")].map(el => el.offsetWidth))}px`); // room for the regions' names
    const cur = marked || middle;
    marked = null;
    mark(cur, false);
    fitEras();
    setPlay(playing);
    shown = {};
    show(true);
  }
  function fitEras() { // an era's name shows where it fits its span
    tracks.querySelectorAll(".op-era").forEach(el => { const t = el.firstChild; t.hidden = false; t.hidden = t.scrollWidth + 6 > el.clientWidth; });
  }

  // ---------- the states, painted on a plain longitude/latitude sheet ----------
  const [PW, PH] = (w => [w, Math.round(w * (PAINT[3] - PAINT[1]) / (PAINT[2] - PAINT[0]))])(narrow.matches ? 2048 : 3072);
  const sheet = () => Object.assign(document.createElement("canvas"), { width: PW, height: PH });
  const layers = Object.fromEntries(order.map(id => [id, { cv: sheet(), y: undefined }]));
  const whole = sheet(), arcCache = {};
  const px = PW / (PAINT[2] - PAINT[0]);
  const arcOf = (id, i) => { // as points on the sheet
    const c = arcCache[id] = arcCache[id] || [], j = i < 0 ? ~i : i;
    if (!c[j]) {
      const f = ATLAS[id].arcs[j], out = [];
      for (let k = 0, x = 0, y = 0; k < f.length; k += 2) { x += f[k]; y += f[k + 1]; out.push((x / 50 - PAINT[0]) * px, (PAINT[3] - y / 50) * px); }
      c[j] = out;
    }
    return c[j];
  };
  function pathOf(id, rings) {
    const p = new Path2D();
    for (const ring of rings) {
      let first = true;
      for (const i of ring) {
        const a = arcOf(id, i), n = a.length / 2;
        for (let k = first ? 0 : 1; k < n; k++) {
          const m = (i < 0 ? n - 1 - k : k) * 2;
          if (first) { p.moveTo(a[m], a[m + 1]); first = false; } else p.lineTo(a[m], a[m + 1]);
        }
      }
      p.closePath();
    }
    return p;
  }
  function paintLayer(id, y) {
    const L = layers[id], A = ATLAS[id], x = L.cv.getContext("2d");
    L.y = y;
    x.globalCompositeOperation = "source-over";
    x.globalAlpha = 1;
    x.clearRect(0, 0, PW, PH);
    if (y == null) return;
    x.lineJoin = "round";
    const rows = A.states[y].map(([c, v, rings]) => ({ v, people: c === -1, plain: typeof c === "number", color: c === -1 ? PEOPLE : typeof c === "number" ? NEUTRAL[c] : A.colors[c], d: pathOf(id, rings) }));
    const fill = r => mixed(r.color, LAND, r.people ? .86 : r.plain ? .46 : r.v ? .5 : .14);
    for (const r of rows) { x.strokeStyle = fill(r); x.lineWidth = px * .9; x.stroke(r.d); } // out past the drawn coast; the shader cuts at the real one
    for (const r of rows) { x.fillStyle = fill(r); x.fill(r.d); }
    for (const r of rows) {
      if (r.people) continue;
      x.save();
      x.clip(r.d);
      x.strokeStyle = mixed(r.color, "#fff3d8", r.plain ? .08 : .34);
      for (const [w, a] of [[.95, .22], [.42, .5]]) { x.globalAlpha = r.v ? a * .6 : a; x.lineWidth = px * w; x.stroke(r.d); }
      x.restore();
    }
    x.globalAlpha = .55;
    x.strokeStyle = "#1a1410";
    x.lineWidth = Math.max(1, px * .06);
    for (const r of rows) if (!r.people) x.stroke(r.d);
    x.globalAlpha = 1;
    // fade out towards the edge of the region's window. Where another region's begins the two blend instead: the colours
    // at the edge run on for a few degrees and the one fades as the other comes up (paintAll adds them together)
    const [[w, s], [e, n]] = A.window, X = v => (v - PAINT[0]) * px, Y = v => (PAINT[3] - v) * px, meets = v => order.some(o => o !== id && ATLAS[o].window.some(c => c[0] === v));
    const mw = meets(w), me = meets(e), run = (from, to) => x.drawImage(L.cv, X(from), 0, 1, PH, Math.min(X(from), X(to)), 0, Math.abs(to - from) * px, PH);
    if (mw) run(w + EDGE, w - BLEND);
    if (me) run(e - EDGE, e + BLEND);
    x.globalCompositeOperation = "destination-in";
    for (const [x0, y0, x1, y1, a, b] of [[X(mw ? w - BLEND : w), 0, X(me ? e + BLEND : e), 0, mw ? 2 * BLEND : 3, me ? 2 * BLEND : 3], [0, Y(n), 0, Y(s), 5, 3]]) {
      const g = x.createLinearGradient(x0, y0, x1, y1), len = Math.hypot(x1 - x0, y1 - y0) / px;
      for (const k of [0, .25, .5, .75, 1]) { const v = `rgba(0,0,0,${(k * k * (3 - 2 * k)).toFixed(3)})`; g.addColorStop(k * a / len, v); g.addColorStop(1 - k * b / len, v); }
      x.fillStyle = g;
      x.fillRect(0, 0, PW, PH);
    }
    x.globalCompositeOperation = "source-over";
  }
  function paintAll() {
    let changed = false;
    for (const id of order) { const y = snapOf(id, year); if (layers[id].y !== y) { paintLayer(id, y); changed = true; } }
    if (!changed) return false;
    const x = whole.getContext("2d");
    x.clearRect(0, 0, PW, PH);
    x.globalCompositeOperation = "lighter";
    for (const id of order) x.drawImage(layers[id].cv, 0, 0);
    x.globalCompositeOperation = "source-over";
    return true;
  }

  // ---------- WebGL ----------
  const gl = cv.getContext("webgl2", { antialias: false, alpha: false, powerPreference: "high-performance" });
  let U, tex, slot = 0, mix = 1, fade = null, fine = 0;
  const images = {};
  function initGL() {
    const prog = gl.createProgram();
    for (const [t, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) {
      const s = gl.createShader(t);
      gl.shaderSource(s, src);
      gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(s));
      gl.attachShader(prog, s);
    }
    gl.linkProgram(prog);
    gl.useProgram(prog);
    U = n => gl.getUniformLocation(prog, n);
    U = (get => { const c = {}; return n => n in c ? c[n] : (c[n] = get(n)); })(U);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const a = gl.getAttribLocation(prog, "a");
    gl.enableVertexAttribArray(a);
    gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    // units: 0 shade, 1 coast (fine), 2 shade, 3 coast (whole world), 4 and 5 the old and the new painting
    tex = [128, 30, 128, 30, 0, 0].map((v, i) => {
      const t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE0 + i);
      gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, i === 2 || i === 3 ? gl.REPEAT : gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([v, v, v, i > 3 ? 0 : 255]));
      return t;
    });
    ["uShade", "uCoast", "uWShade", "uWCoast", "uA", "uB"].forEach((n, i) => gl.uniform1i(U(n), i));
    gl.uniform4f(U("uOld"), ...OLD_WORLD);
    gl.uniform4f(U("uPaint"), ...PAINT);
    gl.uniform1f(U("uD"), DIST);
    for (const i in images) putImage(+i, images[i]);
  }
  function putImage(unit, img) {
    images[unit] = img;
    gl.activeTexture(gl.TEXTURE0 + unit);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.R8, gl.RED, gl.UNSIGNED_BYTE, img);
    if (unit < 2) { gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); }
  }
  async function loadImage(file, unit) { // shading in the upper half, coast in the lower
    const all = await createImageBitmap(await blob(`globe/${file}`)), h = all.height / 2, o = { colorSpaceConversion: "none" };
    const parts = await Promise.all([0, h].map(y => createImageBitmap(all, 0, y, all.width, h, o)));
    parts.forEach((p, i) => putImage(unit + i, p));
    invalidate();
  }
  function putPaint(still) {
    if (!gl || gl.isContextLost()) return;
    if (!still) { // what is on show becomes the old painting
      tex.push(tex.splice(4, 1)[0]);
      [4, 5].forEach(i => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, tex[i]); });
    }
    gl.activeTexture(gl.TEXTURE5);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, whole);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    mix = still ? 1 : 0;
    fade = still ? null : { t0: performance.now(), ms: scrubbing ? 350 : 1000 };
    slot++;
  }

  // ---------- camera ----------
  const cam = { lon: VIEW.lon, lat: VIEW.lat, zoom: 1, sway: 0 };
  let W = 1, H = 1, R = 1, cx = 0, cy = 0, dpr = 1, vel = null, dirty = true, drag = null, fly = null, touched = 0;
  function size() {
    W = root.clientWidth; H = root.clientHeight;
    dpr = Math.min(2, devicePixelRatio || 1, Math.sqrt(6e6 / (W * H)));
    cx = W / 2;
    if (narrow.matches) { R = Math.min(W * .53, H * .27); cy = H * .215 + R; } else { R = Math.min(W * .42, H * .68); cy = H * .685; }
    for (const c of [cv, road]) { c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); }
    fitEras();
    root.style.setProperty("--deck", `${$(".op-deck").offsetHeight}px`); // the cards stand above it
    invalidate();
  }
  const focal = () => R * cam.zoom * Math.sqrt(DIST * DIST - 1);
  function project(lon, lat) { // [x, y, how much it faces the camera (0 at the edge of the globe, 1 in the middle)]
    const d = (lon - cam.lon - cam.sway) * RAD, p = lat * RAD, p0 = cam.lat * RAD, c = Math.cos(p);
    const X = c * Math.sin(d), Y = Math.sin(p) * Math.cos(p0) - c * Math.cos(d) * Math.sin(p0), Z = Math.sin(p) * Math.sin(p0) + c * Math.cos(d) * Math.cos(p0), f = focal() / (DIST - Z);
    return [cx + X * f, cy - Y * f, (Z - 1 / DIST) / (1 - 1 / DIST)];
  }
  function groundAt(x, y) { // the other way round: the [lon, lat] seen at a point of the screen, or null beside the globe
    let lon = cam.lon + cam.sway, lat = cam.lat;
    for (let i = 0; i < 14; i++) {
      const p = project(lon, lat), a = project(lon + .05, lat), b = project(lon, lat + .05), dx = x - p[0], dy = y - p[1];
      if (Math.hypot(dx, dy) < .4) return p[2] > .02 ? [lon, lat] : null;
      const m = [(a[0] - p[0]) * 20, (b[0] - p[0]) * 20, (a[1] - p[1]) * 20, (b[1] - p[1]) * 20], det = m[0] * m[3] - m[1] * m[2];
      if (Math.abs(det) < 1e-6) return null;
      lon += clamp((m[3] * dx - m[1] * dy) / det, -25, 25);
      lat = clamp(lat + clamp((m[0] * dy - m[2] * dx) / det, -25, 25), -89, 89);
    }
    return null;
  }
  const outlines = {};
  function stateAt(x, y) { // the state named or painted at a point of the screen: { id: its region, at }
    const name = tags.find(g => g.on && g.id && (([X, Y]) => Math.abs(x - X) < g.w / 2 && Math.abs(y - Y) < g.h / 2 + 3)(project(g.lon, g.lat)));
    if (name) return { id: name.id, at: [name.lon, name.lat] };
    const g = groundAt(x, y);
    if (!g) return null;
    const X = (g[0] - PAINT[0]) * px, Y = (PAINT[3] - g[1]) * px, ctx = whole.getContext("2d");
    const hits = order.filter(id => {
      const s = snapOf(id, Math.round(year) || 1);
      if (s == null) return false;
      const ps = outlines[`${id}${s}`] = outlines[`${id}${s}`] || ATLAS[id].states[s].filter(r => r[0] !== -1).map(r => pathOf(id, r[2]));
      return ps.some(p => ctx.isPointInPath(p, X, Y));
    });
    // land on both maps belongs to the one whose middle is nearer
    return hits.length ? { id: hits.sort((a, b) => Math.abs(mid(a).lon - g[0]) - Math.abs(mid(b).lon - g[0]))[0], at: g } : null;
  }
  const invalidate = () => { dirty = true; if (!raf) raf = requestAnimationFrame(frame); };
  let raf = 0, last = 0, drawn = 0;
  function frame(t) {
    raf = 0;
    const dt = Math.min(64, t - last || 16);
    last = t;
    let busy = false, idle = false;
    if (fade) { mix = clamp((t - fade.t0) / fade.ms, 0, 1); if (mix >= 1) fade = null; dirty = busy = true; }
    if (images[0] && fine < 1) { fine = Math.min(1, fine + dt / 500); dirty = busy = true; }
    if (vel && !drag) {
      turnTo(cam.lon + vel[0] * dt, cam.lat + vel[1] * dt);
      vel = vel.map(v => v * Math.exp(-dt / 260));
      if (Math.hypot(...vel) < .0008) vel = null;
      dirty = busy = true;
    }
    if (fly) {
      const k = clamp((t - fly.t0) / fly.ms, 0, 1), e = ease(k);
      for (const n of ["lon", "lat", "zoom", "sway"]) cam[n] = fly.from[n] + (fly.to[n] - fly.from[n]) * e;
      dirty = busy = true;
      if (k >= 1) { const f = fly.then; fly = null; if (f) f(); }
    } else if (!calm.matches && !drag && !document.hidden) { // a slow sway while nobody holds the globe
      touched = Math.min(1, touched + dt / 4000);
      cam.sway += (Math.sin(t / 9000) * 3.2 - cam.sway) * .012 * touched;
      idle = !dirty && !run;
      dirty = busy = true;
    }
    if (run) { step(t); busy = true; }
    if (dirty && !(idle && t - drawn < 30)) { dirty = false; drawn = t; draw(t); } // the sway alone gets by on half the frames
    if (busy) raf = raf || requestAnimationFrame(frame);
  }
  function draw(t) {
    if (gl && !gl.isContextLost()) {
      gl.viewport(0, 0, cv.width, cv.height);
      gl.uniform2f(U("uC"), cx * dpr, cv.height - cy * dpr);
      gl.uniform2f(U("uView"), (cam.lon + cam.sway) * RAD, cam.lat * RAD);
      gl.uniform1f(U("uF"), focal() * dpr);
      gl.uniform1f(U("uMix"), mix);
      gl.uniform1f(U("uSeed"), slot * 5.7);
      gl.uniform1f(U("uT"), t % 1000);
      gl.uniform1f(U("uDpr"), dpr);
      gl.uniform1f(U("uFine"), fine);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    placeNames();
    drawRoad(t);
  }

  // ---------- names and the Silk Road ----------
  const textW = (s, f, sp) => { let w = 0; for (const ch of s) w += (/[\u2e80-\uffff]/.test(ch) ? 1 : .56) * f + sp; return w; };
  let tags = [];
  function setNames() {
    names.replaceChildren();
    tags = [];
    for (const id of order) {
      const y = snapOf(id, year);
      if (y == null) continue;
      for (const [key, lon, lat, area] of ATLAS[id].labels[y]) {
        const el = document.createElement("span"), txt = TEXT[id].names[key] || key, f = (narrow.matches ? .62 : 1) * clamp(9.5 + Math.sqrt(area) / 5.2, 12, 30);
        el.textContent = txt;
        el.style.fontSize = `${f.toFixed(1)}px`;
        names.append(el);
        tags.push({ el, txt, id, lon, lat, area, w: textW(txt, f, f * .08) + 8, h: f * 1.25, on: false });
      }
    }
    if (year >= SILK_YEARS[0] && year <= SILK_YEARS[1]) {
      const f = narrow.matches ? 10.5 : 14, el = Object.assign(document.createElement("span"), { className: "road", textContent: tr("open.silk") });
      el.style.fontSize = `${f}px`;
      names.append(el);
      tags.push({ el, lon: 84, lat: 45.2, area: 1e9, w: textW(el.textContent, f, f * .2), h: f * 1.3, on: false });
    }
    tags.sort((a, b) => b.area - a.area);
    // a state that reaches into both regions is named once, on its larger part
    const first = new Map();
    for (const t of tags) if (!first.has(t.txt)) first.set(t.txt, t.id);
    tags = tags.filter(t => t.id === first.get(t.txt) || (t.el.remove(), false));
  }
  function placeNames() {
    const boxes = narrow.matches ? [] : [...blocked];
    for (const g of tags) {
      const [x, y, face] = project(g.lon, g.lat), b = [x - g.w / 2, y - g.h / 2, x + g.w / 2, y + g.h / 2];
      const on = face > .16 && b[0] > 4 && b[2] < W - 4 && !boxes.some(q => q[0] < b[2] && b[0] < q[2] && q[1] < b[3] && b[1] < q[3]);
      if (on) boxes.push(b);
      if (on || g.on) g.el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%)`;
      if (on !== g.on) { g.on = on; g.el.classList.toggle("on", on); }
    }
  }
  let blocked = [];
  const roadPts = (() => { // evenly dense along the trunk
    const out = [];
    for (let i = 0; i < SILK.length - 1; i++) for (let j = 0; j < 6; j++) {
      const [a, b, c, d] = [SILK[Math.max(0, i - 1)], SILK[i], SILK[i + 1], SILK[Math.min(SILK.length - 1, i + 2)]], t = j / 6, u = t * t, v = u * t;
      out.push([0, 1].map(n => .5 * (2 * b[n] + (c[n] - a[n]) * t + (2 * a[n] - 5 * b[n] + 4 * c[n] - d[n]) * u + (3 * b[n] - a[n] - 3 * c[n] + d[n]) * v)));
    }
    return [...out, SILK[SILK.length - 1]];
  })();
  let roadA = 0;
  function drawRoad(t) {
    const x = road.getContext("2d"), want = year >= SILK_YEARS[0] && year <= SILK_YEARS[1] ? 1 : 0;
    roadA += (want - roadA) * (calm.matches ? 1 : .06);
    x.setTransform(dpr, 0, 0, dpr, 0, 0);
    x.clearRect(0, 0, W, H);
    if (roadA < .02) return;
    const ps = roadPts.map(p => project(...p));
    x.lineCap = "round";
    x.strokeStyle = "#f3d08a";
    x.globalAlpha = .5 * roadA;
    x.lineWidth = narrow.matches ? 1 : 1.5;
    x.setLineDash([1.5, 6]);
    x.beginPath();
    ps.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1]));
    x.stroke();
    x.setLineDash([]);
    // caravans of light, both ways
    if (!calm.matches) for (let k = 0; k < 6; k++) {
      const f = ((t / 26000 + k / 6) % 1), at = (k % 2 ? 1 - f : f) * (ps.length - 1), i = Math.min(ps.length - 2, at | 0), g = at - i;
      const px_ = ps[i][0] + (ps[i + 1][0] - ps[i][0]) * g, py = ps[i][1] + (ps[i + 1][1] - ps[i][1]) * g, r = narrow.matches ? 5 : 8;
      const glow = x.createRadialGradient(px_, py, 0, px_, py, r);
      glow.addColorStop(0, "rgba(255,238,196,.95)"); glow.addColorStop(.25, "rgba(248,206,120,.5)"); glow.addColorStop(1, "rgba(248,206,120,0)");
      x.globalAlpha = roadA * Math.min(1, Math.min(f, 1 - f) * 12);
      x.fillStyle = glow;
      x.fillRect(px_ - r, py - r, r * 2, r * 2);
    }
    x.globalAlpha = 1;
  }

  // ---------- time ----------
  let shown = {}, scrubbing = false;
  const hy = y => y < 0 ? `${-y}bc` : `${y}`;
  const firstSentence = s => { const m = s.match(lang === "zh" ? /^.*?。/ : /^.*?[a-z\d)]\.(?= |$)/); return m ? m[0] : s; };
  function show(force) { // everything that says which year it is
    const y = Math.round(year) || 1;
    now.style.left = `${place(year) * 100}%`;
    yearB.textContent = fy(y);
    yearU.textContent = lang === "zh" ? tr("yearUnit") : "";
    timeEl.setAttribute("aria-valuemin", T0);
    timeEl.setAttribute("aria-valuemax", T1);
    timeEl.setAttribute("aria-valuenow", y);
    timeEl.setAttribute("aria-valuetext", tr("yearAria", { y: fy(y) }));
    let moved = force;
    for (const id of order) {
      const s = snapOf(id, y), era = s == null ? -1 : eraOf(id, y), key = `${s}/${era}`, a = root.querySelector(`.op-card[data-region="${id}"]`);
      const q = new URLSearchParams(params);
      q.delete("y");
      q.set("region", id);
      a.href = `?${q}#${hy(clamp(y, ATLAS[id].eras[0], ATLAS[id].end))}`;
      if (shown[id] === key) continue;
      shown[id] = key;
      moved = true;
      const [t, text] = (s != null && TEXT[id].overviews[s]) || ["", ""];
      const out = s == null ? tr(y < ATLAS[id].eras[0] ? "open.before" : "open.after", { y: fy(y < ATLAS[id].eras[0] ? ATLAS[id].eras[0] : ATLAS[id].end) }) : "";
      a.querySelector(".op-place").innerHTML = `<span>${esc(TEXT[id].place + (era >= 0 && TEXT[id].eras[era] ? ` · ${TEXT[id].eras[era]}` : ""))}</span>${s == null ? "" : `<span class="op-snap">${esc(tr("open.snap", { y: fy(s) }))}</span>`}`;
      a.querySelector("b").textContent = t || out;
      a.querySelector("p").textContent = firstSentence(text);
      a.classList.toggle("off", s == null);
      tracks.querySelectorAll(`.op-track[data-region="${id}"] .op-era`).forEach(e => e.classList.toggle("on", +e.dataset.i === era));
    }
    if (moved) {
      if (paintAll()) putPaint(calm.matches || !slot);
      setNames();
      measure();
    }
    invalidate();
  }
  function measure() { // the names keep clear of the cards and the title
    blocked = [...root.querySelectorAll(".op-card, .op-head, .op-deck")].map(el => { const r = el.getBoundingClientRect(); return [r.left - 6, r.top - 4, r.right + 6, r.bottom + 4]; });
  }
  function setYear(y) { year = clamp(y, T0, T1); show(); }
  function setPlay(on) {
    playing = on;
    play.setAttribute("aria-label", tr(on ? "pause" : "play"));
    play.title = tr(on ? "pause" : "play");
    play.innerHTML = on ? '<svg viewBox="0 0 24 24"><path d="M8 5v14M16 5v14"/></svg>' : '<svg viewBox="0 0 24 24"><path class="f" d="M8 5l11 7-11 7z"/></svg>';
    if (!on) { run = null; return; }
    if (year >= T1) year = T0;
    leg(performance.now());
    invalidate();
  }
  // Playing goes from one new map to the next, a little longer where they lie far apart
  function leg(t) {
    const to = STOPS.find(s => s > year + .01);
    if (to == null) { setPlay(false); return; }
    run = { t0: t, from: year, to, ms: clamp(900 + (to - year) * 7, 1100, 2400) };
  }
  function step(t) {
    const k = clamp((t - run.t0) / run.ms, 0, 1);
    year = run.from + (run.to - run.from) * k;
    if (k >= 1) { year = run.to; show(); leg(t); } else show();
  }

  // ---------- the marked region, when there are more than two ----------
  let marked = null, marking = 0;
  function mark(id, turn) {
    if (!many || id === marked) return;
    marked = id;
    root.querySelectorAll(".op-card, .op-track").forEach(el => el.classList.toggle("cur", el.dataset.region === id));
    fitEras();
    const row = $(".op-cards"), card = row.querySelector(".cur");
    if (!turn) row.scrollLeft = card.offsetLeft - (row.clientWidth - card.offsetWidth) / 2;
    if (!turn || drag || root.classList.contains("leaving")) return;
    const to = { lon: mid(id).lon, lat: clamp(mid(id).lat - 16, -20, 40), zoom: cam.zoom, sway: 0 };
    vel = null; touched = 0;
    if (calm.matches) Object.assign(cam, to); else fly = { t0: performance.now(), ms: 1100, from: { ...cam }, to };
    invalidate();
  }

  // ---------- hands ----------
  const stopIntro = () => { clearTimeout(intro); };
  play.addEventListener("click", () => { stopIntro(); setPlay(!playing); });
  const yearAt = ev => { const r = timeEl.getBoundingClientRect(); return T0 + clamp((ev.clientX - r.left) / r.width, 0, 1) * (T1 - T0); };
  timeEl.addEventListener("pointerdown", ev => {
    stopIntro(); setPlay(false);
    timeEl.setPointerCapture(ev.pointerId);
    scrubbing = true;
    setYear(yearAt(ev));
  });
  timeEl.addEventListener("pointermove", ev => { if (scrubbing) setYear(yearAt(ev)); });
  for (const n of ["pointerup", "pointercancel"]) timeEl.addEventListener(n, () => { scrubbing = false; });
  addEventListener("keydown", ev => {
    if (ev.metaKey || ev.ctrlKey || ev.altKey) return;
    const back = ev.key === "ArrowLeft" || ev.key === "ArrowDown", on = ev.key === "ArrowRight" || ev.key === "ArrowUp";
    if (back || on) {
      ev.preventDefault(); stopIntro(); setPlay(false);
      const y = Math.round(year);
      setYear((back ? STOPS.slice().reverse().find(s => s < y) : STOPS.find(s => s > y)) ?? y);
    } else if (ev.key === " " && !ev.target.closest("a, button")) { ev.preventDefault(); stopIntro(); setPlay(!playing); }
  });
  cv.addEventListener("pointerdown", ev => {
    cv.setPointerCapture(ev.pointerId);
    drag = { x: ev.clientX, y: ev.clientY, t: ev.timeStamp, v: [0, 0], far: 0, from: ev.timeStamp };
    vel = null; touched = 0;
    root.classList.add("held");
  });
  let looked = 0;
  cv.addEventListener("pointermove", ev => {
    if (!drag) { // over a state the pointer says that a click leads on
      if (ev.pointerType !== "mouse" || ev.timeStamp - looked < 70) return;
      looked = ev.timeStamp;
      return void cv.classList.toggle("over", !!stateAt(ev.clientX, ev.clientY));
    }
    const dx = ev.clientX - drag.x, dy = ev.clientY - drag.y, dt = Math.max(1, ev.timeStamp - drag.t), k = 57.3 / (R * cam.zoom) * .8;
    turnTo(cam.lon - dx * k, cam.lat + dy * k);
    drag.v = [-dx * k / dt, dy * k / dt];
    drag.far += Math.abs(dx) + Math.abs(dy);
    [drag.x, drag.y, drag.t] = [ev.clientX, ev.clientY, ev.timeStamp];
    invalidate();
  });
  for (const n of ["pointerup", "pointercancel"]) cv.addEventListener(n, ev => {
    if (!drag) return;
    const hit = n === "pointerup" && !ev.button && drag.far < 6 && ev.timeStamp - drag.from < 500 && stateAt(ev.clientX, ev.clientY);
    if (hit) enter(hit.id, `/at:${hit.at.map(v => v.toFixed(2))}`); // a click on a state: into its map, with the state chosen
    if (ev.timeStamp - drag.t < 60 && drag.far > 6) vel = drag.v.map(v => clamp(v, -.08, .08));
    drag = null;
    root.classList.remove("held");
    invalidate();
  });
  cv.addEventListener("wheel", ev => { ev.preventDefault(); cam.zoom = clamp(cam.zoom * Math.exp(-ev.deltaY * .0012), .8, 2.2); invalidate(); }, { passive: false });
  // into a region: the camera goes down to it first
  function enter(id, spot = "") {
    stopIntro(); setPlay(false);
    const href = root.querySelector(`.op-card[data-region="${id}"]`).href + spot;
    const go = () => { location.href = href; };
    warm(id);
    keepYear();
    if (calm.matches) return go();
    root.classList.add("leaving");
    fly = { t0: performance.now(), ms: 1150, from: { ...cam }, to: { lon: mid(id).lon, lat: mid(id).lat - 9, zoom: 1.75, sway: 0 }, then: go };
    setTimeout(go, 1500); // a hidden tab draws no frames
    invalidate();
  }
  function keepYear() { // so that Back finds the globe at the year it was left
    const u = new URL(location.href);
    u.searchParams.set("y", Math.round(year) || 1);
    history.replaceState(null, "", u);
  }
  for (const way of [".op-read", ".op-quiz"]) $(way).addEventListener("click", keepYear);
  root.querySelectorAll(".op-card").forEach(a => {
    const id = a.dataset.region;
    a.addEventListener("click", ev => {
      keepYear();
      if (ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || calm.matches) return;
      ev.preventDefault();
      enter(id);
    });
    a.addEventListener("pointerenter", ev => { warm(id); if (ev.pointerType === "mouse") { clearTimeout(marking); marking = setTimeout(() => mark(id, true), 140); } });
    a.addEventListener("pointerleave", () => clearTimeout(marking));
    a.addEventListener("focus", () => { warm(id); mark(id, true); });
  });
  // on a touch screen the row is swiped: the card that comes to rest in the middle is the marked one
  if (many) $(".op-cards").addEventListener("scroll", () => {
    clearTimeout(marking);
    marking = setTimeout(() => {
      const row = $(".op-cards"), at = row.scrollLeft / Math.max(1, row.scrollWidth - row.clientWidth);
      if (matchMedia("(hover: none)").matches || narrow.matches) mark(order[Math.round(clamp(at, 0, 1) * (order.length - 1))], true);
    }, 90);
  }, { passive: true });
  addEventListener("pageshow", ev => { if (ev.persisted) { fly = null; Object.assign(cam, { ...VIEW, zoom: 1, sway: 0 }); root.classList.remove("leaving"); invalidate(); } });
  $(".op-lang").addEventListener("click", async () => {
    const next = $(".op-lang").dataset.next;
    try { await loadText(next); } catch (e) { return; }
    try { localStorage.setItem(langKey, next); } catch (e) { /* storage unavailable */ }
    if (params.has("lang")) {
      params.set("lang", next);
      history.replaceState(null, "", `?${params}`);
    }
    applyText();
  });
  document.addEventListener("visibilitychange", () => { if (!document.hidden) { if (run) run.t0 = performance.now(); invalidate(); } });

  // ---------- start ----------
  if (gl) {
    initGL();
    cv.addEventListener("webglcontextlost", ev => ev.preventDefault());
    cv.addEventListener("webglcontextrestored", () => { initGL(); putPaint(true); invalidate(); });
    loadImage("world.webp", 2).then(() => loadImage("old-world.webp", 0)).catch(e => console.warn(e));
  } else root.classList.add("flat");
  new ResizeObserver(() => { size(); measure(); }).observe(root);
  size();
  applyText();
  if (document.fonts) document.fonts.ready.then(() => { fitEras(); invalidate(); });
  let intro = 0;
  if (!calm.matches) {
    Object.assign(cam, { lon: VIEW.lon - 26, zoom: .86 });
    fly = { t0: performance.now(), ms: 2600, from: { ...cam }, to: { ...VIEW, zoom: 1, sway: 0 } };
    if (!Number.isFinite(asked)) intro = setTimeout(() => { if (!document.hidden) setPlay(true); }, 6500);
  }
  requestAnimationFrame(() => root.classList.add("in"));
  invalidate();
}
