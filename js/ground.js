// The ground of the map: terrain, sea and the painted states, drawn with WebGL 2 on a canvas under the map's labels.
//
// The page works in "map px": what the d3 projection yields before any zoom. The images in regions/<id>/relief/ are
// baked in that same projection (scripts/build_relief.py), so they only need a scale and an offset. States are painted
// on an ordinary 2D canvas (paintScene) that covers the part of the map in view; the shader lays that paint over the
// terrain, cuts it off at the real coastline and shades it. Two such paintings can be up at once: the old and the new
// snapshot while one dissolves into the other, or the two years of compare mode either side of the divider.
//
// The camera looks straight down unless tilted (pitch, bearing). Without WebGL 2 the paint canvas is shown as it is:
// a flat map without terrain, which cannot be tilted.

const VS = `#version 300 es
in vec2 aG;
uniform vec4 uRect, uView, uCam, uScreen, uMap;
uniform float uZ, uFar;
uniform highp sampler2D uHeight;
out vec2 vP; out float vW;
void main() {
  vP = uRect.xy + aG * uRect.zw;
  float t = max(0., (textureLod(uHeight, (vP - uMap.xy) * uMap.zw, 0.).r * 255. - 96.) / 159.);
  float z = t * t * uZ;
  vec2 q = vP * uView.x + uView.yz - uScreen.xy;
  vec2 r = vec2(q.x * uCam.z - q.y * uCam.w, q.x * uCam.w + q.y * uCam.z);
  float D = uView.w, d = D - r.y * uCam.y - z * uCam.x, w = d / D;
  vec2 s = uScreen.xy * w + vec2(r.x, r.y * uCam.x - z * uCam.y);
  vW = w;
  gl_Position = vec4(s.x / uScreen.z * 2. - w, w - s.y / uScreen.w * 2., (d / uFar * 2. - 1.) * w, w);
}`;

const FS = `#version 300 es
precision highp float;
in vec2 vP; in float vW;
uniform highp sampler2D uShade, uHeight, uCoast, uWin, uA, uB;
uniform vec4 uMap, uRectA, uRectB;
uniform vec3 cShallow, cDeep, cLow, cHigh, cPeak, cVoid, cLine;
uniform float uMix, uNoise, uSplit, uRelief, uSoft, uCoastPx, uReady, uDark, uSeed;
out vec4 o;
float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float vnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}
vec4 paintAt(sampler2D s, vec4 r) {
  vec2 u = (vP - r.xy) / r.zw;
  return u.x < 0. || u.y < 0. || u.x > 1. || u.y > 1. ? vec4(0) : texture(s, u);
}
void main() {
  vec2 uv = (vP - uMap.xy) * uMap.zw;
  float c = texture(uCoast, uv).r * 255. / 127. - 128. / 127.;
  float d = uSoft * c / max(.004, 1. - abs(c));
  float fw = max(fwidth(d), 1e-4), land = smoothstep(-fw * .75, fw * .75, d);
  float H = texture(uHeight, uv).r * 255.;
  float up = clamp((H - 96.) / 159., 0., 1.), down = clamp(1. - H / 95., 0., 1.);
  float win = texture(uWin, uv).r;
  vec2 e = min(uv, 1. - uv);
  float edge = smoothstep(0., .07, min(e.x, e.y));

  vec4 a = paintAt(uA, uRectA), b = paintAt(uB, uRectB), p;
  if (uSplit >= 0.) p = gl_FragCoord.x < uSplit ? a : b;
  else {
    float n = uNoise > 0. ? vnoise(vP * .035 + uSeed) * .6 + vnoise(vP * .13 + uSeed) * .28 + vnoise(vP * .5) * .12 : .5;
    p = mix(a, b, uNoise > 0. ? smoothstep(n - .1, n + .1, uMix * 1.2 - .1) : uMix);
  }
  if (uReady < .5) { land = p.a; up = 0.; down = .3; d = -1e3; fw = 1.; edge = 1.; } // no terrain yet
  p *= win;

  vec3 ground = mix(cLow, cHigh, smoothstep(.12, .7, up));
  ground = mix(ground, cPeak, smoothstep(.72, .98, up) * .8);
  vec3 col = mix(ground, (p.a > 0. ? p.rgb / p.a : p.rgb) * mix(vec3(1), ground / cLow, .5), p.a);

  vec3 sea = mix(cShallow, cDeep, smoothstep(0., .95, down));
  // water lines along the shore, as engravers drew them
  float sd = -d / uCoastPx * 1., wl = 0.;
  float px = max(fw / uCoastPx, .6);
  wl += (1. - smoothstep(.0, px, abs(sd - 4.))) * .5;
  wl += (1. - smoothstep(.0, px, abs(sd - 9.))) * .32;
  wl += (1. - smoothstep(.0, px, abs(sd - 15.5))) * .18;
  sea = mix(sea, cLine, wl * step(0., sd));

  float s = (texture(uShade, uv).r - .5) * 2.;
  s = clamp(s * uRelief * mix(.5, 1., land), -1., 1.);
  col = mix(sea, col, land);
  col = s < 0. ? col * (1. + s * vec3(.84, .76, .64)) : mix(col, mix(vec3(1., .985, .94), vec3(.72, .78, .8), uDark), s * mix(.55, .3, uDark));
  // a fine dark line where the land meets the water
  col = mix(col, col * mix(.62, .5, uDark), (1. - smoothstep(0., 1.15, abs(d) / fw)) * .75);
  col = mix(cVoid, col, mix(.34, 1., win) * edge);
  o = vec4(col, 1);
}`;

