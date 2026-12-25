"""The small maps on the stories' plain pages: one picture for each step, drawn from borders.json as the atlas draws it.

    read/maps/<region>/<chapter>-<step>.svg

A picture holds no words, so all languages share it; build_pages.py lays the names over it (place). Each file begins with
a comment that says what it was drawn from and where names can stand. A picture is drawn again only when that has changed."""
import bisect, hashlib, json, math, os, re
from collections import defaultdict

import topopack

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1264, 790          # the picture's units, two to a CSS pixel in the page's column
WIDE, NARROW = 632, 339   # the widths in CSS pixels at which names must not collide: the full column, and a phone
MARGIN = 16               # outlines are kept this far outside the frame, so that the cut does not show
CELL = 16                 # the grid on which places for names are sought


def load(path):
    with open(f"{ROOT}/{path}", encoding="utf-8") as f:
        return json.load(f)


def blend(a, b, t):
    p, q = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return "#" + "".join(f"{round(v + (w - v) * t):02x}" for v, w in zip(p, q))


def hash31(s):
    """index.html's hash(), which picks the tone of a state without a colour of its own"""
    h = 0
    for ch in s:
        h = (h * 31 + ord(ch)) & 0xffffffff
    return abs(h - (1 << 32) if h >> 31 else h)


def css_colours():
    """the light and the dark values of atlas.css's map colours"""
    css = open(f"{ROOT}/css/atlas.css", encoding="utf-8").read()
    sets = [dict(re.findall(r"--(g-shallow|g-low|g-void|people|river|accent|n\d): (#[0-9a-f]{6})", block)) for block in re.findall(r":root[^{]*\{([^}]*--g-low[^}]*)\}", css)]
    return sets[0], sets[1]


def projector(spec):
    """the two conic projections of d3-geo that the regions use; y grows downwards, as on the screen"""
    p0, p1 = (math.radians(p) for p in spec["parallels"])
    turn, tan = spec["rotate"][0], lambda p: math.tan((math.pi / 2 + p) / 2)
    if spec["type"] == "ConicConformal":
        n = math.log(math.cos(p0) / math.cos(p1)) / math.log(tan(p1) / tan(p0))
        k = math.cos(p0) * tan(p0) ** n / n
        r = lambda lat: k / tan(math.radians(lat)) ** n
    elif spec["type"] == "ConicEqualArea":
        n = (math.sin(p0) + math.sin(p1)) / 2
        c = 1 + math.sin(p0) * (2 * n - math.sin(p0))
        r = lambda lat: math.sqrt(c - 2 * n * math.sin(math.radians(lat))) / n
    else:
        raise SystemExit(f"step_maps.py does not know the projection {spec['type']}")
    return lambda lon, lat: ((d := r(lat)) * math.sin(a := n * math.radians(lon + turn)), d * math.cos(a) * 1.0)


def simplify(pts, tol):
    """Douglas-Peucker, on one arc at a time, so that neighbours keep the same border"""
    keep, stack = [False] * len(pts), [(0, len(pts) - 1)]
    keep[0] = keep[-1] = True
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        (ax, ay), (bx, by) = pts[a], pts[b]
        dx, dy = bx - ax, by - ay
        d2, far, at = dx * dx + dy * dy, tol * tol, 0
        for i in range(a + 1, b):
            x, y = pts[i][0] - ax, pts[i][1] - ay
            t = max(0, min(1, (x * dx + y * dy) / d2)) if d2 else 0
            e = (x - t * dx) ** 2 + (y - t * dy) ** 2
            if e > far:
                far, at = e, i
        if at:
            keep[at] = True
            stack += [(a, at), (at, b)]
    return [p for p, k in zip(pts, keep) if k]


