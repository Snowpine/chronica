"""Writes the stories as plain web pages, for search engines and for the cards that a shared link shows.

    python3 scripts/build_pages.py          the pages, sitemap.xml and robots.txt
    python3 scripts/build_pages.py cards    the pictures of the cards too (needs Pillow)

read/<lang>/                       every chapter of every published region
read/<lang>/people/                everyone whose life is told in a long text, by era
read/<lang>/<region>/<chapter>/    one chapter in full, each step with a small map and a link to the large one
read/maps/<region>/<chapter>-<step>.svg   the small maps (scripts/step_maps.py)
404.html                           what an unknown address shows, in every language (wrangler.jsonc, "not_found_handling")
regions/<region>/art/<chapter>-card.jpg   its cover at 1200 x 630, the size link cards are shown at

The atlas shares a step as read/<lang>/<region>/<chapter>/?map=<step>: whoever makes a card reads the page's head, and a
browser goes straight on to that step in the atlas. Run it after changing stories, art or the texts it uses; check.py
says when the pages are out of date."""
import json, os, re, sys

import step_maps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARD = (1200, 630)


def load(path):
    with open(f"{ROOT}/{path}", encoding="utf-8") as f:
        return json.load(f)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def site():
    """the address, the languages and the published regions, as index.html gives them"""
    html = open(f"{ROOT}/index.html", encoding="utf-8").read()
    url = re.search(r'<meta property="og:url" content="([^"]+)">', html).group(1)
    langs = {code: (name, tag) for code, name, tag in
             re.findall(r'(\w+): \["([^"]+)", "([^"]+)"\]', re.search(r"const LOCALES = \{([^}]*)\}", html).group(1))}
    ids = lambda name: re.findall(r'"([\w-]+)"', re.search(rf"const {name} = \[([^\]]*)\]", html).group(1))
    hidden = ids("UNPUBLISHED")
    return url, langs, [r for r in ids("REGIONS") if r not in hidden]


class Text:
    """one language's words and year formats, as in index.html (tr, fy, fyr)"""
    def __init__(self, lang, region=None):
        base = load(f"locales/{lang}.json")
        loc = load(f"regions/{region}/locales/{lang}.json") if region else {}
        self.ui, self.regions = {**base["ui"], **loc.get("ui", {})}, base["regions"]
        self.stories, self.art, self.eras = loc.get("stories", {}), loc.get("art", {}), loc.get("eras", [])
        self.names, self.short, self.events = loc.get("names", {}), loc.get("short", {}), loc.get("events", {})
        self.circa = load(f"regions/{region}/region.json").get("circa", -10**6) if region else -10**6

    def tr(self, key, **params):
        return re.sub(r"\{(\w+)\}", lambda m: str(params.get(m.group(1), "")), self.ui[key])

    def forms(self, key):
        """the forms a state's name can take on a map, the fullest first (index.html, labelNames)"""
        src = key.split("|")[0]
        full = self.names.get(key) or self.names.get(src) or src
        found = [full, self.short.get(key) or self.short.get(src), re.sub(r"\s*[（(][^（）()]*[）)]$", "", full)]
        return list(dict.fromkeys(f for f in found if f))

    def bare(self, y):
        return self.tr("bc", y=-y) if y < 0 else str(y)

    def fy(self, y):
        return self.tr("circa", y=self.bare(y)) if y < self.circa else self.bare(y)

    def fyr(self, a, b):
        if a == b:
            return self.fy(a)
        return self.tr("circa", y=f"{self.bare(a)}–{self.bare(b)}") if b < self.circa else f"{self.fy(a)}–{self.fy(b)}"


def cut(text, n):
    """the first sentences of a text, up to about n characters"""
    if len(text) <= n:
        return text
    ends = [m.end() for m in re.finditer(r"[。！？]|[.!?](?= )", text[:n + 1])]
    return text[:ends[-1]].strip() if ends and ends[-1] > n / 2 else text[:n].rsplit(" ", 1)[0].rstrip("，、；,; ") + "…"