const GRID = 200; // cells each way; fits 16-bit indices
const D = 1.5; // camera distance in map heights: a field of view of about 37°

export class Ground {
  constructor(canvas) {
    this.canvas = canvas;
    this.cam = { W: 1, H: 1, dpr: 1, k: 1, x: 0, y: 0, cx: .5, cy: .5, pitch: 0, bearing: 0 };
    this.map = null; // map px -> image uv
    this.z = null; // heights for the CPU: labels stand on the terrain
    this.paint = [null, null];
    this.mix = 1; this.noise = 0; this.split = -1; this.seed = 0;
    const gl = this.gl = canvas.getContext("webgl2", { antialias: true, alpha: false, powerPreference: "high-performance" });
    if (gl) {
      this.init();
      canvas.addEventListener("webglcontextlost", e => { e.preventDefault(); this.lost = true; });
      canvas.addEventListener("webglcontextrestored", () => { this.lost = false; this.init(); this.upload(); if (this.onrestore) this.onrestore(); });
    } else this.ctx = canvas.getContext("2d");
  }
  get can3d() { return !!this.gl && !!this.z; }

  init() {
    const gl = this.gl, prog = gl.createProgram();
    for (const [type, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) {
      const s = gl.createShader(type);
      gl.shaderSource(s, src);
      gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(s));
      gl.attachShader(prog, s);
    }
    gl.linkProgram(prog);
    gl.useProgram(prog);
    this.u = new Proxy({}, { get: (o, n) => n in o ? o[n] : (o[n] = gl.getUniformLocation(prog, n)) });
    const g = new Float32Array((GRID + 1) ** 2 * 2), ix = new Uint16Array(GRID * GRID * 6);
    for (let j = 0, i = 0; j <= GRID; j++) for (let x = 0; x <= GRID; x++) { g[i++] = x / GRID; g[i++] = j / GRID; }
    for (let j = 0, i = 0; j < GRID; j++) for (let x = 0; x < GRID; x++) {
      const v = j * (GRID + 1) + x;
      ix.set([v, v + 1, v + GRID + 1, v + 1, v + GRID + 2, v + GRID + 1], i);
      i += 6;
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, g, gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(prog, "aG");
    gl.enableVertexAttribArray(loc);
    gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW);
    gl.enable(gl.DEPTH_TEST);
    this.aniso = gl.getExtension("EXT_texture_filter_anisotropic");
    this.maxTex = Math.min(4096, gl.getParameter(gl.MAX_TEXTURE_SIZE));
    // units: 0 shade, 1 height, 2 coast, 3 window, 4 and 5 the two paintings; flat stand-ins until the images are in
    this.tex = [128, 96, 255, 255, 0, 0].map((v, i) => {
      const t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE0 + i);
      gl.bindTexture(gl.TEXTURE_2D, t);
      for (const a of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, a, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([v, v, v, i > 3 ? 0 : 255]));
      return t;
    });
    ["uShade", "uHeight", "uCoast", "uWin", "uA", "uB"].forEach((n, i) => gl.uniform1i(this.u[n], i));
  }

  // fetches the baked images; the map draws without them until they are in. lite: which of them ("shade", "coast") to
  // take in their light versions, which do for the whole region in view; sharpen() then brings the full ones
  async load(dir, lite = []) {
    const get = async f => {
      const r = await fetch(`${dir}/${f}`);
      if (!r.ok) throw new Error(`${f}: HTTP ${r.status}`);
      return r;
    };
    const image = this.image = async f => {
      const blob = await (await get(`${f}.webp`)).blob();
      try { return await createImageBitmap(blob, { colorSpaceConversion: "none", premultiplyAlpha: "none" }); } catch (e) { return createImageBitmap(blob); }
    };
    const first = f => image(lite.includes(f) ? `${f}-lite` : f);
    const [meta, shade, height, coast] = await Promise.all([get("relief.json").then(r => r.json()), first("shade"), image("height"), first("coast")]);
    this.blurred = lite.slice();
    this.meta = meta;
    this.images = [shade, height, coast];
    const c = document.createElement("canvas");
    [c.width, c.height] = [height.width, height.height];
    const cx = c.getContext("2d", { willReadFrequently: true });
    cx.drawImage(height, 0, 0);
    const px = cx.getImageData(0, 0, c.width, c.height).data, z = new Float32Array(c.width * c.height), wet = new Uint8Array(z.length);
    for (let i = 0; i < z.length; i++) { const t = Math.max(0, (px[i * 4] - 96) / 159); z[i] = t * t; wet[i] = px[i * 4] < 95 ? 1 : 0; }
    this.z = { a: z, wet, w: c.width, h: c.height };
    this.upload();
  }
  // the full images in place of the light ones, once the reader is close enough to see the difference
  async sharpen() {
    if (!this.blurred || !this.blurred.length) return;
    const list = this.blurred;
    this.blurred = null;
    await Promise.all(list.map(async f => {
      try { this.images[f === "shade" ? 0 : 2] = await this.image(f); } catch (e) { console.warn("terrain detail not loaded:", e); }
    }));
    this.upload();
    if (this.onsharp) this.onsharp();
  }
  upload() {
    const gl = this.gl;
    if (!gl || !this.images) return;
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    this.images.forEach((img, i) => {
      gl.activeTexture(gl.TEXTURE0 + i);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.R8, gl.RED, gl.UNSIGNED_BYTE, img);
      if (i === 0) {
        gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        if (this.aniso) gl.texParameterf(gl.TEXTURE_2D, this.aniso.TEXTURE_MAX_ANISOTROPY_EXT, 4);
      }
    });
    if (this.win) this.setWindow(this.win);
  }

  // is this point of the map (map px) sea? unknown until the terrain is in
  sea(x, y) {
    if (!this.map || !this.z) return true;
    const i = Math.floor((x - this.map[0]) * this.map[2] * this.z.w), j = Math.floor((y - this.map[1]) * this.map[3] * this.z.h);
    return i >= 0 && j >= 0 && i < this.z.w && j < this.z.h && !!this.z.wet[j * this.z.w + i];
  }
  // where the images lie on the map: proj is the fitted d3 projection
  place(proj) {
    if (!this.meta) return;
    const [[lo0, la0, u0, v0], [lo1, la1, u1, v1]] = this.meta.anchors, [x0, y0] = proj([lo0, la0]), [x1, y1] = proj([lo1, la1]);
    const sx = (u1 - u0) / (x1 - x0), sy = (v1 - v0) / (y1 - y0);
    this.map = [x0 - u0 / sx, y0 - v0 / sy, sx, sy];
    this.kmPerPx = this.meta.km * sx; // at zoom 1
  }
  // the data's window as a soft-edged mask: outline is a Path2D in map px
  setWindow(outline) {
    this.win = outline;
    if (!this.gl || !this.map) return;
    const w = 512, h = Math.round(w * this.meta.aspect), [ox, oy, sx, sy] = this.map, c = document.createElement("canvas");
    [c.width, c.height] = [w, h];
    const x = c.getContext("2d", { willReadFrequently: true });
    x.setTransform(sx * w, 0, 0, sy * h, -ox * sx * w, -oy * sy * h);
    x.fillStyle = "#fff";
    x.fill(outline);
    const px = x.getImageData(0, 0, w, h).data;
    let a = Float32Array.from({ length: w * h }, (_, i) => px[i * 4 + 3]);
    const R = 9;
    for (let pass = 0; pass < 2; pass++) for (const [n, m, sn, sm] of [[h, w, w, 1], [w, h, 1, w]]) {
      const b = new Float32Array(w * h);
      for (let j = 0; j < n; j++) {
        let sum = 0;
        for (let i = -R; i < m; i++) {
          if (i + R < m) sum += a[j * sn + (i + R) * sm];
          if (i - R - 1 >= 0) sum -= a[j * sn + (i - R - 1) * sm];
          if (i >= 0) b[j * sn + i * sm] = sum / (2 * R + 1);
        }
      }
      a = b;
    }
    // the blur straddles the outline; start the fade inside it, so nothing is painted past the data's edge
    const out = Uint8Array.from(a, v => 255 * Math.min(1, Math.max(0, (v / 255 - .5) * 2)) ** .8);
    const gl = this.gl;
    gl.activeTexture(gl.TEXTURE3);
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.R8, w, h, 0, gl.RED, gl.UNSIGNED_BYTE, out);
  }

  // slot 0 is the old (or left) painting, 1 the new (or right) one; rect: the map px it covers [x, y, w, h]
  setPaint(slot, canvas, rect) {
    this.paint[slot] = { canvas, rect };
    const gl = this.gl;
    if (!gl || this.lost) return;
    gl.activeTexture(gl.TEXTURE4 + slot);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, canvas);
    const mip = this.cam.pitch > .02;
    if (mip) gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
    if (this.aniso) gl.texParameterf(gl.TEXTURE_2D, this.aniso.TEXTURE_MAX_ANISOTROPY_EXT, mip ? 8 : 1);
  }
  swap() { // the new painting becomes the old one
    this.paint.reverse();
    const gl = this.gl;
    if (!gl) return;
    this.tex.push(this.tex.splice(4, 1)[0]);
    [4, 5].forEach(i => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, this.tex[i]); });
  }

  // ---------- camera ----------
  // map px of height for z = 1: mountains are exaggerated more when the whole region is in view
  get zScale() {
    if (!this.z || !this.map) return 0;
    const tilt = Math.min(1, this.cam.pitch / .5);
    return 6.5 / this.kmPerPx * 30 / Math.max(1, this.cam.k) ** .55 * tilt;
  }
  heightAt(px, py) { // 0..1, squared scale as in the images
    if (!this.z || !this.map) return 0;
    const { a, w, h } = this.z, [ox, oy, sx, sy] = this.map;
    const u = Math.max(0, Math.min(w - 1.001, (px - ox) * sx * w - .5)), v = Math.max(0, Math.min(h - 1.001, (py - oy) * sy * h - .5));
    const i = u | 0, j = v | 0, f = u - i, g = v - j, n = j * w + i;
    return (a[n] * (1 - f) + a[n + 1] * f) * (1 - g) + (a[n + w] * (1 - f) + a[n + w + 1] * f) * g;
  }
  // map px -> [screen x, screen y, scale against the centre]
  project(px, py) {
    const c = this.cam;
    if (c.pitch < 1e-3 && Math.abs(c.bearing) < 1e-3) return [px * c.k + c.x, py * c.k + c.y, 1];
    const qx = px * c.k + c.x - c.cx, qy = py * c.k + c.y - c.cy, cb = Math.cos(c.bearing), sb = Math.sin(c.bearing), cp = Math.cos(c.pitch), sp = Math.sin(c.pitch);
    const X = qx * cb - qy * sb, Y = qx * sb + qy * cb, z = this.heightAt(px, py) * this.zScale * c.k, dist = D * c.H, d = dist - Y * sp - z * cp;
    if (d < dist * .05) return [-1e5, -1e5, 0];
    return [c.cx + X * dist / d, c.cy + (Y * cp - z * sp) * dist / d, dist / d];
  }
  // screen -> map px on the terrain
  unproject(sx, sy) {
    const c = this.cam;
    if (c.pitch < 1e-3 && Math.abs(c.bearing) < 1e-3) return [(sx - c.x) / c.k, (sy - c.y) / c.k];
    const cb = Math.cos(c.bearing), sb = Math.sin(c.bearing), cp = Math.cos(c.pitch), sp = Math.sin(c.pitch), dist = D * c.H;
    const ex = sx - c.cx, ey = sy - c.cy;
    let z = 0, p;
    for (let i = 0; i < 4; i++) { // the height depends on the place and the place on the height: a few rounds settle it
      const Y = (ey * (dist - z * cp) + z * sp * dist) / (dist * cp + ey * sp), X = ex * (dist - Y * sp - z * cp) / dist;
      const qx = X * cb + Y * sb, qy = -X * sb + Y * cb;
      p = [(qx + c.cx - c.x) / c.k, (qy + c.cy - c.y) / c.k];
      if (!c.pitch) break;
      z = this.heightAt(...p) * this.zScale * c.k;
    }
    return p;
  }
  // the part of the map in view, in map px: [x0, y0, x1, y1]
  visible() {
    const c = this.cam, keep = this.z;
    this.z = null; // on the flat ground, which bounds what the terrain can show closely enough
    const ps = [[0, 0], [c.W, 0], [0, c.H], [c.W, c.H]].map(p => this.unproject(...p));
    this.z = keep;
    const xs = ps.map(p => p[0]), ys = ps.map(p => p[1]), low = this.zScale * .8; // room for peaks below the lower edge
    return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys) + low];
  }

  theme(colors, dark) { this.colors = colors; this.dark = dark; } // colours as [r, g, b] in 0..1

  render() {
    const c = this.cam, gl = this.gl, w = Math.round(c.W * c.dpr), h = Math.round(c.H * c.dpr), cv = this.canvas;
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    if (!gl) return this.renderFlat();
    if (this.lost || !this.colors) return;
    const u = this.u;
    gl.viewport(0, 0, w, h);
    const v = this.colors.cVoid;
    gl.clearColor(v[0], v[1], v[2], 1);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    let [x0, y0, x1, y1] = this.visible();
    // the grid is laid in steps that stay put while the map moves, so the terrain does not swim under it
    const cell = 2 ** Math.ceil(Math.log2(Math.max(x1 - x0, y1 - y0) * 1.04 / (GRID - 2)));
    x0 = Math.floor(x0 / cell) * cell; y0 = Math.floor(y0 / cell) * cell;
    const map = this.map || [0, 0, 1e-6, 1e-6];
    gl.uniform4f(u.uRect, x0, y0, cell * GRID, cell * GRID);
    gl.uniform4f(u.uView, c.k, c.x, c.y, D * c.H);
    gl.uniform4f(u.uCam, Math.cos(c.pitch), Math.sin(c.pitch), Math.cos(c.bearing), Math.sin(c.bearing));
    gl.uniform4f(u.uScreen, c.cx, c.cy, c.W, c.H);
    gl.uniform4f(u.uMap, ...map);
    gl.uniform1f(u.uZ, this.zScale * c.k);
    gl.uniform1f(u.uFar, D * c.H * 6);
    gl.uniform1f(u.uSoft, this.meta ? this.meta.sdfSoft : 16);
    gl.uniform1f(u.uCoastPx, this.meta ? map[2] * this.meta.coastWidth / c.k : 1); // coast px per screen px
    gl.uniform1f(u.uRelief, 1.25 + .35 * Math.min(1, c.pitch / .6));
    gl.uniform1f(u.uMix, this.mix);
    gl.uniform1f(u.uNoise, this.noise);
    gl.uniform1f(u.uSeed, this.seed);
    gl.uniform1f(u.uSplit, this.split < 0 ? -1 : this.split * c.dpr);
    gl.uniform1f(u.uDark, this.dark ? 1 : 0);
    gl.uniform1f(u.uReady, this.map ? 1 : 0);
    for (const n in this.colors) gl.uniform3f(u[n], ...this.colors[n]);
    ["uRectA", "uRectB"].forEach((n, i) => gl.uniform4f(u[n], ...(this.paint[i] ? this.paint[i].rect : [0, 0, 1, 1])));
    gl.drawElements(gl.TRIANGLES, GRID * GRID * 6, gl.UNSIGNED_SHORT, 0);
  }
  renderFlat() { // no WebGL 2: the paint itself on a plain sea
    const c = this.cam, x = this.ctx, css = a => `rgb(${a.map(v => Math.round(v * 255))})`;
    x.setTransform(c.dpr, 0, 0, c.dpr, 0, 0);
    x.fillStyle = css(this.colors.cShallow);
    x.fillRect(0, 0, c.W, c.H);
    const put = (p, alpha, clip) => {
      if (!p || alpha <= 0) return;
      x.save();
      if (clip) { x.beginPath(); x.rect(...clip); x.clip(); }
      x.globalAlpha = alpha;
      const [rx, ry, rw, rh] = p.rect;
      x.drawImage(p.canvas, rx * c.k + c.x, ry * c.k + c.y, rw * c.k, rh * c.k);
      x.restore();
    };
    if (this.split >= 0) { put(this.paint[0], 1, [0, 0, this.split, c.H]); put(this.paint[1], 1, [this.split, 0, c.W, c.H]); }
    else { put(this.paint[0], 1 - this.mix); put(this.paint[1], this.mix); }
  }
}

