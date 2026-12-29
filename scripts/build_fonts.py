"""Cut the page's fonts down to the characters the atlas uses, and write them to fonts/ as woff2.

usage: python scripts/build_fonts.py <folder with the source fonts>

Sources, all under the SIL Open Font License, from github.com/google/fonts (ofl/<family>/):
- notoserifsc/NotoSerifSC[wght].ttf, saved as NotoSerifSC.ttf: titles, years and names on the map, in Chinese;
- ibmplexsanscondensed/IBMPlexSansCondensed-{Regular,Medium,SemiBold}.ttf: dates and figures. "Plex" is a reserved
  font name, which a changed copy may not carry: the cut one is called Chronica Figures;
- spectral/Spectral-{Regular,SemiBold,Bold,Italic,MediumItalic}.ttf: titles, names and stories in Latin script.
Body text is set in the reader's own system font and needs no file.

The Chinese face is one variable font (weights 500-900) in slices, each fetched only when one of its characters is on
the page: "core" (the interface, Latin, and characters in the titles and names of more than one region), one slice per
region, and "more-<n>", which hold every other character of the texts and of GB 2312 level 1 (the 3755 common ones), so
that a new title seldom needs a new build. The headings inside the long texts, which a map does without, have a family of
their own, "Noto Serif SC Read", in the one weight they are set in and without the characters of the core: "read" holds
what several groups of chapters need, "read-<n>" what one group does. scripts/check.py reports a character that no slice has.
Writes fonts/<name>.<hash>.woff2 (the hash lets browsers keep them for good, see _headers) and fonts/fonts.css.
Needs fontTools and brotli."""
import glob, hashlib, io, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MORE = 400  # characters in a "more" slice
GROUP, READ_WEIGHT = 7, 700  # chapters whose headings share a "read-<n>" slice; the weight of css/read.css h3 and css/atlas.css .rd-step h4
LATIN = {chr(c) for c in range(0x20, 0x7f)} | set("\u00a0·×–—‘’“”…‹›→←↔−°²")
# in every text file: the keys whose values are set in the display face
TITLES = ("eras", "erasShort", "periods", "lanes", "lineages", "presets", "names", "short", "cities", "rivers", "ranges", "seas", "ui")
PLAIN = ("towns",)  # and the sections that are only ever set in the reader's own font
LATIN_FACES = [  # source file, family, weight, style
    ("IBMPlexSansCondensed-Regular", "Chronica Figures", 400, "normal"),
    ("IBMPlexSansCondensed-Medium", "Chronica Figures", 500, "normal"),
    ("IBMPlexSansCondensed-SemiBold", "Chronica Figures", 600, "normal"),
    ("Spectral-Regular", "Spectral", 400, "normal"),
    ("Spectral-SemiBold", "Spectral", 600, "normal"),
    ("Spectral-Bold", "Spectral", 700, "normal"),
    ("Spectral-Italic", "Spectral", 400, "italic"),
    ("Spectral-MediumItalic", "Spectral", 500, "italic"),
]


def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from strings(v)
    elif isinstance(o, list):
        for v in o: yield from strings(v)


def chars(o): return {c for s in strings(o) for c in s if c.isprintable()}
def wide(cs): return {c for c in cs if ord(c) >= 0x2e80}
def load(path):
    with open(path, encoding="utf-8") as f: return json.load(f)


def told(rid):
    """the long texts of a region's chapters, in their order: read/zh/<chapter>.json"""
    return [load(p) for p in (f"{ROOT}/regions/{rid}/read/zh/{c['id']}.json" for c in load(f"{ROOT}/regions/{rid}/stories.json")) if os.path.exists(p)]


def titles(t):
    """the characters of a region's titles and names"""
    out = chars([t.get(k, "") for k in TITLES])
    out |= chars([row[0] for k in ("events", "overviews") for row in t.get(k, {}).values()])
    out |= chars([[s["title"]] + [step[0] for step in s["steps"]] for s in t["stories"].values()])
    return out | chars([part["h"] for part in t.get("about", [])])


def slices():
    """[(name, characters)] of the Chinese face; no character is in two of them"""
    ui = chars(load(f"{ROOT}/locales/zh.json"))
    texts = {p.split(os.sep)[-3]: {k: v for k, v in load(p).items() if k not in PLAIN} for p in sorted(glob.glob(f"{ROOT}/regions/*/locales/zh.json"))}
    by = {rid: wide(titles(t)) for rid, t in texts.items()}
    core = wide(ui) | LATIN | {c for a in by for b in by if a != b for c in by[a] & by[b]}
    out = [("core", core)] + [(rid, cs - core) for rid, cs in by.items()]
    level1 = {bytes([a, b]).decode("gb2312") for a in range(0xb0, 0xd8) for b in range(0xa1, 0xff) if (a, b) < (0xd7, 0xfa)}
    used = wide(chars([list(texts.values()), [told(rid) for rid in texts]])) | wide(chars(load(f"{ROOT}/globe/text.zh.json")))
    rest = sorted((used | level1) - set().union(*(cs for _, cs in out)))
    return out + [(f"more-{i // MORE + 1}", set(rest[i:i + MORE])) for i in range(0, len(rest), MORE)]