def page(url, langs, lang, path, up, title, about, image, main, *, bar, extra="", kind="article"):
    alt = "\n".join(f'<link rel="alternate" hreflang="{code}" href="{url}{path.format(lang=code)}">' for code in langs)
    others = "".join(f'<a href="{up}{path.format(lang=code)}" hreflang="{code}" lang="{tag}">{esc(name)}</a>'
                     for code, (name, tag) in langs.items() if code != lang)
    return f"""<!doctype html>
<html lang="{langs[lang][1]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{extra}<title>{esc(title)}</title>
<meta name="description" content="{esc(about)}">
<link rel="canonical" href="{url}{path.format(lang=lang)}">
{alt}
<link rel="alternate" hreflang="x-default" href="{url}{path.format(lang="en")}">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="{esc(Text(lang).tr("site"))}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(about)}">
<meta property="og:url" content="{url}{path.format(lang=lang)}">
<meta property="og:image" content="{url}{image[0]}">
<meta property="og:image:width" content="{image[1]}">
<meta property="og:image:height" content="{image[2]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="stylesheet" href="{up}fonts/fonts.css">
<link rel="stylesheet" href="{up}css/read.css">
<script type="module" src="{up}js/read.js"></script>
</head>
<body>
<header class="bar">{bar}<nav>{others}</nav></header>
{main}
</body>
</html>
"""


def contents(t, rows):
    """the page's own contents: beside the text and always in view, on a phone behind a button (js/read.js); a row is
    (link, year, title, [(link, year, title) under it])"""
    row = lambda href, year, title: f'<a href="{href}">{f"<span>{year}</span>" if year else ""}{esc(title)}</a>'
    under = lambda rows: f'<ol>{"".join(f"<li>{row(*r)}</li>" for r in rows)}</ol>' if rows else ""
    name = esc(t.tr("page.toc"))
    return f"""<nav class="toc" aria-label="{name}">
<h2>{name}</h2>
<ol>{"".join(f"<li>{row(href, year, title)}{under(more)}</li>" for href, year, title, more in rows)}</ol>
<a class="up" href="../../">{esc(t.tr("page.all"))}</a>
</nav>"""


def refs(t, html, to):
    """a chapter named in a text (locale "story.ref": the chapter 'The Silk Road') is a link to it"""
    for cid, tx in t.stories.items():
        name = esc(t.tr("story.ref", t=tx["title"]))
        html = html.replace(name, name.replace(esc(tx["title"]), f'<a href="{to.format(id=cid)}">{esc(tx["title"])}</a>'))
    return html


def telling(t, n, blocks, shot):
    """a step of a chapter told at length (regions/<id>/read/<language>/<chapter>.json) and its headings for the contents.
    A block is a paragraph or ["h", heading], ["q", words of the time, plain words, source], ["w", person, years, life,
    the year they are filed under, who they were], ["a", question, answer], or ["pic"], where the step's picture stands
    if not after the first paragraph (and what a paragraph leads up to)"""
    out, heads, lives, put = [], [], 0, ["pic"] in blocks
    for b in blocks:
        if isinstance(b, str):
            out.append(f"<p>{refs(t, esc(b), '../{id}/')}</p>")
            if shot and not put and b[-1] not in "：:":
                out.append(shot.rstrip())
                put = True
        elif b[0] == "pic":
            out.append(shot.rstrip())
        elif b[0] == "h":
            heads.append((f"#{n}-{len(heads) + 1}", "", b[1]))
            out.append(f'<h3 id="{heads[-1][0][1:]}">{esc(b[1])}</h3>')
        elif b[0] == "q":
            plain = f'<p class="plain">{esc(b[2])}</p>' if b[2] else ""
            out.append(f"<blockquote><p>{esc(b[1])}</p>{plain}<footer>{esc(b[3])}</footer></blockquote>")
        elif b[0] == "w":
            lives += 1
            out.append(f'<aside class="who" id="{n}-w{lives}"><small><a href="../../people/">{esc(t.tr("page.who"))}</a></small><h4>{esc(b[1])} <span>{esc(b[2])}</span></h4><p>{esc(b[3])}</p></aside>')
        else:
            out.append(f'<aside class="ask"><h4>{esc(b[1])}</h4><p>{esc(b[2])}</p></aside>')
    return "\n".join(out) + "\n", heads


def words(lang, texts):
    """how long a text is: characters in Chinese, words elsewhere; and the minutes it takes"""
    n = sum(len(re.findall(r"[\u3400-\u9fff]|\d+", s)) if lang == "zh" else len(s.split()) for s in texts)
    return f"{round(n, -2):,}", max(1, round(n / (400 if lang == "zh" else 230)))


def flat(o):
    return [o] if isinstance(o, str) else [s for v in (o[:4] if o[:1] == ["w"] else o) for s in flat(v)] if isinstance(o, list) else []