// ---------- paint ----------
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
export const blend = (a, b, t) => { const p = rgb(a), q = rgb(b); return "#" + p.map((v, i) => Math.round(v + (q[i] - v) * t).toString(16).padStart(2, "0")).join(""); };

// Paints a snapshot on ctx. view: { rect: [x, y, w, h] in map px, res: canvas px per map px, px: canvas px per screen px }
// scene: {
//   lands: [{ d: Path2D, b: [[x0, y0], [x1, y1]], kind: "state" | "people" | "none", fill, edge, vassal, on }],
//   borders, chosen, modern: Path2D or null,  changes: [{ d, hot }],
//   rivers: [{ d, w }], colors: { river, border, ink, hatch }, reach: how far land colour runs past the drawn coast, map px,
//   coast: the shader will cut the paint at the shore }
export function paintScene(ctx, scene, view) {
  const { rect: [rx, ry, rw, rh], res, px } = view, W = ctx.canvas.width, H = ctx.canvas.height, lw = n => n * px / res;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = "source-over";
  ctx.globalAlpha = 1;
  ctx.clearRect(0, 0, W, H);
  ctx.setTransform(res, 0, 0, res, -rx * res, -ry * res);
  ctx.lineJoin = ctx.lineCap = "round";
  const inView = f => f.b[1][0] > rx - 20 && f.b[0][0] < rx + rw + 20 && f.b[1][1] > ry - 20 && f.b[0][1] < ry + rh + 20;
  const lands = scene.lands.filter(inView);
  if (scene.coast) for (const f of lands) if (f.kind !== "none") {
    ctx.strokeStyle = f.kind === "people" ? f.fill : f.edge;
    ctx.lineWidth = scene.reach * 2;
    ctx.stroke(f.d);
  }
  for (const f of lands) {
    if (f.kind === "none") ctx.globalCompositeOperation = scene.coast ? "destination-out" : "source-over";
    ctx.fillStyle = f.fill;
    ctx.fill(f.d);
    ctx.globalCompositeOperation = "source-over";
    // close the hairline between neighbours
    if (f.kind !== "none") { ctx.strokeStyle = f.fill; ctx.lineWidth = lw(.6); ctx.stroke(f.d); }
  }
  // a band of stronger colour inside each border, as on hand-coloured maps
  for (const f of lands) {
    if (f.kind !== "state") continue;
    ctx.save();
    ctx.clip(f.d);
    ctx.strokeStyle = f.edge;
    if (f.vassal) ctx.setLineDash([lw(9), lw(6)]);
    for (const [n, a] of f.on ? [[26, .34], [15, .5], [6, .8]] : f.vassal ? [[7, .75]] : [[20, .22], [11, .38], [4.5, .7]]) {
      ctx.globalAlpha = a;
      ctx.lineWidth = lw(n);
      ctx.stroke(f.d);
    }
    ctx.restore();
  }
  ctx.strokeStyle = scene.colors.river;
  for (const r of scene.rivers) { ctx.lineWidth = lw(r.w); ctx.stroke(r.d); }
  if (scene.borders) { ctx.strokeStyle = scene.colors.border; ctx.lineWidth = lw(.8); ctx.stroke(scene.borders); }
  if (scene.changes.length) {
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    const gap = Math.max(4, Math.round(7 * px)), t = document.createElement("canvas"), x = t.getContext("2d");
    t.width = t.height = gap;
    x.strokeStyle = scene.colors.hatch;
    x.lineWidth = Math.max(1, px * .9);
    x.beginPath();
    for (const o of [-gap, 0, gap]) { x.moveTo(o - 1, gap + 1); x.lineTo(o + gap + 1, -1); }
    x.stroke();
    const pat = ctx.createPattern(t, "repeat");
    pat.setTransform(new DOMMatrix([1 / res, 0, 0, 1 / res, rx, ry]));
    ctx.restore();
    for (const c of scene.changes) {
      ctx.fillStyle = pat;
      ctx.fill(c.d);
      if (c.hot) { ctx.strokeStyle = scene.colors.ink; ctx.lineWidth = lw(2.4); ctx.stroke(c.d); }
    }
  }
  if (scene.chosen) { ctx.strokeStyle = scene.colors.ink; ctx.lineWidth = lw(1.6); ctx.stroke(scene.chosen); }
  if (scene.modern) {
    ctx.save();
    ctx.setLineDash([lw(5), lw(4)]);
    ctx.lineCap = "butt";
    ctx.globalAlpha = .7;
    ctx.strokeStyle = scene.colors.ink;
    ctx.lineWidth = lw(1);
    ctx.stroke(scene.modern);
    ctx.restore();
  }
}

