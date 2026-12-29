# Chronica · 寰宇古今

[中文说明](README.zh.md)

Chronica is a historical atlas built region by region. The first region is *Europe Through the Ages* (欧洲历史地图), which covers Europe from 700 BC to AD 2000: 73 border snapshots, the territory that changed hands between each pair of them, 418 events and 28 story chapters, three of them on themes (the Renaissance, the ocean and the slave trade, science). Every story step has a short lead beside the map and a long text for the reading view and the plain pages. The interface and all content are available in English and Chinese.

The page code itself is region-neutral: everything specific to a region lives in its folder under `regions/`, so another region (East Asia, the Middle East, …) can be added next to Europe without changing the page's code. The second region, *China Through the Ages* (中国历史地图), covers China and its neighbours from the traditional start of the Xia (c. 2070 BC) to the end of the Qing in 1912: 82 border snapshots, every one of them corrected or redrawn for this atlas because the source is coarse for China, 444 events, 88 cities with their names through history, and 26 story chapters, all told at length; four are on themes (the Silk Road, the sea trade, inventions and science, literature).

The site opens on a 3D globe that shows both regions in the same year on one time axis. The maps are drawn on shaded terrain, which can be tilted into relief.

**Try it at https://c.ilewen.com**

## What it does

- **Opening**: a globe with the states of China and Europe through time, on two era strips over one axis. Play it or drag the year, turn the globe, and enter either map at the year shown; a click on a state opens its map with that state selected. "Read the stories" leads to the list of all chapters. The Silk Road is drawn between 120 BC and AD 1450.
- **Explore**: choose an era, then one of its maps by name, at the foot of the page; or press play to watch borders change. The full timeline opens with the button beside play, and by itself while the map plays. The tab on the edge of this bar folds it away, leaving the year and its buttons in the corner. The left edge of the text panel can be drawn to another width (340 to 640 px, at most half the window); a double click resets it. Both are kept in the browser; neither is there on a phone, and Compare always shows the bar whole. Hatched areas mark this snapshot's territorial changes. Click a state to read about it, see its name history and an area chart, and go on to a story that tells of it. On a phone a small card over the map names what you tapped; tap it for the rest. Click a town to read what it was, whose it was that year, its names through time and what happened there; a town whose name finds no room is left out until the map is closer. Click an event to read about it; most lead on to the story that tells it. The marks of events that share a town stand round it, and the key to their shapes is above the list of events. Click a coloured lane (the "Powers" button left of the full timeline opens them) to follow a lineage such as France or Russia across renamings.
- **Story**: chapters such as *The Century of Athens* or *The Age of Napoleon*, each a sequence of steps that moves the map. The list has two tabs: "By period" follows the course of time, "Themes" holds chapters that cross many periods, such as *The Silk Road*. Campaigns, voyages, migrations and trade routes draw themselves on it, with a sentence on what each line is under the step and at the pointer, each chapter opens with a historical picture, and most steps show one of their own, with its maker, date and collection; click a picture to see it whole and large. Under its lead each step shows a few key facts, and in some chapters words of the time with their source; the rest waits in rows that open in place: "More on this step" for the full text, and in some chapters questions that weigh causes or a dispute among historians. "Read in full" opens the reading view: the chapter on the right, the map on the left following the section you are reading. The atlas remembers where you left off in each chapter, in your browser and nowhere else: the list offers the chapter you read last, and a chapter you open again offers the section you had reached.
- **Compare**: two maps side by side with a draggable divider. Click the left or the right card at the foot of the page, then choose that side's era and map as in Explore. The panel lists the largest states of both maps next to each other, the states that grew or shrank most, and the events in between.
- **Search** (`/`): states, lineages, cities (also under their former names), events and stories, including common nicknames such as *HRE*, *WWII*, 神罗, 一战. It also reads the texts themselves, so a person or thing that has no entry of its own (*Nightingale*, 秦始皇) leads to the story step or event that tells of it, in this region or in another. The chapters told at length are searched section by section: a result opens the reading view at the paragraph, with the words marked. They are fetched only when you type (about 450 KB for a region), so the page itself stays light. Two words with a space between them find the sections that hold both. When nothing matches, it offers the names a slip or two away (*napolean*, 拿坡仑).
- **Regions**: the title at the top left opens a picture for each region; click one to go there. The year stays the same.
- **Links**: the address always reflects the view, so any view can be shared (see [Links](#links)). The browser's Back button goes from the reading view to the chapter, to the list, to the map, as each was left.

## Running it locally

There is no build step and nothing to install besides Python 3. Get the code:

```bash
git clone https://github.com/Snowpine/chronica.git
```

The page reads its data with `fetch`, so it needs a local web server rather than opening the file directly. The terrain, the tilt and the globe need WebGL 2; without it the maps are flat and the opening is a plain page. From any directory:

```bash
python3 path/to/chronica/scripts/serve.py
```

Then open http://localhost:8000 and press Ctrl+C to stop. If port 8000 is in use, pass another one: `serve.py 8001`.

## Language

The page picks its language in this order:

1. `?lang=<code>` in the address, e.g. `http://localhost:8000/?lang=zh`;
2. the language last chosen with the language button (stored in the browser);
3. the first of the browser's preferred languages that the atlas has (any `zh-*` counts as Chinese);
4. English.

The language button in the top right cycles through the languages listed in `LOCALES` in `index.html`.

## Project layout

```
chronica/
  index.html                 the page and most of its code; neither region- nor language-specific
  css/atlas.css              all styles
  css/read.css               the styles of the plain story pages
  404.html                   what an unknown address shows                                  — built
  js/ground.js               the map's ground: terrain, painted states, dissolves, tilt (WebGL 2)
  js/opening.js              the opening globe
  js/search.js               the search in the texts: stories (short and long), events, descriptions
  js/read.js                 the plain story pages: their contents, going on where the reader left off, finding people
  js/play.js                 "find the place": the questions, the distances and the result; loaded when first opened
  js/place.js                where the reader left off in each chapter (atlas and plain pages)
  js/vendor/                 d3 and TopoJSON client, unchanged
  fonts/                     the fonts, cut to the characters in use (see Fonts)            — built
  globe/                     what the opening globe draws, from all regions                 — built
  read/                      the stories as plain pages, by language and region (see Story pages) — built
  sitemap.xml  robots.txt    what search engines read first                                 — built
  icon.svg                   the icon artwork; favicon.svg, apple-touch-icon.png and icon-512.png are made from it
  site.webmanifest           the name and icon used when the site is added to a phone's home screen
  og.png                     the image shown when a link to the site is shared
  locales/
    en.json  zh.json         interface text (buttons, labels, help), shared by every region
  regions/
    europe/
      region.json            map window, projection, opening view and year, eras, time scale, lineage colours, compare presets
      borders.json           border snapshots (TopoJSON), territorial changes, area series     — built
      physical.json          rivers, lakes, mountain ranges                                     — built
      relief/                hillshade, heights and coastline in the region's projection        — built
      events.json            events: [key, year, latitude, longitude, type]
      stories.json           story chapters: per step a year (and `when`, if the map that shows it is of another year), a map box, highlighted states, events; optionally a chart
      cities.json            cities: [latitude, longitude, rank, [[from year, name key], …]]
      overviews.json         the main powers of each snapshot, for its overview: {year: [identity id, …]}
      routes.json            optional: campaigns, voyages, migrations and trade drawn at story steps
      art.json  art/         optional: a cover per story chapter and pictures for its steps; the -card.jpg files are built
      cover.webp             the picture in the region picker, cut from one of them
      read/<language>/<chapter>.json   optional: a chapter told at length (see Story pages)
      locales/
        en.json  zh.json     the region's content: names, eras, events, stories, search aliases
      polities.py            how to read the border source: snapshots, lineages, corrections
      physical.py            which rivers and mountain ranges to draw and label
      sources/               optional: border snapshots the region draws itself (see Own snapshots)
  scripts/
    make_data.py             rebuilds a region's borders.json or physical.json from the sources
    build.py                 step of make_data.py: merges polities, computes changes and series
    build_physical.py        step of make_data.py: picks rivers, lakes and ranges
    build_relief.py          bakes the terrain images of a region or of the globe
    topopack.py              the compact form in which borders.json stores its lines
    build_fonts.py           cuts the fonts to the characters the atlas uses
    build_globe.py           gathers the regions' borders and texts for the opening globe
    build_pages.py           writes the stories as plain pages, the sitemap, the 404 page and the sharing pictures
    step_maps.py             draws the small map of each story step for those pages
    check.py                 checks regions and locales for gaps
    serve.py                 local preview server
  wrangler.jsonc             Cloudflare deployment (see Deploying)
  .assetsignore              what the deployment leaves out
  _headers                   how long browsers may keep files (Cloudflare)
  LICENSE                    GPL-3.0
```

Years are integers throughout, negative for BC (`-500` is 500 BC); there is no year 0.

## region.json

| Field | Meaning |
|---|---|
| `window` | `[[west, south], [east, north]]` in degrees. The sources are clipped to it, and it is the area of sea drawn behind the land. |
| `projection` | A [d3-geo](https://d3js.org/d3-geo) projection name without the `geo` prefix, plus settings to call on it, e.g. `{"type": "ConicConformal", "parallels": [40, 62], "rotate": [-15, 0]}`. |
| `focus` | Points the opening view must contain; the map fits the smallest view around them. |
| `core` | Optional `[[west, south], [east, north]]`, or a list of such boxes. Territorial changes inside it are listed before those at the edges of the window. Defaults to `window`. |
| `start`, `end` | The opening year, and the year the timeline ends. The timeline starts at the first era boundary (see `eras`). |
| `eras` | Era boundaries, from the start of the timeline to `end`; the locales name the eras in between. The first may come before the first border snapshot, which then stands for the years before it (China: the timeline starts with the Xia in 2070 BC, the first snapshot is of 1750 BC). |
| `periods` | Optional. Broader periods made of whole eras, given as boundaries taken from `eras` (Europe: ancient, medieval, modern). Where the timeline is too narrow for an era's name, as on a phone, the eras of that period merge into one bar labelled with the period's name. |
| `scale` | The timeline's time scale: `[year, share]` pairs from `[first year, 0]` to `[end, 1]`, linear in between. Give sparse periods a smaller share. |
| `circa` | Optional. Dates before this year are approximate and shown as "c. 1600 BC" / "约前1600" (China: 841 BC, the first year of the Gonghe regency, where the exact chronology begins). |
| `denseFrom` | Optional. Before this year, "recent events" reach back 100 years instead of 25, and the timeline counts events per half-century instead of per decade. |
| `lineages` | `{id: [light colour, dark colour]}` for each lineage in `polities.py`, in the order of the timeline lanes. |
| `colours` | Optional. `{name: [light colour, dark colour]}`: colours for states that `OWN_COLOUR` in `polities.py` takes out of their lineage's colour. |
| `seas` | Optional `[[name key, longitude, latitude, rank], …]`: names of seas. Rank 1 shows at every zoom, 2 and 3 from closer in; a name moves a little to stay on open water, or is left out. |
| `presets` | Optional `[[left year, right year], …]` shortcuts in compare mode; the locales label them. |

## Locales

The page combines two files per language: `locales/<lang>.json`, which holds the interface text, and `regions/<id>/locales/<lang>.json`, which holds the region's content. Each section of the region file is laid over the matching section of the interface file, so the region's `ui` section adds the region's `title`, `subtitle` and `map` (the map's accessible name) to the interface text.

**Interface file** (`locales/<lang>.json`):

- `meta`:
  - `code`: the language code;
  - `lang`: a BCP 47 tag such as `fr`;
  - `name`: the language's own name, e.g. `Français`;
  - `area`: the area format (`number` groups digits the local way; `wan` counts in units of 10,000 for Chinese).
- `ui`: interface text.
  - Keep placeholders such as `{y}` and `{name}`.
  - A few entries (`keys`, `credit`, `changeRow`) contain HTML or have HTML inserted; keep their structure.
  - `bc` is how BC years are written, e.g. `{y} BC`, `前{y}`.
- `types`: names of the event types `war`, `treaty`, `politics`, `faith`, `culture` (which includes science), `trade` and `plague`. A new type also needs a map symbol in `TYPES` in `index.html`.

**Region file** (`regions/<id>/locales/<lang>.json`):

- `ui`: `title`, `subtitle`, `map`.
- `eras`: one name per era in `region.json`.
- `erasShort` (optional): a shorter name for each era (`""` for none), used where the full name doesn't fit.
- `periods`: one name per period in `region.json`.
- `lanes`: short names for the timeline lanes. A `/` separates alternatives; narrow screens show the last one.
- `lineages`: full names of the lineages.
- `notes`: remarks on individual snapshots, keyed by year: what this atlas changed in the source's map. The side panel keeps them folded under "About this map".
- `overviews`: `{year: [title, text]}`, what the map of a snapshot shows, in a few sentences. Exploring, the side panel opens with it: the title, buttons for the snapshot's main powers (`overviews.json`), the text and a link to the story chapter that covers the year. A selected state's card takes the text's place. A region without overviews opens on the list of events.
- `profiles`: `{name key: [dates and capital, text]}`, a line such as "618–907 · capital Chang'an" and a sentence or two on who the state was. A state's card leads with its profile and folds its area chart and name history away; a state without one shows the chart as before.
- `presets`: labels for the compare presets, keyed `"<left>-<right>"`.
- `names`, `cities`, `rivers`, `ranges`, `seas`: place names, keyed by name key (see below).
- `towns` (optional): what a town was, by the key of its last name in `cities.json`: `[where it is today, a few sentences]` (some 40–70 words in English, 60–120 characters in Chinese), covering its whole history, since the same text serves every year. Pointing at a town shows it; a click opens the town's card, which adds the state it lay in that year, its names through time, and the events that took place there (those nearer to it than to any other town, within 35 km).
- `routes`: what each line on the map is, by its id in `routes.json`: `[name, when, a sentence]`. The sentence says who went from where to where, what for and what came of it (12–26 words in English, 20–40 characters in Chinese), without repeating the name or the date; no name may be that of an event, since both stand on the same map. It is shown in a row under the step's text, which is marked while its line is drawn and draws it again when clicked, and beside the pointer on the line itself.
- `art`: `{chapter id or "<chapter id>/<step>": [title, artist · date · collection]}`, the caption of each picture in `art.json`.
- `short` (optional): shorter map labels used when a full name doesn't fit, e.g. `Polish–Lithuanian Commonwealth` → `Poland–Lithuania`. A trailing parenthesis such as "(France)" is dropped automatically and needs no entry.
- `events`: `{event key: [title, description]}`.
- `stories`: `{chapter id: {title, lede, steps: [[title, lead, full text?], …]}}`. The steps must match `stories.json` in number. The full text is optional and has the form `{"p": [paragraph, …], "facts": [[label, value], …], "voices": [[after which paragraph, 0 for right under the lead; words of the time; the same in plain words or ""; source], …], "asides": [[question, answer], …]}`; the last two are optional, and every language has the same number of them. A chapter that has full text on any step gets "Read in full" and the reading view. All chapters have it: about 280 words per step in English. A chapter with voices and asides is not longer, its paragraphs are shorter instead: up to 230 words, a voice under the lead, and two questions of about 70 words each.
- `aliases` (optional): other names search should recognise, e.g. `HRE`, `WWII`, 神罗, 沙俄. There are four groups:
  - `names`, keyed by polity name key;
  - `lineages`, keyed by lineage id;
  - `events`, keyed by event key;
  - `stories`, keyed by chapter id.

  Each entry is a list of strings. English aliases also work in other languages. A result found through an alias shows the alias under its name, so a theme word such as "Industrial Revolution" can be attached to a representative event.
- `spellings` (optional): other spellings of names in the texts, for search: `{what a reader may type: what the texts write}`, e.g. `{"凯撒": "恺撒"}`.
- `about` (optional): the "Sources and notes" dialog, opened from the side panel's footer: `[{"h": heading, "p": [paragraph, …], "items": [[text, url?], …]}, …]`. Say there where the borders, dates and texts come from and how far to trust them.

### Name keys

Polity names in `borders.json` are keys, not text in any language:

- Usually a key is the source's `NAME`, e.g. `Tsardom of Muscovy` or `Holy Roman Empire`.
- A name that should read differently in some years gets `|tag`, e.g. `Germany|empire` (up to 1914), `Germany|weimar` or `Germany|nazi`. The rules are in `VARIANTS` in the region's `polities.py`.
- `_none` stands for land with no recorded polity.

To show a name, the page looks up `names[key]` in the locale, then the key without its `|tag`. If both are missing it shows the source's English name, so a missing translation never breaks anything.

Ancient snapshots include many peoples and archaeological cultures (Celts, Hallstatt culture, …). These are not states, and the source often maps them in one snapshot and not the next. `PEOPLES` in `polities.py` lists them. The map draws them pale with italic labels, their spread is not counted as a territorial change, and compare mode leaves them out of its lists of states.

### Fallbacks

- A missing interface string shows its key.
- A missing polity, river or mountain name shows the source's English name.
- A region that has no file for the current language shows its English content inside the translated interface.

`scripts/check.py` reports all of these gaps.

A file lost on a poor connection is asked for twice more, after half a second and after two (`fetched` in `index.html`). If one the map cannot do without still does not arrive, the page says so and offers to try again; it also does so by itself once the browser is back online.

## Adding a language

1. Copy `locales/en.json` to `locales/<code>.json` (e.g. `fr.json`) and translate `meta`, `ui` and `types`.
2. For each region, copy `regions/<id>/locales/en.json` to `<code>.json` and translate it. Until you do, that region shows English content.
3. Add the language to `LOCALES` in `index.html`: `fr: ["Français", "fr"]` (its own name and its BCP 47 tag).
4. Typography: the page CSS defaults to Chinese typography, and every other language gets a Latin display face and tighter letter spacing (the `:root:not([lang|="zh"])` rules). A language in another script, such as Japanese or Arabic, needs its own `:root[lang|="xx"]` rules there, and a face with its characters (see [Fonts](#fonts-fonts)).
5. Run `python3 scripts/check.py` and fix what it reports.

## Adding a region

1. **Choose the window and the snapshots.** Pick a `window` and the [historical-basemaps](https://github.com/aourednik/historical-basemaps) years to use. Create `regions/<id>/region.json` as described above, using Europe's as a template.
2. **Describe the sources.** Copy `regions/europe/polities.py` and `physical.py` into the new folder and rewrite their tables. Every table must exist, but it may be empty.
   - `polities.py`:
     - `YEARS`: the snapshots;
     - `LINEAGE_NAMES`: polity names grouped into lineages; the ids must match `lineages` in `region.json`;
     - `OVERLORD_LINEAGES`: overlord spellings that differ from a lineage member's name;
     - `IDENTITY_GROUPS`: names that count as the same state, so a rename is not a territorial change;
     - corrections to source labels: `RENAMES`, `GROUP_RENAMES`, `OVERLORD_RENAMES`, `OVERLORD_FIXES` (an overlord the source gets wrong in some years, or one for a polity drawn with `CUT` or `SPLIT`), `NOT_POLITIES`;
     - `PEOPLES`, `VARIANTS`, and optionally `OWN_COLOUR`: members of a lineage drawn in a colour of their own, such as Athens and Sparta at war;
     - geometry fixes: `UNNAMED`, `REASSIGN`, `CUT`, `SPLIT`, `ASSIGN`, and optionally `MISSING_LAND` and `MERGE_SCRAPS`;
     - `BASE`: snapshots built from another year's source file (see [Redrawing a snapshot](#redrawing-a-snapshot));
     - `MODERN`: for a region whose timeline ends before today, the source year of the "today's borders" layer (`None`: the last snapshot).
   - `physical.py`: rivers and ranges to draw and label, by their Natural Earth names.
3. **Build the data** (see [Rebuilding the data](#rebuilding-the-data)):
   ```bash
   python3 scripts/make_data.py <id> borders  <historical-basemaps>/geojson
   ```
   ```bash
   python3 scripts/make_data.py <id> physical <natural-earth-vector>/geojson
   ```
   The build prints the largest changes in each snapshot. Implausible ones usually mean a source label needs a correction in `polities.py`.
4. **Write the content.** Add `events.json`, `stories.json` and `cities.json` (each may start as `[]`) and `overviews.json` (which may start as `{}`), then `locales/en.json` with at least `ui`, `eras`, `lanes` and `lineages`. Add other languages when ready.
   A chapter of a period with many states side by side can carry a `chart`: one bar per state, `[name key, from, to, lane]`. States that follow one another share a lane, so each lane reads as a line of succession (`regions/china/stories.json`, chapter `five-dynasties`). The chart shows below the step's buttons and at the head of the reading view, in the states' map colours, with the step's year marked.
   A chapter that crosses many periods, such as the Silk Road, gets `"theme": true` and stands at the end of the file, after the ones in order of time. It is listed under "Themes", and Explore never offers it as the story of a year.
   Two optional files enrich the chapters:
   - `routes.json`: `{chapter id: {step, from 1: [{"id", "kind", "tone"?, "path": [[longitude, latitude], …]}]}}`. `kind` is `army`, `voyage`, `trade`, `migration` or `plague`; `"tone": "b"` marks the other side. The path is smoothed, and drawn in the order of the points.
   - `art.json`: `{chapter id: {"file", "w", "h", "pos"?, "source", "via"?}}`, with the file in `art/`, next to a copy 640 px wide named `<name>-s.webp` for the cards. `pos` is the CSS `object-position` of the crop `source` the page the picture comes from, and `via` that site's name when it is not Wikimedia Commons. A key `"<chapter id>/<step>"` gives a step its own picture, which is shown whole, without `pos` or a small copy: under the step's buttons, and after the step's first paragraph in the reading view and on the plain pages.
5. **List the region.** Add its id to `REGIONS` in `index.html`, and its name and subtitle to `regions` in each interface locale (`locales/<lang>.json`), together with a short name of its place as `place.<id>` under `ui`. The region picker under the title shows that short name below the region's picture, `regions/<id>/cover.webp` (360 x 270 pixels). Open `http://localhost:8000/?region=<id>`. The first region in the list is the default.
   To work on a region before it goes live, also add its id to `UNPUBLISHED` and a `/regions/<id>/` line to `.assetsignore`. A local copy then shows it like the others, while the deployment leaves its folder out and the live site neither lists nor opens it. `check.py` reports it when the two lists disagree.
6. **Bake the terrain and refresh the globe** (see [Terrain](#terrain-relief-and-globe)). Without `relief/` the region's map is flat. The opening takes the region's place from its `window`; from three regions on it shows their cards in a row, where the globe turns to the marked one. The globe's finer terrain covers `OLD_WORLD` (in `build_relief.py` and `js/opening.js`); beyond it the coarser world image is used.
7. **Check it.** Run `python3 scripts/check.py <id>`. It lists untranslated names, story steps that don't match, unknown event keys, lineage mismatches and other problems.

## Links

The part of the address after `#` follows the current view:

- **Explore:**
  - `#1650`, `#500bc`: a year (BC written as `bc`).
  - `#1914/state:Serbia`, `#1650/lineage:poland`, `#1215/event:magna-carta`, `#742/city:xian`: a year with a state, lineage, event or town selected (keys as in the region's data; a town's is that of its last name).
- **Story:**
  - `#napoleon`, `#napoleon/3`: a chapter, at a given step.
  - `#napoleon/3/read`: the same step in the reading view; `#napoleon/3/read/2` opens it at the step's second heading.
  - `#stories`: the chapter list.
- **Compare:** `#compare-1914-1920`: two years side by side, optionally followed by `/state:…` and the like.

Moving to another of these views, following a link inside the atlas or choosing a search result adds a step to the browser's history; what changes within a view (the year, a story's step) only rewrites the address. On a phone a selection is a step as well, so Back closes its card.

Query parameters go before the `#`: `?lang=en`, `?region=europe`.

## Rebuilding the data

You need Python 3 with shapely 2, and [mapshaper](https://github.com/mbloch/mapshaper) (`npm install -g mapshaper`, or point the `MAPSHAPER` environment variable at it). One command per file clips, merges, computes changes and packs the result. Intermediate files go to `work/<region>/`.

```bash
python3 scripts/make_data.py europe borders  <historical-basemaps>/geojson
```

```bash
python3 scripts/make_data.py europe physical <natural-earth-vector>/geojson
```

### Borders: `borders.json`

The source is the `geojson/world_<year>.geojson` files of https://github.com/aourednik/historical-basemaps (`world_bc<year>.geojson` for BC). `make_data.py borders`:

1. **Clips and simplifies** each snapshot listed in `YEARS` to the region's `window`, using mapshaper. Simplification keeps 60% of the source's vertices (`BORDER_DETAIL` in `make_data.py`), about one every 20 km.
2. **Runs `scripts/build.py`** with the region's `polities.py`, which:
   - merges polygons of the same polity and assigns name keys, lineages and overlords;
   - corrects known source errors (`RENAMES`, `OVERLORD_RENAMES`, `UNNAMED`, `REASSIGN`) and redraws borders (`MISSING_LAND`, `CUT`, `SPLIT`, `ASSIGN`, in this order);
   - computes the territory each state gained from each neighbour between consecutive snapshots, ignoring pieces under 6,000 km²;
   - builds per-state and per-lineage area series.
3. **Packs** all snapshots and changes into one TopoJSON file, together with that metadata. Its lines are stored in a more compact form than plain TopoJSON, about a quarter smaller to download; `pack` and `unpack` in `scripts/topopack.py` convert between the two without loss, and other TopoJSON tools need the unpacked form.

New name keys need entries in each locale's `names`; without them the map shows the source's English names. `scripts/check.py` lists them.

#### Redrawing a snapshot

Where historical-basemaps has no snapshot for a year that matters, or draws one badly, `polities.py` can redraw it from tables, so every border stays reviewable as coordinates (`regions/china/polities.py` and `regions/europe/polities.py` have worked examples):

- `BASE = {year: source year}` builds a snapshot from another year's file, e.g. `{-221: -200}`; `RENAMES` then apply with the snapshot's own year, so the 200 BC Han can become Qin.
- `CUT = [(years, NAME, area, new NAME)]` moves the part of a polity inside an area to another polity. The area is a ring of longitude/latitude points, or the name of another polity, whose outline in that snapshot is used (for source layers whose polygons overlap). `NAME` may be `None` for unrecorded land.
- `SPLIT = [(years, NAME, lines, {NAME: [seed points]})]` cuts a polity along border lines, each drawn once as a list of points; every piece goes to the name whose seed point it holds, and a piece without a seed (an island) to the piece nearest to it. Lines should run a little past the polity and past each other where they meet. The build prints a warning when a line does not close and two seeds end up in one piece.
- `ASSIGN = [(years, area, NAME, [names to keep])]` gives all land inside a ring to one polity, whoever held it, except the polities named in the last list.
- `MISSING_LAND = [(area, year that has it, [(first year, last year, NAME)])]` (optional) restores land that some snapshots leave out altogether, such as islands, from the outline of another snapshot.
- `MERGE_SCRAPS = 150` (optional) gives the scraps under that many km² that redrawing leaves along a border to the neighbour they touch most.

A border that followed a river can take the river's course from a trace in `polities.py` (China: the Huai, the Yangtze and the Yellow River between Shanxi and Shaanxi, from Natural Earth): `*along(HUAI, a, b)` gives the stretch between the points nearest `a` and `b`.

The snapshot notes in the locales should say when a snapshot has been redrawn.

#### Own snapshots

For a snapshot that is easier drawn by hand, the region can supply the whole file:

1. Save it as `regions/<id>/sources/world_<year>.geojson` (`world_bc<year>.geojson` for BC), with the same properties as historical-basemaps: `NAME`, plus `SUBJECTO` and `PARTOF` where they apply. A practical start is a copy of the nearest historical-basemaps snapshot, edited in QGIS or in mapshaper's web interface.
2. Add the year to `YEARS` in `polities.py` if it is not there yet.

`make_data.py borders` then uses the file instead of the historical-basemaps snapshot of that year, and lists the years it took from `sources/`. The folder is not deployed.

### Rivers, lakes and mountains: `physical.json`

The source is [Natural Earth](https://www.naturalearthdata.com/) (public domain), from the `geojson/` folder of https://github.com/nvkelso/natural-earth-vector:

- `ne_10m_rivers_lake_centerlines`;
- `ne_50m_lakes`;
- `ne_10m_geography_regions_polys`.

`make_data.py physical` runs `scripts/build_physical.py` with the region's `physical.py`, which keeps the listed rivers and ranges and every lake in the window except the modern reservoirs in `MODERN_LAKES`, then simplifies and packs the result. `LAKE_LEVELS` puts lakes that have shrunk back at an earlier level (the Aral Sea at 53 m, as until the 1960s).

### Terrain: `relief/` and `globe/`

`scripts/build_relief.py` (needs numpy and Pillow) bakes elevation, sea depth and the coastline into three WebP images per region, in the region's projection:

```bash
python3 scripts/build_relief.py europe <tiles folder> <ne_10m_land.geojson>
```

`globe` instead of a region's id makes the images of the opening. The sources are:

- [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) in the "terrarium" encoding, `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`, saved as `<z>_<x>_<y>.png`: zoom 6 over the regions and zoom 3 for the whole world;
- `ne_10m_land` from Natural Earth.

The shading and the coastline also come in lighter versions (`shade-lite.webp`, `coast-lite.webp`). The page starts with the light coastline, on phones with the light shading too, and fetches the full images when the reader zooms in. `python3 scripts/build_relief.py lite <id>` makes them anew from the full ones, without the sources.

The borders of states are drawn past the source's coarse coast and cut at this coastline.

`python3 scripts/build_globe.py` gathers the regions' borders, colours, eras, names and overviews into `globe/`. Run it after changing any of them; `check.py` reports when it is out of date.

### Fonts: `fonts/`

Titles, years and names on the map have fonts of their own, served with the site; body text uses the reader's system font. The Chinese face is cut into slices, and a browser fetches only those with characters that are on the page. The headings inside the long texts have a family of their own, *Noto Serif SC Read*, so that a map can do without their characters.

`python3 scripts/build_fonts.py <folder>` (needs fontTools and brotli) cuts them from the source fonts, which its docstring lists. Run it when `check.py` reports a character that no slice has, or after adding a region, which gets a slice of its own. Until then such characters show in a system font.

### Find the place: `#play`

Five questions to a round, each of them an event: the reader marks on the map where it took place, and is told how many kilometres off the mark was. It is reached from the opening, and changing the region keeps to it. The questions are the `clues` of `regions/<id>/play/<language>.json`, as `{event key: [clue, today's region]}` (with the year of another map after them where the latest one before the event is out of date), in the order of `events.json` and the same in every language (`check.py` looks). A clue is one sentence that helps to work out the place without naming it; today's region is told with the answer.

Every part of the map should have a name to go by. The states of the time are all named as far as there is room; today's provinces and countries are named on small plates (`areas` in `play/areas.json`: `{key: [longitude, latitude, how far the name may move aside, in degrees of latitude]}`, with the names in each language's own `areas`), as names only, without borders; and the towns are named, except any within 12 km of the answer. The towns, rivers and mountains that a clue speaks of are placed first, so a clue should use names the map has. A question opens with the first of the `views` in `areas.json` that has its place well inside; many questions share a view, so it does not give the answer away.

Choose events whose place is known, for whose year the map is not out of date, and no massacres.

The list is cut into five spans of time and a round takes one question from each; those already asked wait until the others have had their turn. Which have been asked, and the best round, are kept in the reader's own browser only (`chronica.play` in `localStorage`).

### Story pages: `read/`

The atlas is one page that draws itself in the browser, so a search engine or a link preview sees little of it. `python3 scripts/build_pages.py` therefore writes every story chapter as a plain page of its own, `read/<language>/<region>/<chapter>/`, with the full texts, the chapter's title, summary and picture, and at each step a small map that links into the atlas. The maps are SVG files without words, `read/maps/<region>/<chapter>-<step>.svg`, drawn by `scripts/step_maps.py` from the region's borders in the atlas's own colours and shared by all languages; the page lays the names over them. Only those whose borders or step have changed are drawn again. The script also writes a list of all chapters per language, `404.html`, `sitemap.xml` and `robots.txt`. The pages use `css/read.css` and can be read without scripts. The share button on a story card hands out the address of the chapter's page with the step added (`?map=3`): the link preview comes from the page, and a browser goes straight on to that step in the atlas.

Every page has its contents: beside the text on a wide window, following the reader and opening the headings of the step being read; on a phone behind a button at the foot (`js/read.js`; without scripts they are a list under the title). Each chapter ends with a timeline made of the events its steps refer to, whose descriptions open in place.

`read/<language>/people/` is the index of people: everyone with a short life in a long text, by region and era. A field finds them by name (in any of the languages) or by calling. It is reached from the list of all stories, from the foot of the atlas's panel and from each life. Names stand in the system font there, since the display face would need nearly all its slices.

Where the reader rests is noted in the browser (`js/place.js`, `localStorage`): the step and the paragraph, which are the same in the reading view, on the plain pages and in every language. The place is let go once the chapter has been read to its end.

The panel beside the map has to be short, the text version may be long. A chapter can have a long text of its own, `regions/<id>/read/<language>/<chapter>.json`, with `"read": true` on the chapter in `stories.json`. The plain pages and "Read in full" in the atlas both use it, while the panel keeps the short text of the locales. The file has the form `{"steps": [[block, …], …], "sources": [[title, note], …]}`: one list of blocks per step, and the histories and studies the chapter rests on, shown at its end, which may differ between languages. A block is:

- a string: a paragraph;
- `["h", heading]`;
- `["q", words of the time, the same in plain words or "", source]`;
- `["w", person, years, short life, year, who]`: the last two are for the index of people, the year they are filed under (the same in every language) and a few words on who they were (*Tang poet*);
- `["a", question, answer]`;
- `["pic"]`: the step's picture goes here; without it, after the first paragraph.

The blocks must match in every language; `check.py` reports a difference. All chapters have a long text now, with some 900 words a step in English; a new one without it uses the short text of the locales. A chapter named the way `story.ref` in `locales/<code>.json` puts it (*the chapter 'The Silk Road'*) becomes a link to that chapter, in the atlas and on the plain pages.

Run it after changing a region's stories, texts or borders; `check.py` reports when the pages are out of date. `python3 scripts/build_pages.py cards` (needs Pillow) makes the 1200×630 picture a shared link shows, `regions/<id>/art/<chapter>-card.jpg`, from the chapter's cover. Run it after adding or changing a cover.

## Deploying

The site is plain static files, so any static host will do. The live site runs on Cloudflare as a Worker that only serves static files:
- `wrangler.jsonc` names the Worker and its custom domain, and has unknown addresses answered with `404.html`;
- `.assetsignore` leaves everything out of the upload except the page and `404.html`, its styles, fonts and scripts, its icon and preview image, the globe's data, the stories' plain pages, the sitemap, and the locale and region data. Scripts, Python tables, the regions' own source snapshots and READMEs are not uploaded;
- regions listed in `UNPUBLISHED` in `index.html` stay out as well, each with a `/regions/<id>/` line;
- `_headers` lets browsers keep fonts and libraries for a year, since their names change with their content, and pictures and terrain for a day. Everything else is checked for changes on each visit. When updating a library, give its file a new version number.

To deploy your own copy, change `routes` in `wrangler.jsonc` to your domain (or remove it to use a workers.dev address), then run:

```bash
npx wrangler deploy
```

To publish an unpublished region, take its id out of `UNPUBLISHED` and its line out of `.assetsignore`, and mention it in the `description` and `og:description` tags at the top of `index.html`. Then run `python3 scripts/check.py` and deploy.

## Contributing

Corrections and additions are welcome: open an issue or a pull request.

- **Historical corrections:** please cite a source.
- **Data or translations:** run `python3 scripts/check.py` before sending the change; it should report no errors.

## Sources and licence

The project, code and data alike, is released under [GPL-3.0](LICENSE).

- Borders: [aourednik/historical-basemaps](https://github.com/aourednik/historical-basemaps), GPL-3.0. `borders.json` is derived from it.
- Rivers, lakes, mountains and coastline: [Natural Earth](https://www.naturalearthdata.com/), public domain.
- Elevation and sea depth: [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) by Mapzen, made from SRTM, GMTED2010, ETOPO1 and other data ([attribution](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)).
- Pictures: works in the public domain, from Wikimedia Commons and The Met. Each region's `art.json` links to the source of every picture.
- Events, stories and translations were written for this project. China's were written by an AI assistant (Claude) and checked against online sources in November 2026; each region's Sources and notes dialog (`about` in its locales) says what they rest on.
- Libraries: [d3](https://d3js.org/) and [TopoJSON client](https://github.com/topojson/topojson-client) (both ISC), served from `js/vendor/`.
- Fonts: Spectral, Noto Serif SC and IBM Plex Sans Condensed, cut down from the versions in [Google Fonts](https://github.com/google/fonts) (SIL Open Font License, texts in `fonts/`). The cut IBM Plex is called "Chronica Figures", because its licence reserves the name "Plex" for the original.
