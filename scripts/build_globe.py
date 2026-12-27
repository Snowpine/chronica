"""Build the data of the opening globe from the regions: globe/atlas.json and globe/text.<lang>.json.

usage: python3 scripts/build_globe.py

Run it after a region's borders, colours, eras, names or overviews change; check.py reports when it is out of date.

globe/atlas.json, by region:
  years, eras (first years), end, window; stories: how many chapters it tells
  colors   { lineage: "#rrggbb" }, the region's lineage colours
  arcs     borders on a grid of 1/50 degree, simplified, delta-encoded: [x0, y0, dx, dy, …]
  states   { year: [[colour, vassal, [ring, …]], …] }; colour is a lineage, 0-4 for a state without one, or -1 for a
           people; a ring is a list of arcs, ~i for arc i backwards
  labels   { year: [[name key, lon, lat, area in 1000 km²], …] }, the largest states
globe/text.<lang>.json, by region: the names and texts the globe and the "meanwhile" panel show."""
import heapq, json, os, re

from topopack import unpack

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS = sorted(re.findall(r'"([\w-]+)"', re.search(r"const REGIONS = \[(.*?)\]", open(f"{ROOT}/index.html", encoding="utf-8").read()).group(1)))  # those the page lists
GRID = 50                 # steps per degree
SIMPLIFY = .012           # square degrees: a point is dropped if it moves the line by less than this triangle
SMALL = .1                # square degrees: smaller islands and enclaves are left out
LABELS, LABEL_MIN = 9, 60  # per snapshot; smallest area named, in 1000 km²


def simplify(pts, tol):
    """Visvalingam-Whyatt; keeps both ends"""
    n = len(pts)
    if n < 3:
        return pts
    prev, nxt, alive = list(range(-1, n - 1)), list(range(1, n + 1)), [True] * n
    area = lambda i: abs((pts[prev[i]][0] - pts[i][0]) * (pts[nxt[i]][1] - pts[i][1]) - (pts[nxt[i]][0] - pts[i][0]) * (pts[prev[i]][1] - pts[i][1])) / 2
    cur = {i: area(i) for i in range(1, n - 1)}
    heap = [(a, i) for i, a in cur.items()]
    heapq.heapify(heap)
    closed = pts[0] == pts[-1]
    left = n
    while heap:
        a, i = heapq.heappop(heap)
        if not alive[i] or cur[i] != a:
            continue
        if a >= tol or (closed and left <= 4):
            break
        alive[i] = False
        left -= 1
        p, q = prev[i], nxt[i]
        nxt[p], prev[q] = q, p
        for k in (p, q):
            if 0 < k < n - 1:
                cur[k] = max(a, area(k))
                heapq.heappush(heap, (cur[k], k))
    return [p for i, p in enumerate(pts) if alive[i]]