// Long straight stretches in the source's old borders are guesses, not surveyed lines. They are drawn with a slight
// natural irregularity: midpoints move sideways by a few km, never more than about 20, the same way every time.
// arcs: absolute [lon, lat] points; old(i): whether arc i belongs only to snapshots from before surveyed borders
export function roughen(arcs, old) {
  const rnd = (a, b) => { const s = Math.sin(a[0] * 127.1 + a[1] * 311.7 + b[0] * 269.5 + b[1] * 183.3) * 43758.5453; return (s - Math.floor(s)) * 2 - 1; };
  const split = (a, b, out) => {
    const kx = Math.cos((a[1] + b[1]) * Math.PI / 360), dx = (b[0] - a[0]) * kx, dy = b[1] - a[1], len = Math.hypot(dx, dy);
    if (len < .42) return;
    // the same whichever way the arc runs
    const flip = a[0] > b[0] || (a[0] === b[0] && a[1] > b[1]), r = flip ? -rnd(b, a) : rnd(a, b), off = Math.min(.2, len * .085) * r / len;
    const m = [(a[0] + b[0]) / 2 - dy * off / kx, (a[1] + b[1]) / 2 + dx * off];
    split(a, m, out);
    out.push(m);
    split(m, b, out);
  };
  return arcs.map((arc, i) => {
    if (!old(i)) return arc;
    const out = [arc[0]];
    for (let j = 1; j < arc.length; j++) { split(arc[j - 1], arc[j], out); out.push(arc[j]); }
    return out;
  });
}
