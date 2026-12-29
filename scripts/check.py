"""Check regions and locales for gaps: missing translations, unknown keys, story steps out of step, bad references.

usage: python scripts/check.py [region ...]     (default: every folder under regions/)

Errors make the page show raw keys or break a feature; warnings are gaps it covers with a fallback (a polity, river or
mountain name missing from a locale shows the source's English name; a region missing a language shows English).
Exits with status 1 if there are errors.
"""
import glob, json, os, re, sys

import build_globe
import build_pages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda p: json.load(open(p, encoding="utf-8"))
errors, warnings = [], []


def page_lists():
    """the LOCALES, REGIONS, UNPUBLISHED regions and event TYPES that index.html knows"""
    html = open(f"{ROOT}/index.html", encoding="utf-8").read()
    locales = re.findall(r"(\w+): \[", re.search(r"const LOCALES = \{([^}]*)\}", html).group(1))
    regions = re.findall(r'"([\w-]+)"', re.search(r"const REGIONS = \[([^\]]*)\]", html).group(1))
    unpublished = re.findall(r'"([\w-]+)"', re.search(r"const UNPUBLISHED = \[([^\]]*)\]", html).group(1))
    types = re.findall(r"(\w+): \{ sym:", re.search(r"const TYPES = \{(.*?)\};", html, re.S).group(1))
    return locales, regions, unpublished, types


def check_shared(langs, regions):
    base = load(f"{ROOT}/locales/en.json")
    for code in langs:
        path = f"{ROOT}/locales/{code}.json"
        if not os.path.exists(path):
            errors.append(f"locales/{code}.json: missing (index.html lists {code} in LOCALES)")
            continue
        loc = load(path)
        if loc.get("meta", {}).get("code") != code:
            errors.append(f"locales/{code}.json: meta.code should be {code!r}")
        for section in ("ui", "types"):
            missing = set(base[section]) - set(loc.get(section, {}))
            if missing:
                errors.append(f"locales/{code}.json {section}: missing {sorted(missing)}")
        for r in regions:
            if f"place.{r}" not in loc.get("ui", {}):
                errors.append(f"locales/{code}.json: ui has no \"place.{r}\", the short name of the region's place")
        missing = [r for r in regions if len(loc.get("regions", {}).get(r, [])) != 2]
        if missing:
            errors.append(f"locales/{code}.json regions: no [name, subtitle] for {missing} (the read/ pages)")
    for r in regions:
        if not os.path.exists(f"{ROOT}/regions/{r}/cover.webp"):
            errors.append(f"regions/{r}/cover.webp: missing (the region's picture in the picker)")


def check_deploy(regions, unpublished):
    """an unpublished region must be left out of the deployment, and a region left out of it must be unpublished"""
    lines = [l.strip() for l in open(f"{ROOT}/.assetsignore", encoding="utf-8")]
    skipped = {m.group(1) for l in lines if (m := re.fullmatch(r"/regions/([\w-]+)/", l))}
    for d in ("css", "fonts", "js", "globe", "read"):
        if f"!/{d}/" not in lines:
            errors.append(f".assetsignore: add !/{d}/ (the page needs it)")
    if "!/404.html" not in lines:
        errors.append(".assetsignore: add !/404.html (what an unknown address shows, see wrangler.jsonc)")
    for rid in sorted(set(unpublished) - set(regions)):
        errors.append(f"index.html UNPUBLISHED: {rid!r} is not in REGIONS")
    for rid in sorted(set(unpublished) - skipped):
        errors.append(f".assetsignore: add /regions/{rid}/ (the region is unpublished in index.html, so it must not be deployed)")
    for rid in sorted(skipped - set(unpublished)):
        errors.append(f".assetsignore: /regions/{rid}/ is not deployed, but the live site would offer it (add it to UNPUBLISHED in index.html)")