def chapter_page(url, langs, lang, region, chapters, i, art, years, maps, events):
    t, up = Text(lang, region), "../../../../"
    c = chapters[i]
    tx, pic = t.stories[c["id"]], art.get(c["id"])
    path = f"read/{{lang}}/{region}/{c['id']}/"
    atlas = f"{up}?region={region}&amp;lang={lang}"
    at = lambda n: f"{atlas}#{c['id']}" + (f"/{n}" if n > 1 else "")
    when = lambda s: s.get("when", s["y"])
    rich = load(f"regions/{region}/read/{lang}/{c['id']}.json") if c.get("read") else None
    toc, steps, told = [], [], []
    for n, (s, (title, lead, *more)) in enumerate(zip(c["steps"], tx["steps"]), 1):
        more = more[0] if more else {}
        shown = max((y for y in years if y <= s["y"]), default=years[0])
        of = f" <small>{esc(t.tr('story.map', y=t.fy(shown)))}</small>"
        file, svg = maps[c["id"], n]
        names = "".join(f'<span class="{kind}" style="left:{x}%;top:{y}%">{esc(name)}</span>'
                        for name, kind, x, y in step_maps.place(svg, t.forms, {k: v[0] for k, v in t.events.items()}))
        see = f"""<div class="map">
<a href="{at(n)}" aria-label="{esc(t.tr("page.map"))}"><img src="{up}{file}" width="{step_maps.W}" height="{step_maps.H}" alt="" loading="lazy">{names}</a>
<p><a href="{at(n)}">{esc(t.tr("page.map"))}</a>{of}</p>
</div>"""
        facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in more.get("facts", []))
        own = art.get(f"{c['id']}/{n}")  # the step's own picture stands after the first paragraph
        shot = ""
        if own:
            cap, by = t.art.get(f"{c['id']}/{n}", ["", ""])
            shot = f"""<figure class="pic"><a href="{up}regions/{region}/art/{own["file"]}"><img src="{up}regions/{region}/art/{own["file"]}" width="{own["w"]}" height="{own["h"]}" alt="{esc(cap)}" style="aspect-ratio: {max(1.25, own["w"] / own["h"]):.3f}" loading="lazy"></a>
<figcaption>{esc(cap)}<br>{esc(by)} · <a href="{esc(own["source"])}" rel="noopener">{esc(own.get("via", "Wikimedia Commons"))}</a></figcaption></figure>
"""
        heads = []
        paras = [f"<p>{esc(p)}</p>" + chr(10) for p in more.get("p", [])]
        said = lambda k: "".join(f"""<blockquote><p>{esc(words)}</p>{f'<p class="plain">{esc(plain)}</p>' if plain else ""}<footer>{esc(source)}</footer></blockquote>\n"""
                                 for at_p, words, plain, source in more.get("voices", []) if at_p == k)
        body = said(0) + "".join(p + (shot if k == 1 else "") + said(k) for k, p in enumerate(paras, 1)) if paras else shot
        body += "".join(f'<details class="aside"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n' for q, a in more.get("asides", []))
        if rich:
            body, heads = telling(t, n, rich["steps"][n - 1], shot)
        told += [lead, *flat(rich["steps"][n - 1] if rich else [more.get("p", []), [v[1:] for v in more.get("voices", [])], more.get("asides", [])])]
        toc.append((f"#{n}", t.fy(when(s)), title, heads))
        steps.append(f"""<section id="{n}">
<p class="when">{t.fy(when(s))}</p>
<h2>{esc(title)}</h2>
<p class="lead">{esc(lead)}</p>
{see}
{body}{f'<dl aria-label="{esc(t.tr("read.facts"))}">{facts}</dl>' + chr(10) if facts else ""}</section>""")
    # what happened in the chapter, year by year: the events marked on its maps
    keys = {k for s in c["steps"] for k in s.get("ev", [])}
    dates = [(y, k, *t.events[k]) for k, y, *_ in events if k in keys]
    toc.append(("#dates", "", t.tr("page.dates"), []))
    steps.append(f"""<section id="dates" class="dates">
<h2>{esc(t.tr("page.dates"))}</h2>
{chr(10).join(f'<details><summary><span>{t.fy(y)}</span>{esc(name)}</summary><p>{esc(text)} <a href="{atlas}#{f"{-y}bc" if y < 0 else y}/event:{k}">{esc(t.tr("page.map"))}</a></p></details>' for y, k, name, text in dates)}
</section>""")
    if rich:  # the books a long text rests on: [title, note]
        toc.append(("#sources", "", t.tr("page.sources"), []))
        steps.append(f"""<section id="sources" class="sources">
<h2>{esc(t.tr("page.sources"))}</h2>
<ul>{"".join(f"<li><b>{esc(title)}</b> {esc(note)}</li>" for title, note in rich["sources"])}</ul>
</section>""")
    n, minutes = words(lang, told)
    figure = ""
    if pic:
        cap, by = t.art.get(c["id"], ["", ""])
        pos = f' style="object-position: {pic["pos"]}"' if pic.get("pos") else ""
        figure = f"""<figure><a href="{up}regions/{region}/art/{pic["file"]}"><img src="{up}regions/{region}/art/{pic["file"]}" width="{pic["w"]}" height="{pic["h"]}" alt="{esc(cap)}"{pos}></a>
<figcaption>{esc(cap)}<br>{esc(by)} · <a href="{esc(pic["source"])}" rel="noopener">{esc(pic.get("via", "Wikimedia Commons"))}</a></figcaption></figure>
"""
    link = lambda j, key: f'<a href="../{chapters[j]["id"]}/"><small>{esc(t.tr(key))}</small><b>{esc(t.stories[chapters[j]["id"]]["title"])}</b></a>' if 0 <= j < len(chapters) else "<span></span>"
    title = f"{tx['title']} · {t.fyr(*c['span'])} · {t.ui['title']}"
    image = (f"regions/{region}/art/{c['id']}-card.jpg", *CARD) if pic else ("og.png", *CARD)
    about = tx["lede"] + ("" if lang == "zh" else " ") + cut(tx["steps"][0][1], 90 if lang == "zh" else 170)
    data = {"@context": "https://schema.org", "@type": "Article", "headline": tx["title"], "description": tx["lede"],
            "inLanguage": langs[lang][1], "image": url + image[0], "mainEntityOfPage": url + path.format(lang=lang),
            "isPartOf": {"@type": "WebSite", "name": t.tr("site"), "url": url}}
    go = (f'<script>{{ const n = new URLSearchParams(location.search).get("map"); // shared from the atlas: on to the map\n'
          f'if (n !== null) location.replace("{up}?region={region}&lang={lang}#{c["id"]}" + (+n > 1 ? "/" + +n : "")); }}</script>\n')
    main = f"""<main>
<article data-chapter="{region}/{c["id"]}" data-on="{esc(t.tr("read.on"))}">
{figure}<div class="book">
<div class="head">
<p class="span">{t.fyr(*c["span"])}</p>
<h1>{esc(tx["title"])}</h1>
<p>{esc(tx["lede"])}</p>
<p class="size">{esc(t.tr("page.size", n=n, m=minutes))}</p>
<a class="open" href="{at(1)}">{esc(t.tr("page.map"))}</a>
</div>
{contents(t, toc)}
<div class="text">
{chr(10).join(steps)}
</div>
</div>
</article>
<nav class="more">{link(i - 1, "page.prev")}{link(i + 1, "page.next")}</nav>
</main>"""
    head = go + f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>\n'
    bar = f'<a class="home" href="{atlas}">{esc(t.ui["title"])}</a><a href="../../">{esc(t.tr("page.all"))}</a>'
    return page(url, langs, lang, path, up, title, about, image, main, bar=bar, extra=head)


