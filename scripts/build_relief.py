"""Bake the terrain images behind a region's map, in the region's own projection.

usage: python scripts/build_relief.py <region|globe> <tiles folder> <ne_10m_land.geojson>
       python scripts/build_relief.py lite <region>     (only the -lite images, from the full ones; needs no sources)

Sources (see README, "Terrain"):
- elevation and sea depth: Terrain Tiles on AWS in "terrarium" encoding, saved as <z>_<x>_<y>.png (zoom 6 over the
  region, zoom 3 for the whole world, which also fills whatever the zoom-6 tiles leave out);
- coastline: Natural Earth 1:10m land.

Writes to regions/<id>/relief/:
  shade.webp   hillshade, grey; 128 is flat ground
  height.webp  height and depth, grey: sea floor 0-95 (square root of depth), land 96-255 (square root of height)
  coast.webp   signed distance to the coastline, grey: above 128 is land; see SDF_SOFT
  shade-lite.webp, coast-lite.webp  lighter versions, which the page shows until the reader comes closer
  relief.json  the place of the images on the map: [[lon, lat, u, v], [lon, lat, u, v]], two points with their
               positions in the images, from which the page works out scale and offset
and, for the opening globe, to globe/, each with the shading in the upper half and the coast distance in the lower:
  world.webp      the whole earth
  old-world.webp  the part both regions lie in (OLD_WORLD), finer
Needs numpy and Pillow."""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R_KM = 6371.0
WIDTH = {"shade": 4096, "height": 1024, "coast": 3072}
LITE_SHADE = 2048  # width of shade-lite.webp
MARGIN = {"europe": (.16, .16, .16, .16), "china": (.16, .16, .16, .16)}  # beyond the window, as a share of its size
OLD_WORLD = (-35, -5, 157, 79)  # globe/old-world.webp: west, south, east, north
DEPTH_MAX, HEIGHT_MAX = 6000.0, 6500.0
SDF_SOFT = 16.0  # distance d (px of coast.webp) is stored as 128 + 127 * d / (|d| + SDF_SOFT): fine near the shore


# ---------- projections: the d3-geo formulas, on the unit sphere, y up ----------
def conic(kind, p0, p1, lon0):
    p0, p1 = math.radians(p0), math.radians(p1)
    if kind == "ConicEqualArea":
        s0 = math.sin(p0); n = (s0 + math.sin(p1)) / 2; c = 1 + s0 * (2 * n - s0); r0 = math.sqrt(c) / n
        def fwd(lon, lat):
            l = np.radians((np.asarray(lon) - lon0 + 540) % 360 - 180) * n
            r = np.sqrt(np.maximum(0, c - 2 * n * np.sin(np.radians(lat)))) / n
            return r * np.sin(l), r0 - r * np.cos(l)
        def inv(x, y):
            q = r0 - y
            return np.degrees(np.arctan2(x, q) / n) + lon0, np.degrees(np.arcsin(np.clip((c - (x * x + q * q) * n * n) / (2 * n), -1, 1)))
    elif kind == "ConicConformal":
        tany = lambda y: np.tan((math.pi / 2 + y) / 2)
        n = math.log(math.cos(p0) / math.cos(p1)) / math.log(tany(p1) / tany(p0)); f = math.cos(p0) * tany(p0) ** n / n
        def fwd(lon, lat):
            l = np.radians((np.asarray(lon) - lon0 + 540) % 360 - 180) * n
            r = f / tany(np.radians(np.clip(lat, -80, 89.9))) ** n
            return r * np.sin(l), f - r * np.cos(l)
        def inv(x, y):
            q = f - y; r = np.hypot(x, q)
            return np.degrees(np.arctan2(x, q) / n) + lon0, np.degrees(2 * np.arctan((f / r) ** (1 / n)) - math.pi / 2)
    else:
        sys.exit(f"projection {kind} is not supported here; add its formulas to conic()")
    return fwd, inv