def check_fonts():
    """every Chinese character of the texts must be in a slice of the display font (scripts/build_fonts.py)"""
    path = f"{ROOT}/fonts/fonts.css"
    if not os.path.exists(path):
        errors.append("fonts/fonts.css: missing (built with scripts/build_fonts.py)")
        return
    have = set()
    for file, ranges in re.findall(r"src:url\(([^)]+)\).*?unicode-range:([^}]+)\}", open(path, encoding="utf-8").read()):
        if not os.path.exists(f"{ROOT}/fonts/{file}"):
            errors.append(f"fonts/{file}: missing (fonts.css names it)")
        if file.startswith("serif-"):
            for r in ranges.split(","):
                a, _, b = r.strip()[2:].partition("-")
                have.update(range(int(a, 16), int(b or a, 16) + 1))
    texts = [f"{ROOT}/locales/zh.json"] + [f"{ROOT}/regions/{d}/locales/zh.json" for d in sorted(os.listdir(f"{ROOT}/regions"))]
    texts += sorted(glob.glob(f"{ROOT}/regions/*/read/zh/*.json"))
    # what the towns were ("towns") is only ever set in the reader's own font
    used = set("".join(json.dumps({**t, "towns": 0} if isinstance(t, dict) else t, ensure_ascii=False) for t in (load(p) for p in texts if os.path.exists(p))))
    lacking = "".join(sorted(c for c in used if ord(c) >= 0x2e80 and ord(c) not in have))
    if lacking:
        warnings.append(f"fonts: no slice has {lacking!r} (shown in a system font; scripts/build_fonts.py adds them)")


def check_globe(regions):
    """the opening globe's data is drawn from the regions' files: say so when they have changed since"""
    for name in ("world.webp", "old-world.webp"):
        if not os.path.exists(f"{ROOT}/globe/{name}"):
            errors.append(f"globe/{name}: missing (built with scripts/build_relief.py)")
    for name, text in build_globe.build().items():
        path = f"{ROOT}/globe/{name}"
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
            errors.append(f"globe/{name}: out of date, run scripts/build_globe.py")


def check_pages(regions, unpublished):
    """the stories' plain pages repeat the locales' texts: say so when those have changed since"""
    files = build_pages.build()
    late = [p for p, text in files.items() if not os.path.exists(f"{ROOT}/{p}") or open(f"{ROOT}/{p}", encoding="utf-8").read() != text]
    if late:
        errors.append(f"{late[0]}{f' and {len(late) - 1} more pages' if len(late) > 1 else ''}: out of date, run scripts/build_pages.py")
    for p in build_pages.stale(files):
        errors.append(f"{p}: its chapter is gone or unpublished; delete it")
    for r in set(regions) - set(unpublished):
        art = f"{ROOT}/regions/{r}/art.json"
        for ch in [k for k in load(art) if "/" not in k] if os.path.exists(art) else []:
            if not os.path.exists(f"{ROOT}/regions/{r}/art/{ch}-card.jpg"):
                errors.append(f"regions/{r}/art/{ch}-card.jpg: missing, run scripts/build_pages.py cards")


def check_routes(where, routes, stories, window):
    """routes.json: { chapter: { step from 1: [{ id, kind, tone?, path: [[lon, lat], ...] }] } }; returns the ids used"""
    steps, ids = {c["id"]: len(c["steps"]) for c in stories}, set()
    (lo0, la0), (lo1, la1) = window
    for ch, by_step in routes.items():
        if ch not in steps:
            errors.append(f"{where}/routes.json: no chapter {ch!r}")
            continue
        for n, rows in by_step.items():
            if not (n.isdigit() and 1 <= int(n) <= steps[ch]):
                errors.append(f"{where}/routes.json {ch}: no step {n}")
            for row in rows:
                tag = f"{where}/routes.json {ch} {n} {row.get('id')}"
                ids.add(row.get("id"))
                if row.get("kind") not in ("army", "voyage", "trade", "migration", "plague"):
                    errors.append(f"{tag}: kind {row.get('kind')!r}")
                pts = row.get("path", [])
                if len(pts) < 2 or any(len(q) != 2 for q in pts):
                    errors.append(f"{tag}: a path needs two or more [lon, lat] points")
                elif any(not (lo0 - 12 <= x <= lo1 + 12 and la0 - 12 <= y <= la1 + 12) for x, y in pts):
                    errors.append(f"{tag}: a point lies far outside the region (lat and lon swapped?)")
    return ids