def clip(ring):
    """a ring cut to the frame and its margin (Sutherland-Hodgman)"""
    for axis, limit, sign in ((0, -MARGIN, 1), (0, W + MARGIN, -1), (1, -MARGIN, 1), (1, H + MARGIN, -1)):
        out = []
        for i, q in enumerate(ring):
            p = ring[i - 1]
            pin, qin = (p[axis] - limit) * sign >= 0, (q[axis] - limit) * sign >= 0
            if pin != qin:
                t = (limit - p[axis]) / (q[axis] - p[axis])
                out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
            if qin:
                out.append(q)
        ring = out
        if len(ring) < 3:
            return []
    return ring


def path(rings, close="z"):
    """whole units are fine enough: half a CSS pixel"""
    out = []
    for ring in rings:
        pts = [(round(x), round(y)) for x, y in ring]
        pts = [p for i, p in enumerate(pts) if not i or p != pts[i - 1]]
        if len(pts) < (3 if close else 2):
            continue
        d = "l" + " ".join(f"{x1 - x0} {y1 - y0}" for (x0, y0), (x1, y1) in zip(pts, pts[1:]))
        out.append(f"M{pts[0][0]} {pts[0][1]}{d.replace(' -', '-')}{close}")
    return "".join(out)


class Region:
    def __init__(self, rid):
        self.id, self.rc = rid, load(f"regions/{rid}/region.json")
        self.events = {e[0]: (e[3], e[2]) for e in load(f"regions/{rid}/events.json")}
        self.raw = open(f"{ROOT}/regions/{rid}/borders.json", "rb").read()
        self.years = json.loads(re.search(rb'"years": ?(\[[^\]]*\])', self.raw).group(1))
        self.project = projector(self.rc["projection"])
        self.light, self.dark = css_colours()
        src = [self.raw, open(f"{ROOT}/regions/{rid}/physical.json", "rb").read(), open(os.path.abspath(__file__), "rb").read(),
               json.dumps([self.rc.get(k) for k in ("projection", "colours", "lineages")] + [self.light, self.dark]).encode()]
        self.base = hashlib.sha1(b"".join(hashlib.sha1(s).digest() for s in src)).hexdigest()
        self.topo = self.phys = None
        self.tones = {}

    def key(self, step):
        what = [step["y"], step["box"], step.get("hl"), [self.events.get(e) for e in step.get("ev", [])]]
        return hashlib.sha1((self.base + json.dumps(what)).encode()).hexdigest()[:16]

    def read(self):
        def arcs(t):
            (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
            out = []
            for a in t["arcs"]:
                x = y = 0
                pts = []
                for dx, dy in a:
                    x, y = x + dx, y + dy
                    pts.append((x * sx + tx, y * sy + ty))
                out.append(pts)
            return out
        self.topo = topopack.unpack(json.loads(self.raw)["topo"])
        self.arcs, self.flat = arcs(self.topo), {}
        self.phys = load(f"regions/{self.id}/physical.json")["topo"]
        self.water = [[self.project(*p) for p in a] for a in arcs(self.phys)]

    def arc(self, i):
        if i not in self.flat:
            self.flat[i] = [self.project(*p) for p in self.arcs[i]]
        return self.flat[i]

    def neutrals(self, y):
        """neighbours without a colour of their own take different tones, as in index.html (colorNeutrals)"""
        if y not in self.tones:
            gs = self.topo["objects"][f"s{y}"]["geometries"]
            at, near = defaultdict(set), defaultdict(set)
            for j, g in enumerate(gs):
                for a in flat(g.get("arcs", [])):
                    at[a if a >= 0 else ~a].add(j)
            for js in at.values():
                for j in js:
                    near[j] |= js - {j}
            tone = {}
            for j in sorted((j for j, g in enumerate(gs) if (not (p := g["properties"]).get("l") or p.get("c") == 1) and not p.get("p") and p["i"] != "_none"),
                            key=lambda j: -gs[j]["properties"]["a"]):
                used = {tone[k] for k in near[j] if k in tone}
                pref = hash31(gs[j]["properties"]["i"]) % 5
                tone[j] = next((c % 5 for c in range(pref, pref + 5) if c % 5 not in used), pref)
            self.tones[y] = tone
        return self.tones[y]

    def fill(self, p, tone, on, focus, c):
        """the paint of a state on flat land, as in index.html (sceneOf), but lighter: the names lie on it without a map's relief"""
        low = c["g-low"]
        if p["i"] == "_none":
            return low
        dark = c is self.dark
        own = self.rc.get("colours", {}).get(str(p.get("c"))) or (self.rc["lineages"].get(p.get("l")) if not p.get("c") else None)
        ink = c["people"] if p.get("p") else own[dark] if own else c[f"n{tone or 0}"]
        f = blend(ink, low, (.6 if p.get("v") else .36) if on else .55 if p.get("p") else .64 if p.get("v") else .42)
        return blend(f, low, .5) if focus and not on else f

    def draw(self, step):
        """the picture, and where the names of the states and events in it can stand"""
        if not self.topo:
            self.read()
        (x0, y0), (x1, y1) = step["box"]
        edge = [self.project(x0 + (x1 - x0) * t / 8, y) for t in range(9) for y in (y0, y1)] + [self.project(x, y0 + (y1 - y0) * t / 8) for t in range(9) for x in (x0, x1)]
        l, r, t, b = min(p[0] for p in edge), max(p[0] for p in edge), min(p[1] for p in edge), max(p[1] for p in edge)
        k = min(W / (r - l), H / (b - t))
        ox, oy = W / 2 - k * (l + r) / 2, H / 2 - k * (t + b) / 2
        # the data ends at the region's window: a frame that reaches over its edge is moved in a little
        (ww, ws), (we, wn) = self.rc["window"]
        side = {"s": [(ww + (we - ww) * i / 60, ws) for i in range(61)], "n": [(ww + (we - ww) * i / 60, wn) for i in range(61)],
                "w": [(ww, ws + (wn - ws) * i / 60) for i in range(61)], "e": [(we, ws + (wn - ws) * i / 60) for i in range(61)]}
        side = {q: [self.project(*p) for p in pts] for q, pts in side.items()}
        at = {q: [(x * k + ox, y * k + oy) for x, y in pts] for q, pts in side.items()}
        down = max([H - y for x, y in at["s"] if W * .2 < x < W * .8] + [0])
        up = max([y for x, y in at["n"] if W * .2 < x < W * .8] + [0])
        left = max([x for x, y in at["w"] if H * .2 < y < H * .8] + [0])
        right = max([W - x for x, y in at["e"] if H * .2 < y < H * .8] + [0])
        oy += 0 if up and down else min(down, H * .12) - min(up, H * .12)
        ox += 0 if left and right else min(right, W * .1) - min(left, W * .1)
        fit = lambda pts: [(x * k + ox, y * k + oy) for x, y in pts]
        sea = path([clip(fit(side["s"] + side["e"] + side["n"][::-1] + side["w"][::-1]))])
        cache = {}

        def line(i, arc=self.arc):
            if (arc, i) not in cache:
                cache[arc, i] = simplify(fit(arc(i)), 1.4)
            return cache[arc, i]

        def ring(ids, arc=self.arc):
            out = []
            for i in ids:
                out += (line(i, arc) if i >= 0 else line(~i, arc)[::-1])[:-1]
            return clip(out)

        year = max((y for y in self.years if y <= step["y"]), default=self.years[0])
        gs, tone, hl = self.topo["objects"][f"s{year}"]["geometries"], self.neutrals(year), set(step.get("hl") or [])
        paints, land, spots = {}, [], []
        for j, g in enumerate(gs):
            if not g.get("arcs"):
                continue
            p = g["properties"]
            polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]
            rings = [q for poly in polys for ids in poly if (q := ring(ids))]
            d = path(rings)
            if not d:
                continue
            on = bool(hl) and (p.get("l") in hl or p["i"] in hl)
            pair = tuple(self.fill(p, tone.get(j), on, bool(hl), c) for c in (self.light, self.dark))
            land.append((on, paints.setdefault(pair, f"p{len(paints)}"), d))
            if p["i"] != "_none" and (s := room(rings)):
                spots.append([p["n"], *s, int(on), int(bool(p.get("p")))])
        waters = lambda i: self.water[i]
        lakes = path([q for g in self.phys["objects"]["lakes"]["geometries"] for poly in ([g["arcs"]] if g["type"] == "Polygon" else g["arcs"]) for ids in poly[:1] if (q := ring(ids, waters))])
        rivers = path([run for g in self.phys["objects"]["rivers"]["geometries"] if g["properties"]["r"] <= 5
                       for ids in (g["arcs"] if g["type"] == "MultiLineString" else [g["arcs"]]) for i in ids for run in within(line(i if i >= 0 else ~i, waters))], "")
        dots = [[e, *(round(v) for v in fit([self.project(*self.events[e])])[0])] for e in step.get("ev", []) if self.events.get(e)]
        dots = [q for q in dots if 0 < q[1] < W and 0 < q[2] < H]
        styles = "".join(f".{c}{{fill:{a}}}" for (a, _), c in paints.items()), "".join(f".{c}{{fill:{b}}}" for (_, b), c in paints.items())
        base = lambda c, line: f"svg{{background:{c['g-void']}}}path{{stroke:{line};stroke-width:1.5;stroke-linejoin:round}}.w{{fill:{c['g-shallow']};stroke:none}}.r{{fill:none;stroke:{c['river']};stroke-width:2;opacity:.6}}circle{{fill:{c['accent']};stroke:{c['g-low']};stroke-width:4}}"
        head = json.dumps({"key": self.key(step), "spots": sorted(spots, key=lambda s: (-s[5], s[6], -s[3])), "dots": dots}, ensure_ascii=False, separators=(",", ":"))
        body = f'<path class="w" d="{sea}"/>' + "".join(f'<path class="{c}" d="{d}"/>' for _, c, d in sorted(land, key=lambda v: v[0]))
        body += (f'<path class="w" d="{lakes}"/>' if lakes else "") + (f'<path class="r" d="{rivers}"/>' if rivers else "") + "".join(f'<circle cx="{x}" cy="{y}" r="9"/>' for _, x, y in dots)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><!--{head.replace("--", "- -")}-->\n<style>{base(self.light, "#8d7c66")}{styles[0]}'
                f'@media(prefers-color-scheme:dark){{{base(self.dark, "#161f22")}{styles[1]}}}</style>{body}</svg>\n')

    def step(self, chapter, n, step):
        """the path and text of a step's picture, as it is on disk while it is still right"""
        file = f"read/maps/{self.id}/{chapter}-{n}.svg"
        if os.path.exists(f"{ROOT}/{file}"):
            text = open(f"{ROOT}/{file}", encoding="utf-8").read()
            if f'"key":"{self.key(step)}"' in text[:200]:
                return file, text
        return file, self.draw(step)