def read_slices(core):
    """[(name, characters)] of the face of the long texts' headings, as far as they are not in the core"""
    regions = [p.split(os.sep)[-2] for p in sorted(glob.glob(f"{ROOT}/regions/*/stories.json"))]
    heads = [wide(chars([b[1] for step in c["steps"] for b in step if b[0] == "h"])) - core for rid in regions for c in told(rid)]
    groups = [set().union(*heads[i:i + GROUP]) for i in range(0, len(heads), GROUP)]
    shared = {c for i, a in enumerate(groups) for b in groups[:i] for c in a & b}
    return [("read", shared)] + [(f"read-{i}", g - shared) for i, g in enumerate(groups, 1)]


def ranges(cs):
    out, cs = [], sorted(map(ord, cs))
    for c in cs:
        if out and c == out[-1][1] + 1: out[-1][1] = c
        else: out.append([c, c])
    return ",".join(f"U+{a:x}" if a == b else f"U+{a:x}-{b:x}" for a, b in out)


def cut(data, cs, features, family=None):
    font = TTFont(io.BytesIO(data), recalcTimestamp=False)  # no build time in the file: same characters, same name
    o = subset.Options(layout_features=features, name_IDs=["*"], notdef_outline=True, hinting=False, desubroutinize=True, drop_tables=["DSIG", "MVAR", "vhea", "vmtx", "VORG", "VVAR"])
    s = subset.Subsetter(o)
    s.populate(text="".join(cs))
    s.subset(font)
    if family:
        for r in font["name"].names:
            if r.nameID in (1, 3, 4, 6, 16, 18, 21, 25): r.string = family.replace(" ", "") if r.nameID == 6 else family
    have = {chr(c) for c in font.getBestCmap()}
    font.flavor = "woff2"
    out = io.BytesIO()
    font.save(out)
    return out.getvalue(), have


def job(a):
    name, data, cs, features, family = a
    return (name, *cut(data, cs, features, family))


def main(src):
    latin = LATIN | {c for p in glob.glob(f"{ROOT}/**/locales/en.json", recursive=True) + [f"{ROOT}/globe/text.en.json"] for c in chars(load(p)) if ord(c) < 0x2e80}
    serif = TTFont(f"{src}/NotoSerifSC.ttf", recalcTimestamp=False)
    parts = slices()
    # first down to the characters in use, so that the slices are cut from a small font
    s = subset.Subsetter(subset.Options(layout_features=["kern", "locl", "ccmp"], name_IDs=["*"], hinting=False))
    s.populate(text="".join(set().union(*(cs for _, cs in parts))))
    s.subset(serif)
    serif = instancer.instantiateVariableFont(serif, {"wght": (500, 900)})
    buf = io.BytesIO(); serif.save(buf)
    jobs = [(f"serif-{n}", buf.getvalue(), cs, ["kern", "locl", "ccmp"], None) for n, cs in parts]
    reads = read_slices(dict(parts)["core"])
    one = instancer.instantiateVariableFont(serif, {"wght": READ_WEIGHT})
    buf = io.BytesIO(); one.save(buf)
    jobs += [(f"serif-{n}", buf.getvalue(), cs, ["kern", "locl", "ccmp"], None) for n, cs in reads]
    for f, family, w, style in LATIN_FACES:
        name = f.lower().replace("ibmplexsanscondensed", "figures")
        jobs.append((name, open(f"{src}/{f}.ttf", "rb").read(), latin, ["kern", "liga", "ccmp", "locl", "mark", "lnum", "tnum", "pnum", "onum"], family if family != "Spectral" else None))
    faces = {f"serif-{n}": ("Noto Serif SC", "500 900", "normal") for n, _ in parts}
    faces |= {f"serif-{n}": ("Noto Serif SC Read", READ_WEIGHT, "normal") for n, _ in reads}
    faces |= {f.lower().replace("ibmplexsanscondensed", "figures"): (family, w, style) for f, family, w, style in LATIN_FACES}
    os.makedirs(f"{ROOT}/fonts", exist_ok=True)
    for f in glob.glob(f"{ROOT}/fonts/*.woff2"): os.remove(f)
    css, missing = ["/* written by scripts/build_fonts.py */"], set()
    with ProcessPoolExecutor(min(6, os.cpu_count() or 2)) as ex:
        for (name, data, have), (_, _, cs, _, _) in zip(ex.map(job, jobs), jobs):
            file = f"{name}.{hashlib.sha256(data).hexdigest()[:8]}.woff2"
            with open(f"{ROOT}/fonts/{file}", "wb") as f: f.write(data)
            family, w, style = faces[name]
            if name.startswith("serif"): missing |= cs - have
            css.append(f'@font-face{{font-family:"{family}";font-style:{style};font-weight:{w};font-display:swap;src:url({file}) format("woff2");unicode-range:{ranges(have & cs)}}}')
            print(f"{name:24} {len(have & cs):5} characters {len(data) / 1024:7.1f} KB")
    with open(f"{ROOT}/fonts/fonts.css", "w", encoding="utf-8") as f: f.write("\n".join(css) + "\n")
    if missing: print("not in the source font:", "".join(sorted(missing)))


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])
