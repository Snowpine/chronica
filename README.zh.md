# 寰宇古今 · Chronica

[English](README.md)

寰宇古今（Chronica）是一套按地区组织的历史地图。第一部是“欧洲历史地图”（Europe Through the Ages），覆盖公元前 700 年到公元 2000 年的欧洲，内容包括：
- 73 份边界快照，以及每两份相邻快照之间易手的领土；
- 418 条事件；
- 28 个故事章节，其中 3 章是专题：文艺复兴、海洋与奴隶贸易、科学。每一步在地图旁有简短导语，在阅读视图和文字版里有长文。

界面和全部内容都有中文和英文。

页面代码本身与地区无关：地区特有的东西都放在 `regions/` 下该地区的文件夹里。所以以后增加东亚、中东等地区时，只要在欧洲旁边新建一个文件夹，不必改页面代码。第二部“中国历史地图”（China Through the Ages）覆盖从传统纪年的夏朝开始（约公元前 2070 年）到 1912 年清朝结束时的中国及其周边：82 份边界快照（原始数据对中国较粗，每一份都经本图修改或重画）、444 条事件、88 座带历代名称的城市、26 个故事章节，每章都有长文，其中 4 章是专题：丝绸之路、海上贸易、发明与科学、诗文与戏曲。

网站以一个三维地球开场，把两个地区放在同一年份、同一条时间轴上。地图画在带明暗的地形上，可以倾斜成立体视图。

**在线访问：https://c.ilewen.com**

## 功能

- **开场**：地球上显示中国与欧洲历代的疆域，下方两条时代带共用一条时间轴。可以播放、拖动年份、转动地球，再从当前年份进入任一地图；点地球上的一个政权，会打开它所在的地图并选中它。“读故事”通往全部章节的列表。前 120 年到 1450 年之间画出丝绸之路。
- **探索**：在页面底部先选时代，再按名称选这个时代的地图；也可以按播放，看边界变化。播放键旁边的按钮展开完整时间轴，播放时会自动展开。这一栏边上的小标签可以把它收起，只在左下角留下年份和前后、播放按钮。斜线区域是本期的领土变化。
  - 右侧文字框的左边缘可以拖动，调整宽度（340 到 640 像素，最多占窗口的一半），双击恢复。宽度和底栏是否收起都记在浏览器里；手机上没有这两项，“对比”总是展开底栏。
  - 点击一个政权，看它的简介、名称沿革和面积曲线，也可以接着去读讲到它的故事。在手机上，地图底部会弹出一张小卡，点它看全部内容。
  - 点击一条事件，读它的说明；多数事件可以接着去读讲到它的故事。
  - 点击完整时间轴左侧的“各国疆域”按钮可以展开泳道。点一条彩色泳道，可以跟着一个谱系（比如法国、俄罗斯）看它跨越历次改名的变化。