def flat(v):
    for x in v:
        if isinstance(x, list):
            yield from flat(x)
        else:
            yield x


def within(pts):
    """the stretches of a line that are in the frame"""
    out, run = [], []
    for i, (x, y) in enumerate(pts):
        if -MARGIN < x < W + MARGIN and -MARGIN < y < H + MARGIN:
            run += pts[i - 1:i] * (not run and i > 0)
            run.append((x, y))
        elif run:
            out.append(run + [(x, y)])
            run = []
    return out + [run] * (len(run) > 1)


def room(rings):
    """[x, y, area in view, width there]: the roomiest place for a name in the part of a state that is in the picture"""
    rows = {}
    for r in range(H // CELL):
        y, xs = (r + .5) * CELL, []
        for ring in rings:
            for i, (bx, by) in enumerate(ring):
                ax, ay = ring[i - 1]
                if (ay <= y) != (by <= y):
                    xs.append(ax + (y - ay) * (bx - ax) / (by - ay))
        xs.sort()
        rows[r] = [(max(a, 0), min(b, W)) for a, b in zip(xs[::2], xs[1::2]) if min(b, W) - max(a, 0) > 0]
    area = sum(b - a for runs in rows.values() for a, b in runs) * CELL
    if area < 500:
        return None
    best = None
    for r, runs in rows.items():
        for a, b in runs:
            for x in {(a + b) / 2, *(c * CELL * 4 for c in range(int(a // (CELL * 4)) + 1, int(b // (CELL * 4)) + 1))}:
                # how far a box three times as wide as high can grow here
                h = 0
                while h < 12 and all(any(p <= x - 1.5 * CELL * (h + .5) and q >= x + 1.5 * CELL * (h + .5) for p, q in rows.get(s, ())) for s in (r - h // 2, r + (h + 1) // 2)):
                    h += 1
                if best and h < best[0][0]:
                    continue
                reach = [next((n for n in range(1, 40) if not any(p <= x <= q for p, q in rows.get(r + d * n, ()))), 40) for d in (-1, 1)]
                score = (h, min(reach), -abs(x - (a + b) / 2))
                if not best or score > best[0]:
                    best = score, x, (r + .5) * CELL, b - a, min(x - a, b - x) * 2
    return [round(best[1]), round(best[2]), round(area), round(max(best[4], best[3] * .7 if best[0][0] < 2 else best[4]))]


def text_width(s, size):
    """a rough width in CSS pixels: Chinese characters are square, Latin letters about half as wide"""
    return sum(1 if ord(c) > 0x2e80 else .31 if c in " .,'iljtfrI·" else .62 if c.isupper() or c in "mw" else .52 for c in s) * size


def place(svg, names, titles):
    """The names for one language: [text, class, left %, top %]. A name stands only where it covers no other, on the full
    column and, unless its class has "w", on a phone too. names(key): the forms a state's name can take; titles: the events'."""
    head = json.loads(re.search(r"<!--(.*?)-->", svg).group(1).replace("- -", "--"))
    taken, out = {WIDE: [], NARROW: []}, []
    for w in taken:
        for _, x, y in head["dots"]:
            x, y = x * w / W, y * w / W
            taken[w].append((x - 6, y - 6, x + 6, y + 6))

    def fits(w, x, y, width, size, anchor=0):
        cx, cy = x * w / W + anchor * (width / 2 + 9), y * w / W
        b = (cx - width / 2 - 2, cy - size * .62, cx + width / 2 + 2, cy + size * .62)
        if b[0] < 0 or b[2] > w or b[1] < 0 or b[3] > w * H / W or any(q[0] < b[2] and b[0] < q[2] and q[1] < b[3] and b[1] < q[3] for q in taken[w]):
            return None
        return b

    def put(options):
        """the first option free at both widths, else the first free on the full column"""
        for need in ((WIDE, NARROW), (WIDE,)):
            for text, kind, x, y, size, anchor in options:
                width = text_width(text, size) * 1.04
                boxes = {w: fits(w, x, y, width, size, anchor) for w in need}
                if all(boxes.values()):
                    for w, b in boxes.items():
                        taken[w].append(b)
                    out.append([text, kind + ("" if NARROW in need else " w"), round(x / W * 100, 1), round(y / H * 100, 1)])
                    return True
        return False

    spots = head["spots"]
    lead, rest = [s for s in spots if s[5]], [s for s in spots if not s[5]]
    for s in lead:
        put([(t, "on", s[1], s[2] + dy, 14, 0) for dy in (0, -30, 30, 60, -60) for t in names(s[0])])
    for e, x, y in head["dots"]:
        if titles.get(e):
            put([(titles[e], "ev " + side, x, y, 12, a) for side, a in (("r", 1), ("l", -1))])
    shown = 0
    for key, x, y, area, width, _, people in rest:
        if shown < 9 and area > W * H * (.012 if not people else .03):
            shown += put([(t, "of" if not people else "of pe", x, y, 12, 0) for t in names(key) if text_width(t, 12) * 2 < width * 1.25])
    return out