def check_region(rid, langs, types):
    rdir = f"{ROOT}/regions/{rid}"
    where = f"regions/{rid}"
    rc = load(f"{rdir}/region.json")
    missing = [k for k in ("window", "projection", "focus", "start", "end", "eras", "scale", "lineages") if k not in rc]
    if missing:
        errors.append(f"{where}/region.json: no {missing}")
        return
    absent = [f"{name}.json" for name in ("borders", "events", "stories", "cities", "overviews") if not os.path.exists(f"{rdir}/{name}.json")]
    if absent:
        errors.append(f"{where}: missing {absent} (borders.json is built with scripts/make_data.py)")
        return
    borders = load(f"{rdir}/borders.json")
    if not borders["topo"].get("packed"):
        errors.append(f"{where}/borders.json: the topology is not packed (scripts/topopack.py), as the page expects it to be")
    for f in ("relief.json", "shade.webp", "height.webp", "coast.webp", "shade-lite.webp", "coast-lite.webp"):
        if os.path.isdir(f"{rdir}/relief") and not os.path.exists(f"{rdir}/relief/{f}"):  # without the folder the map is flat
            errors.append(f"{where}/relief/{f}: missing (built with scripts/build_relief.py)")
    years = borders["years"]
    y0, yn = years[0], rc["end"]
    if rc["eras"][0] > y0 or rc["eras"][-1] != yn:
        errors.append(f"{where}/region.json eras: should start by {y0} and end at {yn}")
    y0 = min(y0, rc["eras"][0])  # the timeline starts with the first era, which may come before the first snapshot
    if not (rc["scale"][0][0] <= y0 and rc["scale"][-1] == [yn, 1] and rc["scale"][0][1] == 0):
        errors.append(f"{where}/region.json scale: should run from [{y0} or earlier, 0] to [{yn}, 1]")
    # overviews.json: the main powers of a snapshot, by identity id, for the overview's buttons
    overviews = load(f"{rdir}/overviews.json")
    for k, ids in overviews.items():
        if not k.lstrip("-").isdigit() or int(k) not in years:
            errors.append(f"{where}/overviews.json: {k} is not a snapshot year")
            continue
        here = {(g.get("properties") or {}).get("i") for g in borders["topo"]["objects"][f"s{k}"]["geometries"]}
        gone = [i for i in ids if i not in here]
        if gone:
            errors.append(f"{where}/overviews.json {k}: {gone} are not on that snapshot")
    periods = rc.get("periods", [])
    if periods and (periods[0] != rc["eras"][0] or periods[-1] != rc["eras"][-1] or not set(periods) <= set(rc["eras"])):
        errors.append(f"{where}/region.json periods: should run from the first to the last era boundary, using only era boundaries")
    if not y0 <= rc["start"] <= yn:
        errors.append(f"{where}/region.json start: {rc['start']} is outside {y0}..{yn}")
    odd = sorted({g["properties"]["c"] for o in borders["topo"]["objects"].values() for g in o["geometries"]
                  if isinstance(g["properties"].get("c"), str)} - set(rc.get("colours", {})))
    if odd:
        errors.append(f"{where}/region.json: colours has no {odd}, which borders.json (polities.py OWN_COLOUR) uses")
    if set(rc["lineages"]) != set(borders["lineages"]):
        errors.append(f"{where}: lineages differ between region.json {sorted(rc['lineages'])} "
                      f"and borders.json (polities.py) {sorted(borders['lineages'])}")
    for a, b in rc.get("presets", []):
        if not (y0 <= a <= yn and y0 <= b <= yn):
            errors.append(f"{where}/region.json presets: {a}-{b} is outside {y0}..{yn}")

    events = load(f"{rdir}/events.json")
    stories = load(f"{rdir}/stories.json")
    cities = load(f"{rdir}/cities.json")
    phys = load(f"{rdir}/physical.json") if os.path.exists(f"{rdir}/physical.json") else None
    event_keys = [e[0] for e in events]
    for key, y, lat, lon, kind in events:
        if kind not in types:
            errors.append(f"{where}/events.json {key}: type {kind!r} is not one of the page's TYPES {types}")
        if not y0 <= y <= yn:
            warnings.append(f"{where}/events.json {key}: year {y} is outside the timeline {y0}..{yn}")
    dupes = {k for k in event_keys if event_keys.count(k) > 1}
    if dupes:
        errors.append(f"{where}/events.json: duplicate keys {sorted(dupes)}")
    idents, lineages = set(borders["idents"]), set(borders["lineages"])
    chart_names = set()
    themes = [bool(ch.get("theme")) for ch in stories]
    if themes != sorted(themes):
        errors.append(f"{where}/stories.json: the chapters on a theme belong at the end, after the ones in order of time")
    for ch in stories:
        for r in ch.get("chart", []):
            if len(r) == 4 and isinstance(r[0], str) and all(isinstance(v, int) for v in r[1:]) and r[1] <= r[2] and r[3] >= 0:
                chart_names.add(r[0])
            else:
                errors.append(f"{where}/stories.json {ch['id']} chart: {r} should be [name key, from, to, lane]")
        told = [st.get("when", st["y"]) for st in ch["steps"]]  # the years the reader sees
        if told != sorted(told) or not ch["span"][0] <= told[0] <= told[-1] <= ch["span"][1]:
            errors.append(f"{where}/stories.json {ch['id']}: the steps' years {told} should run forward within {ch['span']}")
        for i, st in enumerate(ch["steps"]):
            if st.get("when") == st["y"]:
                errors.append(f"{where}/stories.json {ch['id']} step {i + 1}: \"when\" repeats the step's year")
            for k in st.get("ev", []):
                if k not in event_keys:
                    errors.append(f"{where}/stories.json {ch['id']} step {i + 1}: unknown event {k!r}")
            for k in st.get("hl", []):
                if k not in idents and k not in lineages:
                    errors.append(f"{where}/stories.json {ch['id']} step {i + 1}: {k!r} is neither a state nor a lineage")

    for name in ("relief.json", "shade.webp", "height.webp", "coast.webp"):
        if not os.path.exists(f"{rdir}/relief/{name}"):
            errors.append(f"{where}/relief/{name}: missing (built with scripts/build_relief.py)")
    seas = {s[0] for s in rc.get("seas", [])}
    routes = check_routes(where, load(f"{rdir}/routes.json"), stories, rc["window"]) if os.path.exists(f"{rdir}/routes.json") else set()
    art = load(f"{rdir}/art.json") if os.path.exists(f"{rdir}/art.json") else {}
    for ch, a in art.items():
        cid, _, n = ch.partition("/")  # a chapter's cover, or "chapter/step": a step's own picture
        size = {c["id"]: len(c["steps"]) for c in stories}.get(cid)
        if size is None or n and not (n.isdigit() and 1 <= int(n) <= size):
            errors.append(f"{where}/art.json: no chapter or step {ch!r}")
        if not (isinstance(a.get("w"), int) and isinstance(a.get("h"), int)):
            errors.append(f"{where}/art.json {ch}: no width and height")
        for f in (str(a.get("file")), *([] if n else ["-s".join(os.path.splitext(str(a.get("file"))))])):  # the picture, and a cover's small copy for the cards
            if not os.path.exists(f"{rdir}/art/{f}"):
                errors.append(f"{where}/art.json {ch}: no file art/{f}")
        if not str(a.get("source", "")).startswith("https://"):
            errors.append(f"{where}/art.json {ch}: no source link")

    # every name key the page may show
    names = {"_none"} | chart_names
    for y in years:
        for g in borders["topo"]["objects"][f"s{y}"]["geometries"]:
            p = g.get("properties") or {}
            names.update(k for k in (p.get("n"), p.get("o")) if k)
    for info in list(borders["idents"].values()) + list(borders["lineages"].values()):
        names.update(r[0] for r in info["names"])
    city_keys = {k for c in cities for _, k in c[3] if k}
    rivers = {r[0] for r in phys["riverLabels"]} if phys else set()
    ranges = {r[0] for r in phys["rangeLabels"]} if phys else set()

    check_told(rdir, where, stories, langs)
    extras = {}  # (chapter, step): {language file: how many quotations and questions}
    for code in langs:
        path = f"{rdir}/locales/{code}.json"
        tag = f"{where}/locales/{code}.json"
        if not os.path.exists(path):
            (errors if code == "en" else warnings).append(f"{tag}: missing; the page shows this region's English content")
            continue
        loc = load(path)
        sec = lambda k: loc.get(k) or {}
        for k in ("title", "subtitle", "map"):
            if k not in sec("ui"):
                errors.append(f"{tag} ui: no {k!r}")
        if len(loc.get("eras", [])) != len(rc["eras"]) - 1:
            errors.append(f"{tag} eras: {len(loc.get('eras', []))} names for {len(rc['eras']) - 1} eras")
        if loc.get("erasShort") and len(loc["erasShort"]) != len(rc["eras"]) - 1:
            errors.append(f"{tag} erasShort: {len(loc['erasShort'])} names for {len(rc['eras']) - 1} eras")
        if len(loc.get("periods", [])) != max(0, len(periods) - 1):
            errors.append(f"{tag} periods: {len(loc.get('periods', []))} names for {max(0, len(periods) - 1)} periods")
        for k in ("lanes", "lineages"):
            missing = lineages - set(sec(k))
            if missing:
                errors.append(f"{tag} {k}: missing {sorted(missing)}")
        missing = [k for k in event_keys if k not in sec("events")]
        if missing:
            errors.append(f"{tag} events: {len(missing)} missing, e.g. {missing[:5]}")
        extra = set(sec("events")) - set(event_keys)
        if extra:
            warnings.append(f"{tag} events: {len(extra)} not in events.json, e.g. {sorted(extra)[:5]}")
        for ch in stories:
            tx = sec("stories").get(ch["id"])
            if not tx:
                errors.append(f"{tag} stories: no {ch['id']!r}")
                continue
            if len(tx.get("steps", [])) != len(ch["steps"]):
                errors.append(f"{tag} stories.{ch['id']}: {len(tx.get('steps', []))} steps, stories.json has {len(ch['steps'])}")
            for i, st in enumerate(tx.get("steps", [])):
                long = st[2] if len(st) > 2 else None
                if long is not None and not (isinstance(long.get("p"), list) and all(len(f) == 2 for f in long.get("facts", []))):
                    errors.append(f"{tag} stories.{ch['id']} step {i + 1}: full text should be {{\"p\": [...], \"facts\": [[k, v], ...]}}")
                elif long is not None:
                    v, a = long.get("voices", []), long.get("asides", [])
                    if not all(len(x) == 4 and 0 <= x[0] <= len(long["p"]) and x[1] and x[3] for x in v) or not all(len(x) == 2 and all(x) for x in a):
                        errors.append(f"{tag} stories.{ch['id']} step {i + 1}: voices should be [after which paragraph, words, plain words or \"\", source], asides [question, answer]")
                    extras.setdefault((ch["id"], i + 1), {})[tag] = (len(v), len(a))
        ov = sec("overviews")
        odd = sorted(k for k in ov if not k.lstrip("-").isdigit() or int(k) not in years)
        if odd:
            errors.append(f"{tag} overviews: {odd} are not snapshot years")
        odd = sorted(k for k, v in ov.items() if not (isinstance(v, list) and len(v) == 2 and all(isinstance(t, str) and t for t in v)))
        if odd:
            errors.append(f"{tag} overviews: {odd} should be [title, text]")
        if ov:  # once a region has overviews, a snapshot without one opens on a bare list of events
            missing = [y for y in years if str(y) not in ov]
            if missing:
                warnings.append(f"{tag} overviews: none for {missing}")
        prof = sec("profiles")
        odd = sorted(k for k, v in prof.items() if not (isinstance(v, list) and len(v) == 2 and isinstance(v[0], str) and isinstance(v[1], str) and v[1]))
        if odd:
            errors.append(f"{tag} profiles: {odd} should be [dates and capital, text]")
        odd = sorted(set(prof) - names)
        if odd:
            warnings.append(f"{tag} profiles: {odd} are not names on the map")
        odd = sorted(k for k in sec("notes") if not k.lstrip("-").isdigit() or int(k) not in years)
        if odd:
            warnings.append(f"{tag} notes: {odd} are not snapshot years")
        for a, b in rc.get("presets", []):
            if f"{a}-{b}" not in sec("presets"):
                warnings.append(f"{tag} presets: no label for {a}-{b}")
        missing = sorted(k for k in city_keys if k not in sec("cities"))
        if missing:
            errors.append(f"{tag} cities: missing {missing}")
        # what the card of a town says, under the key of its last name: [where it is today, a few sentences]
        towns, own = sec("towns"), {[k for _, k in c[3] if k][-1] for c in cities}
        odd = sorted(k for k, v in towns.items() if not (isinstance(v, list) and len(v) == 2 and all(isinstance(t, str) and t for t in v)))
        if odd:
            errors.append(f"{tag} towns: {odd} should be [where it is today, text]")
        if towns and own - set(towns):
            warnings.append(f"{tag} towns: nothing on {sorted(own - set(towns))}")
        if set(towns) - own:
            warnings.append(f"{tag} towns: {sorted(set(towns) - own)} are not the last name of a town in cities.json")
        missing = sorted(k for k in names if k not in sec("names") and k.split("|")[0] not in sec("names"))
        if missing:
            warnings.append(f"{tag} names: {len(missing)} polity names untranslated, e.g. {missing[:5]}")
        for k, keys in (("routes", routes), ("art", set(art))):
            missing = sorted(keys - set(sec(k)))
            if missing:
                errors.append(f"{tag} {k}: missing {missing}")
            extra = sorted(set(sec(k)) - keys)
            if extra:
                warnings.append(f"{tag} {k}: {extra} are not used")
        # what each line on the map is: [name, when, a sentence]
        odd = sorted(k for k, v in sec("routes").items() if not (isinstance(v, list) and len(v) == 3 and all(isinstance(t, str) and t for t in v)))
        if odd:
            errors.append(f"{tag} routes: {odd} should be [name, when, a sentence]")
        told = {v[0] for v in sec("events").values()}
        same = sorted(k for k, v in sec("routes").items() if v[0] in told)
        if same:
            warnings.append(f"{tag} routes: {same} bear the name of an event, which stands on the same map")
        odd = sorted(k for k, v in sec("art").items() if not (isinstance(v, list) and len(v) == 2 and all(isinstance(t, str) and t for t in v)))
        if odd:
            errors.append(f"{tag} art: {odd} should be [title, artist, date and collection]")
        for k, keys in (("rivers", rivers), ("ranges", ranges), ("seas", seas)):
            missing = sorted(keys - set(sec(k)))
            if missing:
                warnings.append(f"{tag} {k}: missing {missing}")
        about = loc.get("about")
        if about is None:
            warnings.append(f"{tag}: no about (the footer's Sources and notes link is hidden)")
        elif not (isinstance(about, list) and all(isinstance(s, dict) and isinstance(s.get("h"), str)
                                                  and all(isinstance(t, str) for t in s.get("p", []))
                                                  and all(isinstance(i, list) and 1 <= len(i) <= 2 for i in s.get("items", []))
                                                  for s in about)):
            errors.append(f"{tag} about: should be [{{\"h\": heading, \"p\": [paragraphs], \"items\": [[text, url?], ...]}}, ...]")
        known = {"names": None, "lineages": lineages, "events": set(event_keys), "stories": {c["id"] for c in stories}}
        for kind, table in sec("aliases").items():
            if kind not in known:
                errors.append(f"{tag} aliases: unknown group {kind!r}")
            elif known[kind] is not None:
                bad = sorted(set(table) - known[kind])
                if bad:
                    errors.append(f"{tag} aliases.{kind}: unknown keys {bad}")
        text = "\n".join(texts_of([sec(k) for k in ("events", "stories", "profiles", "overviews")]))
        for other, own in sec("spellings").items():
            if own and own not in text:
                warnings.append(f"{tag} spellings: {other!r} leads to {own!r}, which no text contains")
    for (chapter, n), by in sorted(extras.items()):
        if len(set(by.values())) > 1:
            errors.append(f"{where} stories.{chapter} step {n}: the languages differ in quotations and questions: {by}")