def people_page(url, langs, lang, regions):
    """everyone whose life stands in a chapter told at length: by region and era, with a field to find them (js/read.js)"""
    t, up, count = Text(lang), "../../../", 0
    parts, jump = [], []
    for r, chapters, *_ in sorted(regions, key=lambda g: list(t.regions).index(g[0])):
        rt, conf, folk = Text(lang, r), load(f"regions/{r}/region.json"), []
        for c in (c for c in chapters if c.get("read")):
            told = {code: load(f"regions/{r}/read/{code}/{c['id']}.json")["steps"] for code in langs}
            for n, step in enumerate(told[lang], 1):
                lives = lambda code: [b for b in told[code][n - 1] if b[0] == "w"]
                for k, (_, name, years, _, year, who) in enumerate(lives(lang), 1):
                    # the name in the other languages is searched too
                    folk.append((year, name, years, who, f"../{r}/{c['id']}/#{n}-w{k}", " ".join(lives(code)[k - 1][1] for code in langs if code != lang)))
        count += len(folk)
        folk.sort(key=lambda p: p[0])
        names, starts = rt.eras, conf["eras"]
        groups = [(names[i], f"{rt.bare(a)}–{rt.bare(b)}", a, b) for i, (a, b) in enumerate(zip(starts, starts[1:]))]
        groups.append((rt.tr("page.after", y=conf["end"]), "", starts[-1], 10**6))
        links, sections = [], []
        for i, (era, span, a, b) in enumerate(groups):
            rows = "\n".join(f'<li data-s="{esc(other)}"><a href="{href}"><b>{esc(name)}</b> <span>{esc(years)}</span><small>{esc(who)}</small></a></li>'
                             for year, name, years, who, href, other in folk if a <= year < b)
            if rows:
                links.append(f'<a href="#{r}-{i}">{esc(era)}</a>')
                sections.append(f'<section id="{r}-{i}">\n<h3>{esc(era)}{f" <span>{span}</span>" if span else ""}</h3>\n<ul>{rows}</ul>\n</section>')
        name = t.tr(f"place.{r}") if f"place.{r}" in t.ui else t.regions[r][0]
        jump.append(f'<p class="jump"><b>{esc(name)}</b>{"".join(links)}</p>')
        parts.append(f'<div class="land">\n<h2>{esc(name)}</h2>\n{chr(10).join(sections)}\n</div>')
    about = t.tr("page.peopleAbout", n=count)
    title = f'{t.tr("page.people")} · {t.tr("site")}'
    main = (f'<main class="all people" data-found="{esc(t.tr("page.found", n="{n}"))}" data-none="{esc(t.tr("page.none"))}">\n<h1>{esc(t.tr("page.people"))}</h1>\n<p>{esc(about)}</p>\n'
            f'<form class="find" role="search" hidden><input type="search" aria-label="{esc(t.tr("page.find"))}" placeholder="{esc(t.tr("page.find"))}" autocomplete="off" spellcheck="false"><output></output></form>\n'
            f'<nav class="eras">{chr(10).join(jump)}</nav>\n{chr(10).join(parts)}\n</main>')
    bar = f'<a class="home" href="{up}?lang={lang}">{esc(t.tr("site"))}</a><a href="../">{esc(t.tr("page.all"))}</a>'
    return page(url, langs, lang, "read/{lang}/people/", up, title, about, ("og.png", *CARD), main, bar=bar, kind="website")