# ---------- elevation ----------
class Dem:
    def __init__(self, folder):
        self.levels = []
        tiles = {}
        for f in os.listdir(folder):
            if f.endswith(".png"):
                z, x, y = map(int, f[:-4].split("_"))
                tiles.setdefault(z, []).append((x, y, os.path.join(folder, f)))
        for z in sorted(tiles, reverse=True):  # finest first
            xs = [t[0] for t in tiles[z]]; ys = [t[1] for t in tiles[z]]
            x0, y0 = min(xs), min(ys)
            grid = np.full(((max(ys) - y0 + 1) * 256, (max(xs) - x0 + 1) * 256), np.nan, np.float32)
            for x, y, path in tiles[z]:
                a = np.asarray(Image.open(path).convert("RGB"), np.float32)
                grid[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
            self.levels.append((z, x0, y0, grid))

    def sample(self, lon, lat):
        out = np.full(lon.shape, np.nan, np.float32)
        lon = (lon + 180) % 360 - 180
        s = np.sin(np.radians(np.clip(lat, -85, 85)))
        my = .5 - np.log((1 + s) / (1 - s)) / (4 * math.pi)
        for z, x0, y0, grid in self.levels:
            n = 256 * 2 ** z
            u = (lon / 360 + .5) * n - x0 * 256 - .5; v = my * n - y0 * 256 - .5
            i = np.floor(u).astype(np.int32); j = np.floor(v).astype(np.int32)
            if z <= 3:  # the whole world: no gaps, clamp at the edges
                i, j = np.clip(i, 0, grid.shape[1] - 2), np.clip(j, 0, grid.shape[0] - 2)
            ok = np.isnan(out) & (i >= 0) & (j >= 0) & (i < grid.shape[1] - 1) & (j < grid.shape[0] - 1)
            i, j, a, b = i[ok], j[ok], (u[ok] - i[ok]).astype(np.float32), (v[ok] - j[ok]).astype(np.float32)
            out[ok] = (grid[j, i] * (1 - a) + grid[j, i + 1] * a) * (1 - b) + (grid[j + 1, i] * (1 - a) + grid[j + 1, i + 1] * a) * b
        return np.nan_to_num(out)


def blur(a, r):
    """three box blurs of radius r, close to a Gaussian"""
    for _ in range(3):
        for ax in (0, 1):
            p = np.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in (0, 1)], mode="edge")
            c = np.cumsum(p, axis=ax, dtype=np.float64)
            n = a.shape[ax]
            a = ((np.take(c, range(2 * r + 1, 2 * r + 1 + n), ax) - np.take(c, range(0, n), ax)) / (2 * r + 1)).astype(np.float32)
    return a


def hillshade(h, km, land):
    """Swiss-manner shading: several lights, and the broad shapes of the ground as well as its detail"""
    ground = np.where(land, np.maximum(h, 0), np.maximum(h, -5500) * .16) / 1000
    total = np.zeros_like(ground)
    for radius, weight, zf in ((0, .5, 9), (3, .3, 14), (12, .2, 26)):
        g = blur(ground, radius) if radius else ground
        gy, gx = np.gradient(g, km)
        gx, gy = -gx * zf, gy * zf  # surface normal, y up
        norm = 1 / np.sqrt(gx * gx + gy * gy + 1)
        shade = np.zeros_like(g)
        for az, w in ((315, .6), (270, .16), (0, .16), (225, .08)):
            a, alt = math.radians(az), math.radians(42)
            shade += w * np.maximum(0, (gx * math.sin(a) * math.cos(alt) + gy * math.cos(a) * math.cos(alt) + math.sin(alt)) * norm)
        total += weight * (shade - math.sin(math.radians(42)))
    # hollows a little darker, crests a little lighter
    total += .05 * np.tanh((ground - blur(ground, 10)) / .5)
    return np.clip(.5 + total * .86, 0, 1)


def sdf(mask, reach):
    """signed distance to the edge of a boolean mask, exact up to `reach` px"""
    def dist(m):  # distance to the nearest False
        h, w = m.shape
        idx = np.arange(w)
        near = np.where(~m, idx, -10 ** 6); left = idx - np.maximum.accumulate(near, 1)
        near = np.where(~m, idx, 10 ** 6); right = np.minimum.accumulate(near[:, ::-1], 1)[:, ::-1] - idx
        g = np.minimum(np.minimum(left, right), reach).astype(np.float32) ** 2
        best = g.copy()
        for k in range(1, reach):
            best[k:] = np.minimum(best[k:], g[:-k] + k * k)
            best[:-k] = np.minimum(best[:-k], g[k:] + k * k)
        return np.sqrt(best)
    return np.where(mask, dist(mask) - .5, .5 - dist(~mask))


def land_mask(path, to_px, size, reach):
    """land as a boolean image; to_px maps lon, lat arrays to pixels; reach: (west, south, east, north) that matter"""
    img = Image.new("L", size, 0); d = ImageDraw.Draw(img)
    w, s, e, n = reach
    for f in json.load(open(path))["features"]:
        g = f["geometry"]
        for poly in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            a = np.asarray(poly[0], np.float64)
            if a[:, 0].max() < w or a[:, 0].min() > e or a[:, 1].max() < s or a[:, 1].min() > n:
                continue
            for k, ring in enumerate(poly):
                r = np.asarray(ring, np.float64)
                x, y = to_px(r[:, 0], r[:, 1])
                d.polygon(list(zip(x.tolist(), y.tolist())), fill=0 if k else 255)
    return np.asarray(img) > 127