def check_told(rdir, where, stories, langs):
    """the chapters told at length: read/<language>/<chapter>.json, the same blocks in every language"""
    parts = {"h": 2, "q": 4, "w": 6, "a": 3, "pic": 1}
    for ch in stories:
        shapes = {}
        for lang in langs:
            path = f"{rdir}/read/{lang}/{ch['id']}.json"
            if not os.path.exists(path):
                if ch.get("read"):
                    errors.append(f"{where}/read/{lang}/{ch['id']}.json: missing, stories.json says \"read\"")
                continue
            if not ch.get("read"):
                errors.append(f"{where}/read/{lang}/{ch['id']}.json: stories.json does not say \"read\"")
            told = load(path)
            if not (isinstance(told, dict) and isinstance(told.get("steps"), list) and told.get("sources") and all(len(x) == 2 and all(x) for x in told["sources"])):
                errors.append(f"{where}/read/{lang}/{ch['id']}.json: should be {{\"steps\": [[block, …], …], \"sources\": [[title, note], …]}}")
                continue
            told = told["steps"]
            if len(told) != len(ch["steps"]):
                errors.append(f"{where}/read/{lang}/{ch['id']}.json: {len(told)} steps, stories.json has {len(ch['steps'])}")
            for n, step in enumerate(told, 1):
                for b in step:
                    fine = bool(b) if isinstance(b, str) else isinstance(b, list) and b and parts.get(b[0]) == len(b) and all(
                        isinstance(v, int) and v != 0 if b[0] == "w" and k == 4 else isinstance(v, str) and (v or (b[0] == "q" and k == 2)) for k, v in enumerate(b))
                    if not fine:
                        errors.append(f"{where}/read/{lang}/{ch['id']}.json step {n}: not a block: {str(b)[:80]}")
            shapes[lang] = [["p" if isinstance(b, str) else f"w{b[4:5]}" if b[0] == "w" else b[0] for b in step] for step in told]  # a life is filed under the same year
        if len({str(s) for s in shapes.values()}) > 1:
            n = next((k for k, steps in enumerate(zip(*shapes.values()), 1) if any(s != steps[0] for s in steps)), 0)
            errors.append(f"{where}/read: {ch['id']} step {n}: the languages differ in their blocks")
    known = {ch["id"] for ch in stories}
    for path in sorted(glob.glob(f"{rdir}/read/*/*.json")):
        if os.path.basename(path)[:-5] not in known:
            errors.append(f"{where}/read: {os.path.basename(path)} belongs to no chapter")
    # "find the place" (play/<lang>.json): the same events in every language, in order of time, each of them inside a view;
    # and the names of today's areas in every language (where they stand is in play/areas.json)
    where_at = {e[0]: e[2:4] for e in load(f"{rdir}/events.json")}
    order, asked, snaps = list(where_at), {}, load(f"{rdir}/borders.json")["years"]
    spots = load(f"{rdir}/play/areas.json") if os.path.exists(f"{rdir}/play/areas.json") else {"views": [], "areas": {}}
    for path in sorted(set(glob.glob(f"{rdir}/play/*.json")) - {f"{rdir}/play/areas.json"}):
        told = load(path)
        if set(told["areas"]) != set(spots["areas"]):
            errors.append(f"{where}/play/{os.path.basename(path)}: areas differ from areas.json: {sorted(set(told['areas']) ^ set(spots['areas']))}")
        told = told["clues"]
        asked[os.path.basename(path)[:-5]] = keys = list(told)
        for k, v in told.items():
            if not (isinstance(v, list) and len(v) in (2, 3) and all(isinstance(x, str) and x for x in v[:2]) and (len(v) == 2 or v[2] in snaps)):
                errors.append(f"{where}/play/{os.path.basename(path)}: {k} should be [clue, today's region, (a snapshot's year)]")
        for k in set(keys) - set(order):
            errors.append(f"{where}/play/{os.path.basename(path)}: no event {k!r}")
        for k in set(keys) & set(order):
            lat, lon = where_at[k]
            if not any(w + 1 < lon < e - 1 and s + 1 < lat < n - 1 for (w, s), (e, n) in spots["views"]):
                errors.append(f"{where}/play/areas.json: no view has {k!r} well inside")
        if [k for k in order if k in keys] != [k for k in keys if k in order]:
            errors.append(f"{where}/play/{os.path.basename(path)}: not in the order of events.json")
    if asked and (set(langs) - set(asked) or len({tuple(v) for v in asked.values()}) > 1):
        errors.append(f"{where}/play: the languages do not ask for the same events")


def texts_of(v):
    """Every string in nested lists and objects."""
    if isinstance(v, str):
        yield v
    else:
        for x in v.values() if isinstance(v, dict) else v if isinstance(v, list) else ():
            yield from texts_of(x)


def main():
    langs, page_regions, unpublished, types = page_lists()
    regions = sys.argv[1:] or sorted(d for d in os.listdir(f"{ROOT}/regions") if os.path.isfile(f"{ROOT}/regions/{d}/region.json"))
    check_shared(langs, page_regions)
    check_deploy(page_regions, unpublished)
    check_fonts()
    check_globe(page_regions)
    check_pages(page_regions, unpublished)
    for rid in regions:
        if rid not in page_regions:
            warnings.append(f"regions/{rid}: not listed in REGIONS in index.html")
        check_region(rid, langs, types)
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"checked {', '.join(regions)} in {', '.join(langs)}: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