def ring_area(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def hash5(s):  # the page's hash() % 5
    h = 0
    for ch in s:
        h = (h * 31 + ord(ch)) & 0xffffffff
    if h >= 0x80000000:
        h -= 0x100000000
    return abs(h) % 5


def region(rid):
    d = f"{ROOT}/regions/{rid}"
    rc = json.load(open(f"{d}/region.json")); data = json.load(open(f"{d}/borders.json"))
    topo, years = unpack(data["topo"]), data["years"]
    (sx, sy), (tx, ty) = topo["transform"]["scale"], topo["transform"]["translate"]
    src = []
    for a in topo["arcs"]:
        x = y = 0
        out = []
        for dx, dy in a:
            x += dx; y += dy
            out.append((x * sx + tx, y * sy + ty))
        src.append(out)
    keep, arcs, states, labels = {}, [], {}, {}

    def arc(i):  # the new number of source arc i
        j = ~i if i < 0 else i
        if j not in keep:
            pts = [(round(x * GRID), round(y * GRID)) for x, y in simplify(src[j], SIMPLIFY)]
            flat, (px, py) = [], (0, 0)
            for x, y in pts:
                flat += [x - px, y - py]
                px, py = x, y
            keep[j] = len(arcs)
            arcs.append(flat)
        return ~keep[j] if i < 0 else keep[j]

    for y in years:
        geoms = topo["objects"][f"s{y}"]["geometries"]
        owner, near = {}, [set() for _ in geoms]
        for k, g in enumerate(geoms):  # which states share an arc
            for poly in ([g["arcs"]] if g["type"] == "Polygon" else g.get("arcs", [])):
                for ring in poly:
                    for i in ring:
                        j = ~i if i < 0 else i
                        for o in owner.setdefault(j, set()):
                            if o != k:
                                near[k].add(o); near[o].add(k)
                        owner[j].add(k)
        color, rows, named = {}, [], []
        for k, g in sorted(enumerate(geoms), key=lambda t: -t[1]["properties"]["a"]):
            p = g["properties"]
            if p["i"] == "_none" or not g.get("arcs"):
                continue
            if p.get("p"):
                c = -1
            elif isinstance(p.get("c"), str):
                c = p["c"]
            elif p["l"] and not p.get("c"):
                c = p["l"]
            else:
                taken = {color.get(o) for o in near[k]}
                first = hash5(p["i"])
                c = next((v % 5 for v in range(first, first + 5) if v % 5 not in taken), first)
            color[k] = c
            rings = []
            for poly in ([g["arcs"]] if g["type"] == "Polygon" else g["arcs"]):
                for ring in poly:
                    pts = [q for i in ring for q in (src[i] if i >= 0 else src[~i][::-1])]
                    if ring_area(pts) >= SMALL:
                        rings.append([arc(i) for i in ring])
            if rings:
                rows.append([c, 1 if p["v"] else 0, rings])
                if not p.get("p") and not p["v"] and p["a"] >= LABEL_MIN * 1000:
                    named.append([p["n"], round(p["x"], 1), round(p["y"], 1), round(p["a"] / 1000)])
        states[y] = rows
        labels[y] = named[:LABELS]
    return {"years": years, "eras": rc["eras"], "end": rc["end"], "window": rc["window"], "circa": rc.get("circa"),
            "stories": len(json.load(open(f"{ROOT}/regions/{rid}/stories.json", encoding="utf-8"))),
            "colors": {k: v[0] for k, v in {**rc["lineages"], **rc.get("colours", {})}.items()}, "arcs": arcs, "states": states, "labels": labels}


def texts(atlas, code):
    base = json.load(open(f"{ROOT}/locales/{code}.json", encoding="utf-8")); out = {}
    for rid, a in atlas.items():
        loc = json.load(open(f"{ROOT}/regions/{rid}/locales/{code}.json", encoding="utf-8"))
        keys = sorted({row[0] for rows in a["labels"].values() for row in rows})
        name = lambda k: loc["names"].get(k) or loc["names"].get(k.split("|")[0]) or k.split("|")[0]
        out[rid] = {"title": base["regions"][rid][0], "place": base["ui"].get(f"place.{rid}", rid), "end": a["end"], "window": a["window"], "starts": a["eras"], "eras": loc["eras"],
                    "names": {k: name(k) for k in keys}, "overviews": loc["overviews"]}
    return out


def build():
    """{file name: text}"""
    atlas = {rid: region(rid) for rid in REGIONS}
    pack = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "\n"
    out = {"atlas.json": pack(atlas)}
    for f in sorted(os.listdir(f"{ROOT}/locales")):
        if f.endswith(".json"):
            out[f"text.{f}"] = pack(texts(json.loads(out["atlas.json"]), f[:-5]))
    return out


if __name__ == "__main__":
    import gzip
    os.makedirs(f"{ROOT}/globe", exist_ok=True)
    for f, s in build().items():
        with open(f"{ROOT}/globe/{f}", "w", encoding="utf-8") as fh:
            fh.write(s)
        print(f"globe/{f}  {len(s.encode()) // 1024} KB, {len(gzip.compress(s.encode())) // 1024} KB compressed")