def index_page(url, langs, lang, regions):
    t, up = Text(lang), "../../"
    parts, jump = [], []
    for r, chapters, art, *_ in sorted(regions, key=lambda g: list(t.regions).index(g[0])):  # in the order of the locale's "regions"
        rt = Text(lang, r)
        cards, themes = [], []
        for c in chapters:
            tx, pic = rt.stories[c["id"]], art.get(c["id"])
            pos = f' style="object-position: {pic["pos"]}"' if pic and pic.get("pos") else ""
            img = f'<img src="{up}regions/{r}/art/{pic["file"][:-5]}-s.webp" alt="" loading="lazy" width="640" height="336"{pos}>' if pic else ""
            (themes if c.get("theme") else cards).append(f'<li><a href="{r}/{c["id"]}/">{img}<span>{rt.fyr(*c["span"])}</span><b>{esc(tx["title"])}</b><small>{esc(tx["lede"])}</small></a></li>')
        name, sub = t.regions[r]
        jump.append(f'<a href="#{r}">{esc(name)}</a>')
        more = f'\n<h3>{esc(t.tr("stories.theme"))}</h3>\n<ul>{chr(10).join(themes)}</ul>' if themes else ""
        parts.append(f'<section id="{r}">\n<h2>{esc(name)}</h2>\n<p>{esc(sub)} · <a href="{up}?region={r}&amp;lang={lang}">{esc(t.tr("page.open"))}</a></p>\n<ul>{chr(10).join(cards)}</ul>{more}\n</section>')
    jump.append(f'<a href="people/">{esc(t.tr("page.people"))}</a>')
    title = f'{t.tr("page.all")} · {t.tr("site")}'
    main = f'<main class="all" data-on="{esc(t.tr("read.on"))}" data-done="{esc(t.tr("read.done", n="{n}"))}">\n<h1>{esc(t.tr("page.all"))}</h1>\n<p>{esc(t.tr("page.about"))}</p>\n<p class="jump">{"".join(jump)}</p>\n{chr(10).join(parts)}\n</main>'
    bar = f'<a class="home" href="{up}?lang={lang}">{esc(t.tr("site"))}</a>'
    return page(url, langs, lang, "read/{lang}/", up, title, t.tr("page.about"), ("og.png", *CARD), main, bar=bar, kind="website")