- **故事**：每章是一串会移动地图的步骤，例如“雅典的世纪”“拿破仑时代”。列表分两页：“按时代”依时间先后排列，“专题”放跨越许多时代的章节，例如“丝绸之路”。行军、航海、迁徙和商路会在地图上逐条画出，正文下面和鼠标旁边都说明每条线是什么；每章配一幅历史图画作封面，多数步骤也有自己的图，注明作者、年代和收藏地；点图片可以放大看全图。每一步的导语下面列出几条要点，有的章节还有一句当时人的原话和出处；其余内容各占一行，点开就在原处展开：“细说这一步”是正文，有的章节还有讲原因或史家争议的追问。点“阅读全文”进入阅读视图：右边是全章正文，左边的地图跟着正在读的段落变化。读到哪里会记在读者自己的浏览器里：故事列表上方可以接着读最近的一章，再次打开某一章时，可以回到上次读到的那一节。
- **对比**：左右两张地图并排，中间的分隔线可以拖动。先点页面底部的左卡或右卡，再像“探索”里那样为这一边选时代和地图。侧栏并排列出两边面积最大的政权，以及变化最大的政权和期间的事件。
- **搜索**（按 `/`）：可以搜政权、谱系、城市（旧名也行）、事件和故事，也认常见俗称，比如“神罗”“一战”“HRE”“WWII”。它还会查故事、事件和简介的正文，所以没有单独条目的人和事（“南丁格尔”“秦始皇”）也能找到讲到它的故事步骤或事件，在别的地区里的也会列出来。长文按小标题一节一节地查，点一条结果，阅读视图就打开在那一段，要找的词已标出。长文只在输入时才载入（一个地区约 450 KB），不影响页面打开的速度。中间加空格输入两个词，会找出同时讲到两者的小节。什么都没找到时，会列出只差一两个字母或一个字的名称（“napolean”“拿坡仑”）。
- **切换地区**：点左上角的标题，弹出每个地区的一张小图，点哪张就去哪里，年份不变。
- **链接**：地址栏始终反映当前视图，可以直接复制分享（见[链接](#链接)）。按浏览器的返回键，会从阅读视图依次回到章节、列表和地图，每一处都保持离开时的样子。

## 本地预览

不需要构建，除了 Python 3 也不用安装别的东西。先获取代码：

```bash
git clone https://github.com/Snowpine/chronica.git
```

页面用 `fetch` 读取数据，不能直接双击打开，需要一个本地服务器。地形、立体视图和地球需要 WebGL 2；没有的话，地图是平面的，开场是一个简单页面。在任何目录下都可以运行：

```bash
python3 path/to/chronica/scripts/serve.py
```

然后打开 http://localhost:8000 ，按 Ctrl+C 停止。端口被占用时可以换一个：`serve.py 8001`。

## 语言

页面按下面的顺序选择语言：

1. 地址里的 `?lang=<代码>`，例如 `http://localhost:8000/?lang=en`；
2. 用户上次用语言按钮选的语言（保存在浏览器里）；
3. 浏览器偏好语言里第一个本站有的语言（所有 `zh-*` 都算中文）；
4. 都没有就用英文。

右上角的语言按钮在 `index.html` 的 `LOCALES` 列出的语言之间轮换。

## 目录结构

```
chronica/
  index.html                 页面和大部分前端代码，不含任何地区或语言的内容
  css/atlas.css              全部样式
  css/read.css               故事文字版网页的样式
  404.html                   地址不存在时显示的页面                                 —— 由脚本生成
  js/ground.js               地图的底面：地形、各国着色、渐变、倾斜（WebGL 2）
  js/opening.js              开场的地球
  js/search.js               在正文里搜索：故事（短文和长文）、事件、简介
  js/read.js                 故事文字版网页：目录、接着上次读、查找人物
  js/play.js                 “猜地点”：出题、计算距离和结果；第一次打开时才载入
  js/place.js                每章读到哪里（地图集和文字版共用）
  js/vendor/                 d3 和 TopoJSON client，未作改动
  fonts/                     只保留所用字符的字体（见“字体”）                     —— 由脚本生成
  globe/                     开场地球所用的数据，汇总自各地区                       —— 由脚本生成
  read/                      故事的文字版网页，按语言和地区分（见“故事的文字版”）      —— 由脚本生成
  sitemap.xml  robots.txt    给搜索引擎看的站点地图和说明                           —— 由脚本生成
  icon.svg                   图标原稿；favicon.svg、apple-touch-icon.png、icon-512.png 都由它生成
  site.webmanifest           添加到手机主屏幕时使用的名称和图标
  og.png                     分享链接时显示的预览图
  locales/
    en.json  zh.json         界面文字（按钮、标签、帮助），所有地区共用
  regions/
    europe/
      region.json            地图范围、投影、初始视野和年份、时代、时间刻度、谱系颜色、对比预设
      borders.json           边界快照（TopoJSON）、每期变化、面积序列           —— 由脚本生成
      physical.json          河流、湖泊、山脉                                    —— 由脚本生成
      relief/                该地区投影下的地形明暗、高程和海岸线                —— 由脚本生成
      events.json            事件：[键, 年份, 纬度, 经度, 类型]
      stories.json           故事章节：每一步的年份（事件不在地图那一年时另加 `when`）、地图范围、高亮的政权、引用的事件；可选的并立图
      cities.json            城市：[纬度, 经度, 级别, [[起始年份, 名称键], …]]
      overviews.json         每份快照的主要政权，供概述卡片使用：{年份: [政权 id, …]}
      routes.json            可选：故事步骤里画出的行军、航海、迁徙和商路
      art.json  art/         可选：每个故事章节一幅封面，步骤也可以有自己的图；-card.jpg 由脚本生成
      cover.webp             地区菜单里的小图，从其中一幅裁出
      read/<语言>/<章>.json  可选：这一章的长文（见“故事的文字版”）
      play/<语言>.json       可选：“猜地点”的题目和今天的地名（见“猜地点”）
      play/areas.json        今天的地名标在哪里，题目开场时看哪一块地图
      locales/
        en.json  zh.json     该地区的内容：各类名称、时代、事件、故事、搜索别名
      polities.py            怎样读边界数据源：用哪些快照、谱系、数据修正
      physical.py            画哪些河流和山脉、给哪些加标注
      sources/               可选：该地区自绘的边界快照（见“自绘快照”）
  scripts/
    make_data.py             从原始数据重新生成某个地区的 borders.json 或 physical.json
    build.py                 make_data.py 的一步：合并政权、计算变化和面积序列
    build_physical.py        make_data.py 的一步：挑选河流、湖泊、山脉
    build_relief.py          生成某个地区或地球的地形图像
    topopack.py              borders.json 存放线条的紧凑格式
    build_fonts.py           把字体裁到只剩本站用到的字符
    build_globe.py           汇总各地区的边界和文字，供开场地球使用
    build_pages.py           生成故事的文字版网页、站点地图、404 页面和分享图片
    step_maps.py             给这些网页画每一步的小地图
    check.py                 检查各地区和各语言有没有缺漏
    serve.py                 本地预览服务器
  wrangler.jsonc             Cloudflare 部署配置（见“部署”）
  .assetsignore              部署时不上传的文件
  _headers                   浏览器可以把文件缓存多久（Cloudflare）
  LICENSE                    GPL-3.0
```

年份一律是整数，公元前为负数（`-500` 即公元前 500 年），没有 0 年。

## region.json

| 字段 | 含义 |
|---|---|
| `window` | `[[西, 南], [东, 北]]`，单位是度。原始数据裁剪到这个范围，地图上的海也画在这个范围里。 |
| `projection` | [d3-geo](https://d3js.org/d3-geo) 的投影名（去掉 `geo` 前缀）和要设置的参数，例如 `{"type": "ConicConformal", "parallels": [40, 62], "rotate": [-15, 0]}`。 |
| `focus` | 初始视野必须包含的点，地图取包住它们的最小视野。 |
| `core` | 可选，`[[西, 南], [东, 北]]`，也可以是由这样的范围组成的列表。落在这个范围里的领土变化排在边缘地区的变化前面。默认等于 `window`。 |
| `start`、`end` | 打开时显示的年份，以及时间轴的终点。时间轴的起点是第一个时代分界（见 `eras`）。 |
| `eras` | 时代分界年份，从时间轴的起点到 `end`；时代名称写在各语言文件里。第一个分界可以早于第一份边界快照，这之前的年份都显示第一份快照（中国：时间轴从前 2070 年的夏开始，第一份快照是前 1750 年）。 |
| `periods` | 可选。由若干完整时代组成的大时期，写法是从 `eras` 里取的分界年份（欧洲：古代、中世纪、近现代）。时间轴太窄、放不下某个时代的名称时（比如在手机上），这个时期的几个时代会合并成一段，标上时期的名称。 |
| `scale` | 时间轴刻度：一串 `[年份, 比例]`，从 `[起始年, 0]` 到 `[end, 1]`，中间线性。史料稀疏的时期可以给小一点的比例。 |
| `circa` | 可选。这一年以前的年份是推定的，显示为“约前1600”“c. 1600 BC”（中国：前 841 年，即共和元年，确切纪年从这一年开始）。 |
| `denseFrom` | 可选。这一年以前，“最近发生的事件”回溯 100 年而不是 25 年，时间轴按半个世纪而不是十年统计事件。 |
| `lineages` | `{谱系 id: [浅色主题颜色, 深色主题颜色]}`，对应 `polities.py` 里的每个谱系，顺序就是时间轴泳道的顺序。 |
| `colours` | 可选。`{名称: [浅色主题颜色, 深色主题颜色]}`：`polities.py` 的 `OWN_COLOUR` 让某些政权不用谱系的颜色，它们的颜色写在这里。 |
| `seas` | 可选，海域名称 `[[名称键, 经度, 纬度, 级别], …]`。1 级在任何缩放下都显示，2、3 级放大后才显示；名称会稍微挪动，保持在开阔水面上，放不下就不显示。 |
| `presets` | 可选，对比模式的快捷年份对 `[[左, 右], …]`；说明文字写在各语言文件里。 |

## 语言文件

每种语言由两个文件合成：
- `locales/<语言>.json`：界面文字；
- `regions/<id>/locales/<语言>.json`：该地区的内容。

地区文件的每一部分叠加到界面文件的同名部分上。地区文件的 `ui` 只放 `title`、`subtitle` 和 `map`（地图的无障碍名称）三项，补进界面文字里。

**界面文件**（`locales/<语言>.json`）：

- `meta`：
  - `code`：语言代码；
  - `lang`：BCP 47 标签，如 `fr`；
  - `name`：该语言的自称，如 `Français`；
  - `area`：面积格式。`number` 按当地习惯分组数字，`wan` 以“万”为单位。
- `ui`：界面文字。
  - `{y}`、`{name}` 这类占位符要保留。
  - 少数条目（`keys`、`credit`、`changeRow`）里有 HTML，或者会插入 HTML，保持结构不变。
  - `bc` 是公元前年份的写法，例如中文 `前{y}`、英文 `{y} BC`。
- `types`：事件类型 `war`、`treaty`、`politics`、`faith`、`culture`（含科技）、`trade`、`plague` 的名称。新增类型还要在 `index.html` 的 `TYPES` 里给它一个地图符号。

**地区文件**（`regions/<id>/locales/<语言>.json`）：

- `ui`：`title`、`subtitle`、`map`。
- `eras`：`region.json` 里每个时代的名称。
- `erasShort`（可选）：每个时代的简称（没有就写 `""`），全称放不下时使用。
- `periods`：`region.json` 里每个时期的名称。
- `lanes`：时间轴泳道的短名，用 `/` 分隔几个说法，窄屏只显示最后一个。
- `lineages`：谱系全名。
- `notes`：个别快照的数据说明，按年份为键，写本图对原始数据的地图改了什么。侧栏把它折叠在“关于这张图”里。
- `overviews`：`{年份: [标题, 正文]}`，用几句话说明这份快照的地图上是什么局面。在“探索”里，侧栏最上面就是它：标题、这份快照主要政权的按钮（`overviews.json`）、正文，以及讲到这一年的故事章节的入口。选中一个政权时，它的说明会替换正文。没有概述的地区，侧栏仍从事件列表开始。
- `profiles`：`{名称键: [起止与都城, 正文]}`，一行像“618–907 · 都长安”这样的信息，加上一两句话的简介。有简介的政权，卡片先显示简介，面积曲线和名称变迁折叠在下面；没有简介的政权，卡片和以前一样直接显示曲线。
- `presets`：对比预设的说明，键是 `"<左>-<右>"`。
- `names`、`cities`、`rivers`、`ranges`、`seas`：各类地名，按名称键（见下文）。
- `routes`：地图上每条线是什么，按 `routes.json` 里的 id：`[名称, 时间, 一句话]`。这句话写明谁从哪里到哪里、为了什么、结果如何（中文 20–40 字，英文 12–26 个词），不重复名称和时间；名称不与事件同名，因为两者会出现在同一张图上。它显示在步骤正文下面（线正在画时，那一行会亮起；点一下重画），鼠标移到线上也会显示。
- `art`：`{ 章节 id 或 "<章节 id>/<步骤>": [作品名, 作者 · 年代 · 收藏] }`，即 `art.json` 里每幅图的说明。
- `short`（可选）：地图标注用的简称，全名放不下时才用，例如 `Polish–Lithuanian Commonwealth` → “波兰立陶宛”。名称末尾的括号注释（如“（法属）”）会自动去掉，不必另列。
- `events`：`{ 事件键: [标题, 说明] }`。
- `stories`：`{ 章节 id: { title, lede, steps: [[标题, 导语, 全文?], …] } }`。
  - 步数必须和 `stories.json` 一致。
  - 全文可选，格式是 `{ "p": [段落, …], "facts": [[要点, 内容], …], "voices": [[放在第几段后面（0 表示紧跟导语）, 当时人的话, 白话或 "", 出处], …], "asides": [[追问, 回答], …] }`。后两项可以没有；各语言的条数要一致。
  - 一章里只要有一步带全文，故事卡片上就会出现“阅读全文”，可以进入阅读视图。
  - 所有章节都写了全文：每步中文约 500 字。带原话和追问的章节不加长，而是把正文压短：正文不超过 350 字，导语下面一句原话，再加两个各一百来字的追问。
- `aliases`（可选）：搜索也认的俗称和别名，例如“神罗”“沙俄”“HRE”“WWII”。
  - 分四组：`names`（按政权名称键）、`lineages`（按谱系 id）、`events`（按事件键）、`stories`（按章节 id）。
  - 每项是一个字符串数组。
  - 非英文界面也能搜到英文别名。
  - 结果的副标题会显示命中的别名，所以可以把“工业革命”这类主题词挂在代表性事件上。
- `spellings`（可选）：正文里人名、地名的其他写法，供搜索使用：`{ 读者可能输入的写法: 正文里的写法 }`，例如 `{ "凯撒": "恺撒" }`。
- `about`（可选）：侧栏底部“资料与说明”对话框的内容，格式是 `[{ "h": 标题, "p": [段落, …], "items": [[文字, 网址?], …] }, …]`。在这里说明边界、年代和文字的来源，以及可信到什么程度。

### 名称键

`borders.json` 里的政权名称不是某种语言的文字，而是键：

- 一般就是原始数据的 `NAME`，例如 `Tsardom of Muscovy`、`Holy Roman Empire`。
- 名称随年份变化的，键后面加 `|标签`，例如 `Germany|empire`（1914 年及以前）、`Germany|weimar`、`Germany|nazi`。规则写在该地区 `polities.py` 的 `VARIANTS` 里。
- `_none` 表示无主或未记载的地区。

显示名称时，先查当前语言的 `names[键]`，查不到再去掉 `|标签` 查一次，仍然查不到就显示原始英文名。所以漏译不会出错，只会显示英文。

古代快照里有很多民族和考古学文化（凯尔特人、哈尔施塔特文化等）。它们不是国家，原始数据也常常这一期画、下一期不画。`polities.py` 的 `PEOPLES` 列出这类名称，它们：
- 在地图上用浅色和斜体显示；
- 范围变化不算作“变化”；
- 在对比模式里不列入政权名单。

### 缺漏时的处理

- 缺界面文字：显示它的键。
- 缺政权、河流、山脉名称：显示原始英文名。
- 地区没有当前语言的文件：在译好的界面里显示该地区的英文内容。

这些缺漏都可以用 `scripts/check.py` 查出来。

## 增加一种语言

1. 复制 `locales/en.json` 为 `locales/<代码>.json`（例如 `fr.json`），翻译 `meta`、`ui`、`types`。
2. 对每个地区，复制 `regions/<id>/locales/en.json` 为 `<代码>.json` 并翻译。没翻译之前，该地区显示英文内容。
3. 在 `index.html` 的 `LOCALES` 里加上它：`fr: ["Français", "fr"]`，也就是语言自称和 BCP 47 标签。
4. 字体：页面 CSS 默认按中文排版，其他语言一律用拉丁字体和较紧的字距（即 `:root:not([lang|="zh"])` 这组规则）。日文、阿拉伯文这类其他文字的语言，需要在那里另加 `:root[lang|="xx"]` 规则，并配上含有这些字符的字体（见[字体](#字体fonts)）。
5. 运行 `python3 scripts/check.py`，按提示补全。

## 增加一个地区

1. **定范围和快照。** 选好 `window` 和要用的 [historical-basemaps](https://github.com/aourednik/historical-basemaps) 年份，参照欧洲的 `region.json` 写一份 `regions/<id>/region.json`。
2. **写数据说明。** 把 `regions/europe/polities.py` 和 `physical.py` 复制到新文件夹，改写里面的表。每张表都要有，但可以是空的。
   - `polities.py` 里的表：
     - `YEARS`：用哪些快照；
     - `LINEAGE_NAMES`：哪些名称属于同一谱系，id 要和 `region.json` 的 `lineages` 一致；
     - `OVERLORD_LINEAGES`：宗主名称的写法和谱系成员名称不同时，把它对应到谱系；
     - `IDENTITY_GROUPS`：哪些名称算同一个政权，改名不算领土变化；
     - 修正原始数据标注的 `RENAMES`、`GROUP_RENAMES`、`OVERLORD_RENAMES`、`OVERLORD_FIXES`（原始数据在某些年份标错的宗主，或用 `CUT`、`SPLIT` 画出的政权的宗主）、`NOT_POLITIES`；
     - `PEOPLES`、`VARIANTS`，以及可选的 `OWN_COLOUR`：同一谱系里要用自己颜色的政权，如交战中的雅典和斯巴达；
     - 几何修正 `UNNAMED`、`REASSIGN`、`CUT`、`SPLIT`、`ASSIGN`，以及可选的 `MISSING_LAND`、`MERGE_SCRAPS`；
     - `BASE`：用另一年的源文件生成的快照（见[重画快照](#重画快照)）；
     - `MODERN`：时间线截止于今天之前的地区，用哪一年的源文件画“今日国界”图层（`None` 表示用最后一份快照）。
   - `physical.py`：要画和标注的河流、山脉，用 Natural Earth 的名称。
3. **生成数据**（见[重新生成数据](#重新生成数据)）：
   ```bash
   python3 scripts/make_data.py <id> borders  <historical-basemaps>/geojson
   ```
   ```bash
   python3 scripts/make_data.py <id> physical <natural-earth-vector>/geojson
   ```
   生成时会打印每期最大的几处变化。如果有明显不合理的，通常是原始数据的标注需要在 `polities.py` 里修正。
4. **写内容。** 加上 `events.json`、`stories.json`、`cities.json`，开始时都可以是 `[]`；再加上 `overviews.json`，开始时可以是 `{}`。再写 `locales/en.json`，至少要有 `ui`、`eras`、`lanes`、`lineages`。其他语言可以以后再加。
   多国并立时期的章节可以加一个 `chart`（并立图）：每个政权一条色带，写成 `[名称键, 起, 止, 行]`。前后相继的政权放在同一行，每一行就是一条承续线（见 `regions/china/stories.json` 的 `five-dynasties` 一章）。并立图显示在故事步骤的按钮下方和阅读视图的开头，颜色与地图一致，并标出当前步骤的年份。
   跨越许多时代的专题章节（例如丝绸之路）加上 `"theme": true`，放在文件末尾，排在按时间先后的章节之后。它列在“专题”一页，“探索”不会把它当作某一年的故事推荐。
   还有两个可选文件，用来充实章节：
   - `routes.json`：`{章节 id: {步骤（从 1 起）: [{"id", "kind", "tone"?, "path": [[经度, 纬度], …]}]}}`。`kind` 可以是 `army`（行军）、`voyage`（航海）、`trade`（商路）、`migration`（迁徙）或 `plague`（瘟疫）；`"tone": "b"` 表示另一方。路径会自动平滑，按点的先后画出。
   - `art.json`：`{章节 id: {"file", "w", "h", "pos"?, "source", "via"?}}`，图片放在 `art/` 里，旁边另有一份供卡片用的 640 像素宽小图 `<名称>-s.webp`。`pos` 是裁切时的 CSS `object-position`，`source` 是图片来源的网页，来源不是维基共享资源时用 `via` 写出网站名。键写成 `"<章节 id>/<步骤>"` 时，是那一步自己的图：整幅显示，不需要 `pos` 和小图；侧栏里放在这一步的按钮下面，阅读视图和普通网页里放在第一段后面。
5. **登记地区。** 把 id 加进 `index.html` 的 `REGIONS`，再在每个界面语言文件（`locales/<语言>.json`）的 `regions` 里写上它的名称和副标题，地名简称写在 `ui` 的 `place.<id>` 里。标题下的地区菜单显示这个简称和一张小图 `regions/<id>/cover.webp`（360 × 270 像素）。打开 `http://localhost:8000/?region=<id>` 查看。列表里的第一个地区是默认地区。
   地区在上线前，还要把 id 加进 `UNPUBLISHED`，并在 `.assetsignore` 里加一行 `/regions/<id>/`。这样本地预览照常显示它，部署时不上传它的文件夹，线上版本也不列出、不打开它。两处不一致时 `check.py` 会报错。
6. **生成地形，更新地球**（见[地形](#地形relief-和-globe)）。没有 `relief/` 时，该地区的地图是平面的。开场页按该地区的 `window` 自动确定它的位置；从三个地区起，它把卡片排成一行，地球转向选中的那个。地球上较精细的地形只覆盖 `OLD_WORLD`（见 `build_relief.py` 和 `js/opening.js`），范围以外用较粗的世界地形。
7. **检查。** 运行 `python3 scripts/check.py <id>`。它会列出这些问题：
   - 未翻译的名称；
   - 步数对不上的故事；
   - 不存在的事件键；
   - 和 `region.json` 不一致的谱系；
   - 其他问题。

## 链接

地址栏 `#` 后面的部分跟着当前视图变化：

- **探索：**
  - `#1650`、`#500bc`：某一年，公元前写作 `bc`。
  - `#1914/state:Serbia`、`#1650/lineage:poland`、`#1215/event:magna-carta`：某一年，同时选中一个政权、谱系或事件（键见该地区的数据文件）。
- **故事：**
  - `#napoleon`、`#napoleon/3`：某个章节，及其第几步。
  - `#napoleon/3/read`：在阅读视图里打开这一步；`#napoleon/3/read/2` 则打开在这一步的第二个小标题处。
  - `#play`：“猜地点”。
  - `#stories`：章节列表。
- **对比：** `#compare-1914-1920`：对比两年，后面也可以加 `/state:…` 等选择。

在这些视图之间切换、点地图集里的链接、选一条搜索结果，都会在浏览器历史里多出一步；视图内部的变化（年份、故事的步骤）只改写地址。在手机上，选中一样东西也算一步，所以按返回键会先关掉它的卡片。

查询参数写在 `#` 前面：`?lang=en`、`?region=europe`。

## 重新生成数据

需要：
- Python 3，并装有 shapely 2；
- [mapshaper](https://github.com/mbloch/mapshaper)（`npm install -g mapshaper`，或者用环境变量 `MAPSHAPER` 指定路径）。

每个文件一条命令，完成裁剪、合并、计算变化和打包；中间文件放在 `work/<地区>/`：

```bash
python3 scripts/make_data.py europe borders  <historical-basemaps>/geojson
```

```bash
python3 scripts/make_data.py europe physical <natural-earth-vector>/geojson
```

### 边界：`borders.json`

数据来源是 https://github.com/aourednik/historical-basemaps 的 `geojson/world_<年份>.geojson`，公元前为 `world_bc<年份>.geojson`。`make_data.py borders` 依次：

1. **裁剪简化。** 用 mapshaper 把 `YEARS` 里的每份快照裁剪到该地区的 `window`，并做简化。简化保留原始数据 60% 的顶点（`make_data.py` 里的 `BORDER_DETAIL`），大约每 20 公里一个。
2. **运行 `scripts/build.py`**，按该地区的 `polities.py`：
   - 合并同一政权的多边形，生成名称键，标出谱系和宗主；
   - 修正原始数据的已知错误（`RENAMES`、`OVERLORD_RENAMES`、`UNNAMED`、`REASSIGN`），重画边界（依次为 `MISSING_LAND`、`CUT`、`SPLIT`、`ASSIGN`）；
   - 计算每两份相邻快照之间各政权从各邻国得到的领土（小于 6000 km² 的不计）；
   - 生成各政权和各谱系的面积序列。
3. **打包。** 把各年和这些元数据合并成一个 TopoJSON 文件。其中的线条用比标准 TopoJSON 更紧凑的格式存放，下载量约少四分之一；`scripts/topopack.py` 的 `pack` 和 `unpack` 可以无损互转，其他 TopoJSON 工具要用解包后的格式。

新出现的名称键需要在各语言文件的 `names` 里补上翻译，不补就显示原始英文名。`scripts/check.py` 会列出这些名称。

#### 重画快照

如果某个重要年份 historical-basemaps 没有快照，或者画得很粗，可以在 `polities.py` 里用表格重画。每条边界都以坐标写在表里，便于核对（`regions/china/polities.py` 里有实际的例子）：

- `BASE = {年份: 源年份}`：用另一年的源文件生成这一期快照，例如 `{-221: -200}`。`RENAMES` 按这一期自己的年份生效，所以前 200 年的汉可以改成秦。
- `CUT = [(年份, 名称, 范围, 新名称)]`：把某个政权落在一个范围里的部分划给另一个政权。范围可以是经纬度点围成的多边形，也可以是另一个政权的名称，这时用它在该期快照中的轮廓（用于源图层里多边形相互重叠的情况）。`名称` 为 `None` 时指未记载的土地。
- `SPLIT = [(年份, 名称, 边界线, {名称: [种子点]})]`：沿边界线把一个政权切开，每条线只画一次。每一块归包含其种子点的名称；没有种子点的块（例如海岛）归离它最近的那块。边界线要稍微越过政权的边缘，相交处也要彼此越过一点。如果某条线没有闭合、两个种子点落在同一块里，生成时会打印警告。
- `ASSIGN = [(年份, 区域, 名称, [保留的名称])]`：把一圈坐标以内的土地全部归给一个政权，不论原来属谁；最后一项列出的政权除外。
- `MISSING_LAND = [(区域, 取自哪一年, [(起始年, 结束年, 名称)])]`（可选）：有些快照整块漏掉了陆地（多为岛屿），从另一份快照的轮廓补回来。
- `MERGE_SCRAPS = 150`（可选）：重画以后边界两侧留下的碎块，面积小于这个平方公里数的，归给接触最多的邻国。

沿河而定的边界可以直接取河道：`polities.py` 里存有河道走向（中国：淮河、长江和晋陕之间的黄河，取自 Natural Earth），`*along(HUAI, a, b)` 给出离 `a`、`b` 最近两点之间的那一段。

被重画的快照，应在语言文件的快照说明（`notes`）里注明。

#### 自绘快照

如果某期快照更适合整份手绘，也可以由该地区直接提供文件：

1. 存为 `regions/<id>/sources/world_<年份>.geojson`（公元前为 `world_bc<年份>.geojson`），属性和 historical-basemaps 一致：`NAME`，有需要时再加 `SUBJECTO` 和 `PARTOF`。比较省事的做法是复制最接近的 historical-basemaps 快照，再用 QGIS 或 mapshaper 的网页界面修改。
2. 如果 `polities.py` 的 `YEARS` 里还没有这个年份，把它加进去。

之后 `make_data.py borders` 会用这个文件代替 historical-basemaps 的同年快照，并列出哪些年份取自 `sources/`。这个文件夹不会部署上线。

### 河流、湖泊、山脉：`physical.json`

数据来源是 [Natural Earth](https://www.naturalearthdata.com/)（公有领域），用的是 https://github.com/nvkelso/natural-earth-vector 的 `geojson/` 下这三个文件：
- `ne_10m_rivers_lake_centerlines`；
- `ne_50m_lakes`；
- `ne_10m_geography_regions_polys`。

`make_data.py physical` 按该地区的 `physical.py` 运行 `scripts/build_physical.py`：保留列出的河流和山脉，以及范围内除 `MODERN_LAKES`（近代水库）以外的所有湖泊，再简化打包。`LAKE_LEVELS` 让已经萎缩的湖恢复到早先的水位（咸海取 53 米，即 20 世纪 60 年代以前的水位）。

### 地形：`relief/` 和 `globe/`

`scripts/build_relief.py`（需要 numpy 和 Pillow）把高程、海深和海岸线按地区的投影做成三张 WebP 图像：

```bash
python3 scripts/build_relief.py europe <高程瓦片文件夹> <ne_10m_land.geojson>
```

把地区 id 换成 `globe`，生成开场地球的图像。数据来源：

- [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) 的 “terrarium” 编码瓦片，`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`，存为 `<z>_<x>_<y>.png`：各地区用第 6 级，全球用第 3 级；
- Natural Earth 的 `ne_10m_land`。

明暗和海岸线另有轻量版（`shade-lite.webp`、`coast-lite.webp`）。页面先用轻量的海岸线，手机上明暗也用轻量版，读者放大地图时再取完整图像。`python3 scripts/build_relief.py lite <id>` 可以直接从完整图像重新生成轻量版，不需要原始数据。

各国的颜色会画过原始数据较粗的海岸，再沿这条海岸线裁齐。

`python3 scripts/build_globe.py` 把各地区的边界、颜色、时代、名称和概述汇总到 `globe/`。这些内容改动后要重新运行；过期时 `check.py` 会报错。

### 字体：`fonts/`

标题、年份和地图上的名称用本站自带的字体，正文用读者系统里的字体。中文字体切成若干份，浏览器只下载页面上用得到的那几份。长文小标题另用一套字体 *Noto Serif SC Read*，看地图时不必下载。

`python3 scripts/build_fonts.py <文件夹>`（需要 fontTools 和 brotli）从原始字体裁出这些文件，所需字体列在脚本开头的说明里。`check.py` 提示有字符不在任何一份里时要重新运行；新增地区后也要运行，每个地区有自己的一份。在此之前，这些字符用系统字体显示。

### 猜地点：`#play`

一轮五题，每题是一个事件：在地图上点出它发生的地方，再看差多少公里。入口在开场页，切换地区时仍停在这个玩法里。题目写在 `regions/<id>/play/<语言>.json` 的 `clues` 里，形式是 `{事件的键: [提示, 今天的地区]}`（离事发最近的旧图已经过时的，后面再加一个用图的年份），按 `events.json` 的先后排列，各语言的题目必须相同（`check.py` 会检查）。提示用一句话帮人推断地点，不直接说出地点；今天的地区答完才显示。

图上每个区域都要有名字可以参照：当时的各国尽量全部标出；今天的省份和国家用带底框的字标出（`play/areas.json` 的 `areas`：`{键: [经度, 纬度, 名字可以挪动的范围（纬度几度）]}`，名称在各语言文件的 `areas` 里），只标名字，不画边界；城市也都标，只略去离答案不到 12 公里的。提示里提到的城市、河流和山脉最先标，所以提示应当用图上有的名字。每题开场时看哪一块地图，取 `areas.json` 的 `views` 里第一块把地点完整包括在内的；同一块由许多题共用，不会泄露答案。

挑选事件时注意：地点要明确；地图离事发年份不能太远，免得图上的疆域已经过时；屠杀一类的惨事不出题。

题目按时间分成五段，每轮从每段各取一题，问过的先不再出。问过哪些、最好的一轮是多少，只记在读者自己的浏览器里（`localStorage` 的 `chronica.play`）。

### 故事的文字版：`read/`

地图集只有一个页面，内容都在浏览器里画出来，搜索引擎和链接预览看不到多少。所以 `python3 scripts/build_pages.py` 把每一章故事另外写成一个普通网页 `read/<语言>/<地区>/<章>/`，里面有全文、标题、简介和配图，每一步配一幅小地图，点一下就到地图集里的对应位置。小地图是不带文字的 SVG 文件 `read/maps/<地区>/<章>-<步>.svg`，由 `scripts/step_maps.py` 按该地区的边界、用地图集的配色画出，各种语言共用，名称由网页叠在上面；只有边界或步骤改动过的才会重画。脚本同时生成每种语言的章节目录、`404.html`、`sitemap.xml` 和 `robots.txt`。这些网页用 `css/read.css`，不开脚本也能读。故事卡片上的分享按钮给出这一章网页的地址，后面带上当前的一步（`?map=3`）：链接预览取自这个网页，浏览器打开后则直接转到地图集里的那一步。

每个网页都有目录：窗口宽时固定在正文左边，跟着正在读的段落走，并展开这一步的小标题；手机上是右下角的“目录”按钮（`js/read.js`，没有脚本时就是标题下面的一张列表）。每章最后是大事年表，由这一章各步引用的事件排成，点开看说明。

`read/<语言>/people/` 是人物索引，收录长文里写有小传的所有人，按地区和时代排列，可以按姓名（各种语言都行）或身份查找。入口在全部故事页、地图集面板底部和每篇小传上。人名用系统字体显示，因为标题字体几乎每一份都要下载才够用。

读者停在哪里，由 `js/place.js` 记在浏览器的 `localStorage` 里：记的是第几步、第几段，阅读视图、文字版和各种语言通用。读完一章，这一章的记录就删去。

地图旁的面板要短，文字版可以长。一章可以另写一份长文 `regions/<id>/read/<语言>/<章>.json`，同时在 `stories.json` 里给这一章加上 `"read": true`；文字版网页和地图集的“阅读全文”都用它，面板仍用 `locales` 里的短文。文件的形式是 `{"steps": [[内容块, …], …], "sources": [[书名, 说明], …]}`：`steps` 每一步一项，每项是一串内容块；`sources` 是这一章依据的史书和研究，列在最后的“资料来源”里，各语言可以不同。内容块有：

- 一个字符串是一段正文；
- `["h", 小标题]`；
- `["q", 当时人的话, 白话或 "", 出处]`；
- `["w", 人物, 生卒年, 小传, 年份, 身份]`：后两项给人物索引用，分别是归入哪一年（各语言相同）和一句身份说明（“唐朝女诗人”）；
- `["a", 追问, 回答]`；
- `["pic"]`：这一步的配图放在这里；不写就放在第一段后面。

各语言的内容块要一一对应，`check.py` 会检查。现在每一章都有长文，每步中文一千多字；新章节没有写长文时，沿用 `locales` 里的短文。正文里按 `locales/<语言>.json` 的 `story.ref` 写法提到另一章（“丝绸之路”一章），在地图集和文字版里都会变成通往那一章的链接。

改动某个地区的故事、文字或边界后要重新运行；过期时 `check.py` 会报错。`python3 scripts/build_pages.py cards`（需要 Pillow）用每章的封面生成分享时显示的 1200×630 图片 `regions/<id>/art/<章>-card.jpg`，新增或更换封面后要运行一次。

## 部署

网站全是静态文件，任何静态托管都可以。线上版本部署在 Cloudflare 上，是一个只提供静态文件的 Worker：
- `wrangler.jsonc` 写了 Worker 的名字和自定义域名，并让不存在的地址显示 `404.html`；
- `.assetsignore` 规定只上传页面和 `404.html`、样式、字体和脚本、图标和预览图、地球数据、故事的文字版网页、站点地图，以及语言和地区数据。脚本、Python 表格、各地区自绘的源快照和 README 都不上传；
- `index.html` 里 `UNPUBLISHED` 列出的地区也不上传，每个地区在 `.assetsignore` 里有一行 `/regions/<id>/`；
- `_headers` 让浏览器把字体和程序库缓存一年（内容一变文件名就变），图画和地形缓存一天，其余文件每次访问都检查有没有更新。更新程序库时，文件名里的版本号也要改。

部署自己的副本时，把 `wrangler.jsonc` 里的 `routes` 改成自己的域名（或者删掉，改用 workers.dev 地址），然后运行：

```bash
npx wrangler deploy
```

发布一个未发布的地区：把它的 id 从 `UNPUBLISHED` 里删掉，删掉 `.assetsignore` 里对应的那一行，再在 `index.html` 开头的 `description` 和 `og:description` 里写上它。然后运行 `python3 scripts/check.py`，再部署。

## 参与贡献

欢迎指正和补充，可以开 issue 或提交 pull request。

- **史实更正：** 请注明出处。
- **数据或翻译：** 提交前运行 `python3 scripts/check.py`，确认没有报错。

## 数据来源与许可

本项目（代码和数据）以 [GPL-3.0](LICENSE) 发布。

- 边界：[aourednik/historical-basemaps](https://github.com/aourednik/historical-basemaps)，GPL-3.0。`borders.json` 是它的衍生数据。
- 河流、湖泊、山脉、海岸线：[Natural Earth](https://www.naturalearthdata.com/)，公有领域。
- 高程和海深：Mapzen 的 [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)，由 SRTM、GMTED2010、ETOPO1 等数据制成（[署名说明](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)）。
- 图画：公有领域作品，取自维基共享资源和大都会艺术博物馆。每幅图的来源链接在各地区的 `art.json` 里。
- 事件、故事、译名为本项目整理。中国部分由 AI 助手（Claude）编写，2026 年 11 月对照网上资料核对过；各地区的依据见页面上的“资料与说明”（语言文件里的 `about`）。
- 程序库：[d3](https://d3js.org/) 和 [TopoJSON client](https://github.com/topojson/topojson-client)（均为 ISC 许可），放在 `js/vendor/`。
- 字体：Spectral、Noto Serif SC、IBM Plex Sans Condensed，由 [Google Fonts](https://github.com/google/fonts) 的版本裁剪而来（SIL 开源字体许可，许可文本在 `fonts/`）。裁剪后的 IBM Plex 改名为 “Chronica Figures”，因为它的许可规定只有原版可以用 “Plex” 这个名字。