def lake_mask(rid, to_px, size):
    """the region's lakes (physical.json, which leaves modern reservoirs out) as a boolean image"""
    img = Image.new("L", size, 0); d = ImageDraw.Draw(img)
    t = json.load(open(f"{ROOT}/regions/{rid}/physical.json"))["topo"]
    (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
    arcs = [np.cumsum(np.asarray(a), 0) * (sx, sy) + (tx, ty) for a in t["arcs"]]
    ring = lambda ids: np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in ids])
    for g in t["objects"]["lakes"]["geometries"]:
        for poly in [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]:
            for k, ids in enumerate(poly):
                r = ring(ids)
                x, y = to_px(r[:, 0], r[:, 1])
                d.polygon(list(zip(x.tolist(), y.tolist())), fill=0 if k else 255)
    return np.asarray(img) > 127


def lake_levels(rid):
    """LAKE_LEVELS of the region's physical.py: lakes drawn at an earlier water level"""
    ns = {}
    exec(open(f"{ROOT}/regions/{rid}/physical.py", encoding="utf-8").read(), ns)
    return ns.get("LAKE_LEVELS", [])


def encode_height(h, land):
    sea = 95 - 95 * np.sqrt(np.clip(-np.minimum(h, -1), 0, DEPTH_MAX) / DEPTH_MAX)
    up = 96 + 159 * np.sqrt(np.clip(h, 0, HEIGHT_MAX) / HEIGHT_MAX)
    return np.where(land, up, np.minimum(sea, 95))


def encode_sdf(d):
    return 128 + 127 * d / (np.abs(d) + SDF_SOFT)


def save(a, path, quality=None):
    img = Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8), "L")
    img.save(path, "WEBP", method=6, **({"lossless": True} if quality is None else {"quality": quality}))
    print(f"  {os.path.relpath(path, ROOT)}  {img.size[0]}x{img.size[1]}  {os.path.getsize(path) // 1024} KB")


def lite(rid):
    out = f"{ROOT}/regions/{rid}/relief"
    full = {k: Image.open(f"{out}/{k}.webp").convert("L") for k in ("shade", "coast")}
    w, h = full["shade"].size
    save(np.asarray(full["shade"].resize((LITE_SHADE, round(LITE_SHADE * h / w)), Image.LANCZOS), dtype=float), f"{out}/shade-lite.webp", 80)
    save(np.asarray(full["coast"], dtype=float), f"{out}/coast-lite.webp", 95)


def resize(a, w, h):
    return np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((w, h), Image.BOX if w < a.shape[1] else Image.BICUBIC))