def lost_page(langs):
    """served at any depth, so its links start from the root; the reader's own language comes first"""
    parts = []
    for code, (name, tag) in langs.items():
        t = Text(code)
        parts.append(f'<section lang="{tag}" data-lang="{code}">\n<h1>{esc(t.tr("page.lost"))}</h1>\n<p>{esc(t.tr("page.lostText"))}</p>\n'
                     f'<p><a class="open" href="/?lang={code}">{esc(t.tr("page.open"))}</a> <a href="/read/{code}/">{esc(t.tr("page.all"))}</a></p>\n</section>')
    return f"""<!doctype html>
<html lang="{next(iter(langs.values()))[1]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>404 · {esc(" · ".join(Text(code).tr("site") for code in langs))}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/css/read.css">
</head>
<body>
<main class="lost">
{chr(10).join(parts)}
</main>
<script>{{ const mine = navigator.languages.map(l => document.querySelector(`[data-lang="${{l.split("-")[0]}}"]`)).find(Boolean); if (mine) mine.parentNode.prepend(mine); }}</script>
</body>
</html>
"""


def build():
    """every file and what it should hold: {path: text}"""
    url, langs, ids = site()
    regions = [(r, load(f"regions/{r}/stories.json"), load(f"regions/{r}/art.json") if os.path.exists(f"{ROOT}/regions/{r}/art.json") else {},
                load(f"regions/{r}/borders.json")["years"], load(f"regions/{r}/events.json")) for r in ids]
    out, pages = {}, ["read/{lang}/", "read/{lang}/people/"]
    for lang in langs:
        out[f"read/{lang}/index.html"] = index_page(url, langs, lang, regions)
        out[f"read/{lang}/people/index.html"] = people_page(url, langs, lang, regions)
    for r, chapters, art, years, events in regions:
        drawer = step_maps.Region(r)
        maps = {(c["id"], n): drawer.step(c["id"], n, s) for c in chapters for n, s in enumerate(c["steps"], 1)}
        out.update(maps.values())
        for i, c in enumerate(chapters):
            pages.append(f"read/{{lang}}/{r}/{c['id']}/")
            for lang in langs:
                out[f"read/{lang}/{r}/{c['id']}/index.html"] = chapter_page(url, langs, lang, r, chapters, i, art, years, maps, events)
    alts = lambda p: "".join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{url}{p.format(lang=code)}"/>' for code in langs)
    rows = [f"<url><loc>{url}</loc></url>"] + [f"<url><loc>{url}{p.format(lang=lang)}</loc>{alts(p)}</url>" for p in pages for lang in langs]
    out["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    out["404.html"] = lost_page(langs)
    out["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n"
    return out


def cards():
    """the covers cut to the shape of a link card, around the same point as in the atlas (art.json "pos")"""
    from PIL import Image
    for r in site()[2]:
        for ch, pic in load(f"regions/{r}/art.json").items():
            if "/" in ch:  # a step's picture, not a cover
                continue
            im = Image.open(f"{ROOT}/regions/{r}/art/{pic['file']}").convert("RGB")
            px, py = (float(v.rstrip("%")) / 100 for v in pic.get("pos", "50% 50%").split())
            k = min(im.width / CARD[0], im.height / CARD[1])
            w, h = CARD[0] * k, CARD[1] * k
            x, y = (im.width - w) * px, (im.height - h) * py
            path = f"{ROOT}/regions/{r}/art/{ch}-card.jpg"
            im.resize(CARD, Image.LANCZOS, box=(x, y, x + w, y + h)).save(path, quality=72, optimize=True, progressive=True)


def main():
    if "cards" in sys.argv[1:]:
        cards()
    files = build()
    for path, text in files.items():
        os.makedirs(os.path.dirname(f"{ROOT}/{path}") or ROOT, exist_ok=True)
        with open(f"{ROOT}/{path}", "w", encoding="utf-8") as f:
            f.write(text)
    print(f"{len(files)} files, {sum(len(t.encode()) for t in files.values()) / 1e6:.1f} MB")
    for path in stale(files):
        print(f"no longer needed: {path}")


def stale(files):
    """pages left over from chapters, regions or languages that are gone"""
    return sorted(p for d, _, names in os.walk(f"{ROOT}/read") for n in names
                  if not n.startswith(".") and (p := os.path.relpath(f"{d}/{n}", ROOT).replace(os.sep, "/")) not in files)


if __name__ == "__main__":
    main()