def region(rid, dem, land_path):
    rc = json.load(open(f"{ROOT}/regions/{rid}/region.json"))
    (w, s), (e, n) = rc["window"]
    pr = rc["projection"]
    fwd, inv = conic(pr["type"], *pr["parallels"], -pr["rotate"][0])
    lon = np.concatenate([np.linspace(w, e, 200)] * 2 + [np.full(200, w), np.full(200, e)])
    lat = np.concatenate([np.full(200, s), np.full(200, n)] + [np.linspace(s, n, 200)] * 2)
    x, y = fwd(lon, lat)
    ml, mt, mr, mb = MARGIN.get(rid, (.16,) * 4)
    bw, bh = x.max() - x.min(), y.max() - y.min()
    x0, x1, y0, y1 = x.min() - ml * bw, x.max() + mr * bw, y.min() - mb * bh, y.max() + mt * bh
    size = lambda k: (WIDTH[k], round(WIDTH[k] * (y1 - y0) / (x1 - x0)))
    def grid(W, H):
        gx = x0 + (np.arange(W) + .5) / W * (x1 - x0); gy = y1 - (np.arange(H) + .5) / H * (y1 - y0)
        return inv(*np.meshgrid(gx, gy))
    out = f"{ROOT}/regions/{rid}/relief"
    os.makedirs(out, exist_ok=True)

    # coast, drawn at twice the size
    CW, CH = size("coast")
    def to_px(lo, la):
        px, py = fwd(lo, la)
        return (px - x0) / (x1 - x0) * CW * 2, (y1 - py) / (y1 - y0) * CH * 2
    mask = land_mask(land_path, to_px, (CW * 2, CH * 2), (w - 45, s - 30, e + 45, 84))
    mask = mask & ~lake_mask(rid, to_px, (CW * 2, CH * 2))
    lon2, lat2 = grid(CW * 2, CH * 2)
    for (lw, ls, le, ln), level in lake_levels(rid):
        box = (lon2 > lw) & (lon2 < le) & (lat2 > ls) & (lat2 < ln)
        low = np.zeros_like(mask)
        low[box] = blur(dem.sample(lon2, lat2), 1)[box] < level
        mask = mask & ~low
    d = resize(sdf(mask, 128), CW, CH) / 2
    save(encode_sdf(d), f"{out}/coast.webp")

    # shading at 1.5 times the size
    SW, SH = size("shade")
    W2, H2 = SW * 3 // 2, SH * 3 // 2
    h = dem.sample(*grid(W2, H2))
    land = resize(d, W2, H2) > 0
    h = np.where(land, np.maximum(h, .5), np.minimum(h, -.5))
    km = (x1 - x0) * R_KM / W2
    save(resize(hillshade(h, km, land), SW, SH) * 255, f"{out}/shade.webp", 72)

    HW, HH = size("height")
    save(encode_height(resize(h, HW, HH), resize(d, HW, HH) > 0), f"{out}/height.webp", 88)

    lite(rid)

    anchors = []
    for lo, la in ((w, s), (e, n)):
        px, py = fwd(np.array([lo]), np.array([la]))
        anchors.append([lo, la, round(float((px[0] - x0) / (x1 - x0)), 7), round(float((y1 - py[0]) / (y1 - y0)), 7)])
    km_px = (x1 - x0) * R_KM / CW
    json.dump({"anchors": anchors, "aspect": round(CH / CW, 6), "sdfSoft": SDF_SOFT, "coastWidth": CW, "km": round((x1 - x0) * R_KM)},
              open(f"{out}/relief.json", "w"))
    print(f"  {rid}: {(x1 - x0) * R_KM:.0f} km wide, coast {km_px:.1f} km/px")


def globe(dem, land_path):
    """the whole world on a plain longitude/latitude grid: shading in the upper half of one image, coast in the lower"""
    W, H = 2048, 1024
    lon, lat = np.meshgrid(-180 + (np.arange(W) + .5) / W * 360, 90 - (np.arange(H) + .5) / H * 180)
    mask = land_mask(land_path, lambda lo, la: ((lo + 180) / 360 * W * 3, (90 - la) / 180 * H * 3), (W * 3, H * 3), (-181, -91, 181, 91))
    d = resize(sdf(mask, 96), W, H) / 3
    fine, dem.levels = dem.levels, [l for l in dem.levels if l[0] <= 3]
    h = dem.sample(lon, lat)
    land = d > 0
    h = np.where(land, np.maximum(h, .5), np.minimum(h, -.5))
    shade = hillshade(h, 14, land)
    os.makedirs(f"{ROOT}/globe", exist_ok=True)
    save(np.vstack([shade * 255, encode_sdf(d)]), f"{ROOT}/globe/world.webp", 82)

    # the part both regions lie in, finer: shading above, coast (with the regions' lakes) below
    dem.levels = fine
    (w, s, e, n), W = OLD_WORLD, 3200
    H = round(W * (n - s) / (e - w))
    grid = lambda k: np.meshgrid(w + (np.arange(W * k) + .5) / (W * k) * (e - w), n - (np.arange(H * k) + .5) / (H * k) * (n - s))
    to_px = lambda lo, la: ((lo - w) / (e - w) * W * 2, (n - la) / (n - s) * H * 2)
    mask = land_mask(land_path, to_px, (W * 2, H * 2), (w - 1, s - 1, e + 1, n + 1))
    for rid in ("china", "europe"):
        mask = mask & ~lake_mask(rid, to_px, (W * 2, H * 2))
    d = resize(sdf(mask, 96), W, H) / 2
    land = d > 0
    h = resize(dem.sample(*grid(2)), W, H)
    h = np.where(land, np.maximum(h, .5), np.minimum(h, -.5))
    save(np.vstack([hillshade(h, 5.6, land) * 255, encode_sdf(d)]), f"{ROOT}/globe/old-world.webp", 78)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "lite":
        sys.exit(lite(sys.argv[2]))
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    dem = Dem(sys.argv[2])
    globe(dem, sys.argv[3]) if sys.argv[1] == "globe" else region(sys.argv[1], dem, sys.argv[3])
