"""China's polity tables for scripts/build.py: which historical-basemaps snapshots to use and how to read them.

Names are keyed by the source NAME. Display names for every language live in locales/<lang>.json under "names";
a few names change with the year (Western and Eastern Han) and get a variant key such as "Han|eastern".
Lineage ids must match the "lineages" in region.json, which gives each one its colour and timeline lane.

The source is coarse for China: it lumps the Zhou states together, misses whole dynasties and has no snapshot for
key years. The snapshots marked "redrawn" below are built from a nearby source layer (BASE), with borders drawn here
as lines (SPLIT) and areas moved between polities (CUT). Those borders are approximate, at the scale of the map; where a
border followed the Huai, the Yangtze or the Yellow River, it is drawn along the river (along()).
"""
from shapely.geometry import LineString, Point
from shapely.ops import substring

# the snapshots used; negative years are BC (-500 = 500 BC, file world_bc500.geojson).
# Redrawn: -1750, -1500, -1250, -1000, -800, -700, -650, -600, -500, -453, -350, -300, -260, -221, 111, 127, 177, 229, 262, 280, 320, 360, 383, 400, 420, 439, 500, 540, 560, 580, 589, 610, 619, 630, 669, 742, 763, 819, 851, 910, 926, 938,
# 950, 958, 970, 1142, 1234, 1279, 1330, 1400, 1420, 1449, 1500, 1600, 1650, 1676, 1759, 1895 (and 1949).
# 119 BC, 1644 and 1860 are drawn at the end of this file, from the layers of 100 BC, 1650 and 1900; and 1046 BC, 89, 1206 and 1550 in
# its last section, from those of 1000 BC, 100, 1200 and 1600; and 1044 and 1363 at the very end, from
# those of 1000 and 1400. The warlords of 200 are drawn there too, and after them 154 BC and 25, from 119 BC and 1 BC.
# Left out: 1200 (Liao still stands, no Jin;
# 1142 replaces it), 1300 (= 1279), 1530 (= 1600), 1700 (keeps the Southern Ming, which ended in 1662), 1880 (= 1900).
YEARS = [-1750, -1500, -1250, -1046, -1000, -800, -700, -650, -600, -500, -453, -350, -300, -260, -221, -200, -154, -119, -100, -1, 25, 89, 100, 111, 127, 177, 200, 229, 262, 280, 320, 360, 383, 400, 420, 439, 500, 540, 560, 580,
         589, 610, 619, 630, 669, 700, 742, 763, 800, 819, 851, 900, 910,
         926, 938, 950, 958, 970, 1000, 1044, 1100, 1142, 1206, 1234, 1279, 1330, 1363, 1400, 1420, 1449, 1500, 1550, 1600, 1644, 1650, 1676, 1715, 1759, 1800, 1860, 1895, 1900, 1914, 1920, 1930, 1938, 1945, 1949, 1960,
         2000]
# For now the timeline ends with the Qing (region.json "end"); the later snapshots stay listed above for when it is
# extended, and 2000 gives the "today's borders" layer.
YEARS = [y for y in YEARS if y < 1912]
MODERN = 2000
# snapshots built from another year's historical-basemaps file: year -> source year
BASE = {-154: -100, 25: -1, 1044: 1000, 1363: 1400, -1750: -1000, -1500: -1000, -1250: -1000, -1046: -1000, -800: -1000, -650: -500, -600: -500, -453: -400, -350: -400, -260: -300, -221: -200, -119: -100, 89: 100, 111: 100, 127: 100, 177: 100, 229: 200, 262: 200, 280: 300, 320: 300, 360: 300, 383: 400, 420: 400, 439: 500, 540: 600, 560: 600, 580: 600,
        589: 600, 610: 600, 619: 600, 630: 600,
        669: 700, 742: 700, 763: 800, 819: 800, 851: 800, 910: 1000, 926: 1000, 938: 1000, 950: 1000, 958: 1000, 970: 1000,
        1142: 1200, 1206: 1200, 1234: 1279, 1330: 1279, 1420: 1400, 1449: 1400, 1550: 1600, 1644: 1650, 1676: 1650, 1759: 1783, 1860: 1900, 1895: 1900, 1949: 1960}


# Lineage = a colour family that persists across renamings (and drives the timeline lanes). Dependencies whose overlord
# belongs to a lineage are drawn in a paler shade of its colour.
LINEAGE_NAMES = {
    # the orthodox line of dynasties; in times of division it runs through Wei, the Jin and the Southern dynasties,
    # the Five Dynasties and the Song
    "china": ["Xia (Erlitou)", "Shang", "Western Zhou", "Eastern Zhou", "Qin Empire", "Han", "Cao Wei", "Jin", "Liu Song", "Southern Qi", "Liang (Xiao)",
              "Chen", "Sui Empire",
              "Tang Empire", "Later Liang", "Later Tang", "Later Jin", "Later Han", "Later Zhou",
              "Song Empire", "Great Khanate", "Ming Chinese Empire", "Qing Empire",
              "Republic of China", "China"],
    # dynasties founded by northern peoples that held north China without uniting it
    # only those that held all or most of the north, so that neighbouring northern states keep distinct colours
    "north": ["Later Zhao", "Former Qin", "Toba Wei", "Khitans", "Liao", "Jurchen Jin"],
    "steppe": ["Xiongnu", "Ruanruan", "Göktürks", "Western Gokturk Khaganate", "Uyghurs", "Mongol Empire",
               "Chagatai Khanate", "Moghulistan", "Northern Yuan", "Khalkha", "Oirat Confederation", "Dzungar Khanate",
               "Mongolia"],
    "tibet": ["Zhangzhung Kingdom", "Tibetan Empire", "Tibet"],
    "korea": ["Gojoseon", "Silla", "Goryeo", "Korea", "Korea, Republic of", "Korea, Democratic People's Republic of"],
    "japan": ["Yamato", "Japan", "Imperial Japan (Fujiwara)", "Shogun Japan (Kamakura)", "Japan (Muromachi)",
              "Japan (Warring States)", "Tokugawa shogunate", "Imperial Japan", "Empire of Japan", "Japan (USA)"],
    "vietnam": ["Annam", "Đại Việt", "Vietnam"],
    "russia": ["Tsardom of Muscovy", "Russian Empire", "USSR", "Russia"],
}
# overlord strings that appear in SUBJECTO but differ from a polity name
OVERLORD_LINEAGES = {"Russia": "russia"}


# Identity = what counts as "the same state" when diffing snapshots (renamings are not territorial change).
# Following the traditional (orthodox) division of Chinese history, every dynasty is a state of its own, so a change
# of dynasty shows as land changing hands; the halves of one dynasty (Western and Eastern Han, Jin, Song) are one state.
IDENTITY_GROUPS = {
    "zhou": ["Zhou (pre-dynastic)", "Western Zhou", "Eastern Zhou"],  # the Zhou before the conquest, and its two halves
    "qin": ["Qin", "Qin Empire"],  # the state of Qin and the Qin dynasty
    "yuan": ["Mongol Empire", "Great Khanate"],  # the Great Mongol State took the name Yuan in 1271
    "northern_yuan": ["Northern Yuan", "Khalkha"],  # the Yuan court in Mongolia after 1368
    "qing": ["Qing Empire"],
    "roc": ["Republic of China"],
    "liao": ["Khitans", "Liao"],
    "xia": ["Dingnan", "Xixia"],
    "nanzhao": ["Nanzhao", "Dachanghe", "Dayining", "Dali"],
    "chagatai": ["Chagatai Khanate", "Moghulistan"],
    "oirats": ["Oirat Confederation", "Dzungar Khanate"],
    "korea": ["Silla", "Goryeo", "Korea"],  # Goryeo absorbed Silla in 935; Joseon replaced Goryeo in 1392
    "japan": LINEAGE_NAMES["japan"],
    "vietnam": LINEAGE_NAMES["vietnam"],
    "russia": LINEAGE_NAMES["russia"],
}

# Source labels that are wrong for a snapshot, or spelt differently from one snapshot to the next:
# NAME -> [(test(year), corrected NAME)], first match wins.
always = lambda y: True
RENAMES = {
    # the 1000 BC layer (also the base of the Xia and Shang snapshots) lumps the Zhou states and Wu together; before
    # the Zhou conquest the block is the peoples of the Chinese sphere, in which the Xia and Shang are drawn
    "Zhoa": [(lambda y: y < -1046, "Sinic"), (always, "Zhou states")],
    "Wu": [(lambda y: y < -1046, "Sinic")],
    "Han Empire": [(lambda y: y < -206, "Qin Empire"), (always, "Han")],  # VARIANTS tells Western from Eastern Han
    "Han": [(lambda y: 220 < y < 266, "Cao Wei")],
    # Emperor Wu conquered Nanyue in 111 BC and Minyue in 110 BC; the -100 layer still has both
    "Nan-Yue": [(lambda y: y < -204, "Baiyue"), (lambda y: y > -111, "Han")],
    "Min-Yue": [(lambda y: y < -204, "Baiyue"), (lambda y: y > -110, "Han")],
    "Sixteen Kingdoms": [(lambda y: y == 383, "Former Qin")],  # the Former Qin had united the north in 376
    "Northern Liang": [(lambda y: y == 383, "Former Qin")],
    "Jin Empire": [(lambda y: y < 479, "Liu Song"), (lambda y: y < 502, "Southern Qi")],  # the 500 layer's south
    # the 600 layer's Sui is the base of the Northern and Southern dynasties snapshots; the 700 layer still calls the
    # Tang "Sui"
    "Sui Empire": [(lambda y: y < 550, "Eastern Wei"), (lambda y: y < 577, "Northern Qi"), (lambda y: y < 581, "Northern Zhou"),
                   (lambda y: y > 618, "Tang Empire")],
    "Göktürks": [(lambda y: y < 552, "Ruanruan")],  # the Turks overthrew the Rouran in 552
    "Ruanruan": [(lambda y: y < 402, "Rouran tribes")],  # the Rouran khaganate dates from 402
    "Jin": [(lambda y: 419 < y < 479, "Liu Song")],  # the 400 layer's Jin, as the base of 420
    # the 300 layer's Han Zhao covers the Ordos and Shengle, the Tuoba capital; Liu Yuan rose in 304
    "Han Zhao": [(lambda y: y < 304, "Jin"), (lambda y: y > 310, "Dai")],
    "Western Gokturk Khaganate": [(lambda y: y > 704, "Türgesh")],
    "Sasanian Empire": [(lambda y: y > 651, "Umayyad Caliphate")],  # the 700 layer still has the Sasanians
    "Yamato": [(lambda y: y > 701, "Japan")],
    # the Five Dynasties snapshots start from the Song of the 1000 layer
    "Song Empire": [(lambda y: y < 923, "Later Liang"), (lambda y: y < 936, "Later Tang"), (lambda y: y < 947, "Later Jin"),
                    (lambda y: y < 951, "Later Han"), (lambda y: y < 960, "Later Zhou")],
    "Xixia": [(lambda y: y < 1038, "Dingnan")],  # the Tangut Xia before it took the imperial title
    "Liao": [(lambda y: y < 916, "Khitans"), (lambda y: y > 1125, "Jurchen Jin")],  # the 1200 layer still has the Liao, which fell in 1125
    "Mongol Empire": [(lambda y: y < 1206, "Mongols")],
    "Sultanate of Delhi": [(lambda y: y < 1206, "Rajput kingdoms")],
    "Buyid dynasty": [(lambda y: y < 1200, "Seljuk Empire")],
    "Paekche": [(lambda y: y > 660, "Silla")],  # Baekje fell to Silla and the Tang in 660
    "Koguryo": [(lambda y: y == 669, "Andong Protectorate"), (lambda y: y > 668, "Balhae")],  # Goguryeo fell in 668; by 700 its northern lands were Balhae
    "Parhae": [(always, "Balhae")],
    "Silia": [(always, "Silla")],
    "Korea": [(lambda y: y < 918, "Silla"), (lambda y: y < 1392, "Goryeo")],  # the 1000 and 1100 layers call Goryeo "Korea"
    "Annam": [(lambda y: y < 939, "Tĩnh Hải"), (lambda y: y < 1804, "Đại Việt")],  # a Chinese circuit until 939  # the 1000 layer's Chinese name for Đại Cồ Việt
    "Tufan Empire": [(always, "Tibetan Empire")],
    "Tibetan Empire": [(lambda y: y > 842, "Tibet")],  # the empire broke up after 842; the 900 layer still has it
    "Nan-Zhao": [(always, "Nanzhao")],
    "Nan Chao": [(lambda y: y < 902, "Nanzhao"), (lambda y: y < 929, "Dachanghe"), (lambda y: y < 937, "Dayining"),
                 (always, "Dali")],  # Nanzhao fell in 902; the kingdom of Dali from 937
    # the island belonged to the empire on the mainland
    "Hainan": [(lambda y: 669 <= y <= 900, "Tang Empire"), (lambda y: 905 < y < 971, "Southern Han"),
               (lambda y: 1000 <= y < 1279, "Song Empire"), (lambda y: 1279 <= y < 1368, "Great Khanate"),
               (lambda y: 1368 <= y <= 1449, "Ming Chinese Empire")],
    # in 1234 the empire was still one, under Ögedei
    **{n: [(lambda y: y == 1234, "Mongol Empire")] for n in ("Khanate of the Golden Horde", "Ilkhanate")},
    "Great Khanate": [(lambda y: y == 1234, "Mongol Empire"), (lambda y: y > 1368, "Northern Yuan")],  # the 1400 layer still has the Yuan; see REASSIGN
    "Chagatai Khanate": [(lambda y: y == 1234, "Mongol Empire"), (lambda y: y > 1347, "Moghulistan")],  # the eastern Chagatai khanate
    "Shogun Japan (Kamakura)": [(lambda y: y > 1336, "Japan (Muromachi)")],
    "Pagan": [(lambda y: y == 1330, "Burmese kingdoms"), (lambda y: y > 1300, "Ava")],  # Pinya and Sagaing until Ava, 1365
    "central Asian khanates": [(lambda y: y == 1600, "Oirat Confederation"),
                               (lambda y: y in (1644, 1650, 1676, 1715), "Dzungar Khanate")],
    # the Southern Ming of the 1650 layer was gone by 1662: in 1676 its lands are Qing, less what the Three Feudatories hold (CUT)
    "Post-Ming Warlords": [(lambda y: y == 1676, "Qing Empire")],
    "Taiwan": [(lambda y: y < 1624, "Taiwanese Tribes"), (lambda y: 1683 < y < 1895, "Qing Empire"),
               (lambda y: y == 1945, "Republic of China")],  # a Qing prefecture from 1684; returned to China in 1945
    "Manchu Empire": [(lambda y: y < 1912, "Qing Empire"), (always, "Republic of China")],
    "Hong Kong": [(lambda y: y < 1841, "Qing Empire"), (lambda y: y >= 1997, "China")],  # British from 1841 to 1997
    # the Beiyang and then the Nationalist government, with the warlords who governed provinces under them
    "Chinese Warlords": [(always, "Republic of China")],
    "Chinese warlords": [(always, "Republic of China")],
    "Xinjiang": [(always, "Republic of China")],
    "Manchuria": [(lambda y: y in (1920, 1930, 1945), "Republic of China")],  # the Fengtian clique; back from Manchukuo in 1945
    "Mongolia": [(lambda y: y == 1920, "Republic of China")],  # occupied by Xu Shuzheng's army from 1919 to 1921
    "China": [(lambda y: y < 1949, "Republic of China")],
    "Tibet": [(lambda y: y in (1279, 1330), "Great Khanate"),  # governed from Dadu, through the bureau later called Xuanzheng Yuan
              (lambda y: y > 1951, "China")],  # the 1960 layer still draws Tibet apart; the PRC took it in 1950-51
    "Japan": [(lambda y: 1945 <= y < 1952, "Japan (USA)")],
    "White Russia": [(lambda y: y == 1930, "USSR")],  # the 1930 layer labels the whole Soviet Union "White Russia"
    "Far Eastern SSR": [(lambda y: y > 1922, "USSR")],  # merged into Soviet Russia in 1922
}
# polygons named after the group they belong to (PARTOF) rather than their own label
GROUP_RENAMES = {}
# source polygons that are not polities at all; they are dropped
NOT_POLITIES = {"Hövsgöl Nuur"}  # the -100 layer draws Lake Khövsgöl as a polity
# misspelt overlords (SUBJECTO): source spelling -> NAME
# the Southern Xiongnu submitted to the Han in 50; the 400 layer makes Persia a dependency of "Persi"
OVERLORD_RENAMES = {"S. Xiongnu": "Han", "Persi": "Persia", "Manchu Empire": "Qing Empire"}
# overlords the source gets wrong, by NAME: [(year test, overlord NAME, or "" for none)]. The Yuan emperor was himself the
# Great Khan; by 1400 no Mongol Empire stood over the Northern Yuan, Tibet
# or the khanates; the Dutch, not the Qing, held the Middag Kingdom in 1650; Bactria owed the Scythians nothing in 221–200 BC.
# Also overlords for polities drawn here: the lords enfeoffed by the Western Zhou kings (and Qin, a Zhou dependency) are
# drawn in the Zhou's paler shade until 771 BC.
fief = [(lambda y: y < -771, "Western Zhou")]
OVERLORD_FIXES = {
    **{n: fief for n in ("Qi", "Lu", "Wey", "Song", "Yan", "Jin (Spring and Autumn)", "Qin")},
    "Great Khanate": [(lambda y: True, "")],
    "Tibet": [(lambda y: y in (1234, 1400, 1420, 1449), "")],  # the first Mongol army entered Tibet in 1240
    "Northern Yuan": [(lambda y: True, "")],
    "White Horde": [(lambda y: True, "")],
    "Moghulistan": [(lambda y: True, "")],
    "Middag Kingdom": [(lambda y: y == 1644, ""), (lambda y: y == 1650, "Netherlands")],  # it submitted to the Dutch in 1645
    "Bactria": [(lambda y: True, "")],
}

# Peoples, tribes and archaeological cultures rather than states: drawn pale, and their spread between snapshots
# (often just the source mapping them in one year and not the next) is not counted as a territorial change.
PEOPLES = {
    "Sinic", "Proto-Shang", "Dongyi", "Ancient Shu", "Lower Xiajiadian culture", "Qijia culture", "Guifang", "Qiang",
    "Tibetans", "Proto-Tibetan cultures", "Gandhara grave culture", "Proto-Altaic pastoralists", "Paleo-Siberian hunter-gatherers",
    "Siberians", "Finno-Ugric taiga hunter-gatherers", "Karasuk culture", "Iranian pastoralists", "Scythians", "Saces", "Turcik tribes", "Donghu tribes",
    "Xianbei", "Rouran tribes", "Mongols", "Kurykans", "Bashkirs", "Tungus", "Tungusic Tribes", "Jurchens", "Paleo-Koreans",
    "Late Jomon culture", "Yayoi", "Ainu", "Ainus", "Austro-Asiatic rice cultures", "Proto-Thai cultures", "Thai",
    "Mon-Khmer", "Burmese", "Malays", "Malay", "Baiyue", "Hainan", "Taiwanese Tribes", "Dravidians", "Vedic Aryans",
    "Iron Age megalith cultures", "Iron Age chieftainships",
}

# year-dependent display names: NAME -> [(test(year), tag)], first match wins
VARIANTS = {
    "Han": [(lambda y: y < 9, "western"), (always, "eastern")],
    "Jin": [(lambda y: y < 317, "western"), (always, "eastern")],
    "Song Empire": [(lambda y: y > 1127, "southern")],
    "Korea": [(lambda y: 1897 <= y < 1910, "empire")],
    "Vietnam": [(lambda y: y < 1887, "nguyen")],
    "Tibet": [(lambda y: y < 1279, "fragments")],  # after the empire broke up, before Yuan rule
}


# geometry fixes, applied by scripts/build.py:
# unnamed source polygons that are really a known state: (years, a point inside it, NAME)
UNNAMED = [((1895, 1900), (121.0, 23.8), "Imperial Japan")]  # Taiwan, ceded to Japan in 1895
# polygons that swallow a neighbour: (year, NAME, neighbour NAME, a year whose outline of the neighbour is used);
# the part inside that outline goes back to the neighbour
REASSIGN = [(1400, "Northern Yuan", "Ming Chinese Empire", 1500),  # the Ming of 1500 stands in for that of 1400
            # the 1279 layer, base of 1234, has the Song and Dali inside the empire that conquered them
            (1234, "Mongol Empire", "Dali", 1142), (1234, "Mongol Empire", "Song Empire", 1142)]

# Areas and border lines for CUT and SPLIT, as (longitude, latitude). Lines run a little past the polity they cut.
WORLD = [(62, 8), (148, 8), (148, 57), (62, 57)]

# River courses for borders that followed a river, traced from Natural Earth's 10 m rivers (public domain) at about the
# detail of the rivers drawn on the map
# the Huai from its upper course down to Xuyi (where its old course, used until 1194, turned north-east to the sea)
HUAI = [(113.72, 32.42), (113.85, 32.41), (113.9, 32.28), (113.95, 32.24), (114.02, 32.25), (114.13, 32.45),
        (114.31, 32.36), (114.36, 32.29), (114.66, 32.31), (114.66, 32.29), (114.72, 32.32), (114.93, 32.27),
        (115.08, 32.31), (115.11, 32.37), (115.22, 32.33), (115.43, 32.43), (115.65, 32.4), (115.69, 32.49),
        (115.79, 32.47), (115.88, 32.57), (115.99, 32.61), (116.11, 32.52), (116.17, 32.43), (116.29, 32.52),
        (116.44, 32.44), (116.56, 32.53), (116.64, 32.54), (116.73, 32.61), (116.69, 32.67), (116.73, 32.69),
        (116.73, 32.73), (116.88, 32.63), (117.01, 32.67), (117.08, 32.7), (117.1, 32.82), (117.17, 32.85),
        (117.19, 32.94), (117.53, 32.97), (117.65, 32.9), (117.76, 33.05), (117.89, 33.05), (117.91, 33.16),
        (118.13, 33.17), (118.18, 33.21), (118.22, 33.18), (118.22, 33.08), (118.29, 32.98), (118.39, 32.98),
        (118.47, 33.03)]
# the Yangtze from Chenglingji (Yueyang) down to Zhenjiang; the estuary below is drawn by hand
YANGTZE = [(113.12, 29.46), (113.42, 29.76), (113.66, 29.95), (113.75, 29.92), (113.79, 29.93), (113.92, 30.03),
           (114.06, 30.09), (114.06, 30.12), (113.98, 30.18), (113.87, 30.18), (113.86, 30.23), (113.97, 30.29),
           (114.05, 30.24), (114.11, 30.35), (114.31, 30.61), (114.43, 30.69), (114.5, 30.67), (114.6, 30.57),
           (114.84, 30.61), (114.81, 30.53), (114.83, 30.44), (115.05, 30.37), (115.07, 30.24), (115.19, 30.21),
           (115.46, 29.87), (115.7, 29.86), (115.74, 29.81), (115.89, 29.73), (116.11, 29.79), (116.27, 29.79),
           (116.39, 29.88), (116.51, 29.89), (116.64, 30.04), (116.81, 30.1), (116.91, 30.27), (116.89, 30.42),
           (117.01, 30.48), (117.21, 30.51), (117.23, 30.67), (117.43, 30.7), (117.7, 30.8), (117.79, 31.12),
           (117.86, 31.14), (117.91, 31.09), (117.95, 31.09), (117.99, 31.12), (118.01, 31.24), (118.31, 31.31),
           (118.3, 31.44), (118.38, 31.56), (118.43, 31.72), (118.77, 32.19), (118.91, 32.17), (119.08, 32.23),
           (119.25, 32.2), (119.5, 32.24), (119.61, 32.2)]
# the Yellow River between Shanxi and Shaanxi, from Togtoh down to Tongguan
YELLOW = [(111.12, 40.24), (111.3, 40.16), (111.4, 40.05), (111.44, 39.92), (111.36, 39.75), (111.46, 39.62),
          (111.42, 39.62), (111.42, 39.52), (111.34, 39.44), (111.16, 39.42), (111.11, 39.38), (111.23, 39.3),
          (111.12, 39.07), (110.97, 38.97), (111.0, 38.9), (110.87, 38.62), (110.9, 38.53), (110.85, 38.46),
          (110.79, 38.44), (110.66, 38.31), (110.58, 38.29), (110.57, 38.23), (110.5, 38.17), (110.52, 37.95),
          (110.58, 37.93), (110.65, 37.81), (110.74, 37.77), (110.74, 37.73), (110.7, 37.71), (110.79, 37.66),
          (110.77, 37.62), (110.79, 37.56), (110.74, 37.47), (110.64, 37.42), (110.63, 37.38), (110.69, 37.36),
          (110.67, 37.28), (110.42, 37.03), (110.44, 37.02), (110.37, 37.02), (110.42, 36.97), (110.37, 36.89),
          (110.42, 36.82), (110.38, 36.77), (110.44, 36.73), (110.39, 36.69), (110.48, 36.59), (110.5, 36.52),
          (110.45, 36.14), (110.62, 35.6), (110.56, 35.51), (110.55, 35.44), (110.33, 35.2), (110.24, 34.8),
          (110.27, 34.64)]


def along(river, a, b):
    """the river's course from the point on it nearest a to the point nearest b"""
    line = LineString(river)
    da, db = line.project(Point(a)), line.project(Point(b))
    pts = list(substring(line, min(da, db), max(da, db)).coords)
    return pts if da <= db else pts[::-1]

# the Western Regions held by the Tang from 692: the Tarim Basin, Turfan, Hami, Dunhuang and Beiting
WESTERN_REGIONS = [(73.5, 39.0), (75.0, 40.6), (78.0, 41.8), (80.5, 42.2), (83.0, 42.8), (84.5, 43.6), (86.0, 44.6),
                   (88.5, 45.0), (91.0, 45.0), (93.5, 44.2), (95.5, 43.0), (96.8, 41.5), (97.5, 40.0), (96.0, 38.6),
                   (93.5, 38.3), (90.0, 37.4), (86.0, 36.4), (82.0, 35.8), (79.0, 36.0), (76.5, 36.6), (75.0, 37.2),
                   (73.8, 38.2)]
# the Qaidam Basin and the Kunlun, south of the Western Regions; Tibetan from 663
QAIDAM = [(75.0, 35.0), (101.0, 35.0), (100.5, 38.5), (97.5, 40.0), (96.0, 38.6), (93.5, 38.3), (90.0, 37.4), (86.0, 36.4),
          (82.0, 35.8), (79.0, 36.0), (76.5, 36.6), (75.0, 37.2)]
MONGOLIA = [(87.5, 49.5), (90.0, 51.5), (95.0, 52.5), (100.0, 52.5), (104.0, 52.0), (108.0, 52.0), (112.0, 51.0),
            (116.0, 50.5), (119.5, 50.0), (120.5, 47.5), (120.0, 45.0), (118.5, 43.0), (116.0, 41.5), (112.0, 40.0),
            (108.0, 38.0), (104.0, 38.0), (100.0, 40.0), (96.5, 42.0), (93.0, 44.5), (90.0, 46.5)]
# Manchuria east of the Greater Khingan, up to the Stanovoy Range, outside the Ming wall around Liaodong
MANCHURIA = [(118.5, 43.0), (120.0, 45.0), (120.5, 47.5), (119.5, 50.0), (121.0, 53.3), (126.0, 54.0), (135.0, 55.0),
             (141.5, 55.0), (141.5, 42.0), (130.7, 42.5), (129.0, 42.0), (128.0, 41.5), (126.5, 41.6), (125.0, 40.9),
             (124.6, 42.0), (123.5, 42.6), (122.0, 42.6), (120.5, 42.3)]
KOREA = [(124.0, 39.6), (124.6, 40.1), (125.5, 40.6), (126.6, 41.6), (127.5, 41.5), (128.3, 41.9), (128.9, 42.3),
         (129.7, 42.4), (130.4, 42.6), (131.0, 42.0), (131.0, 33.0), (124.0, 33.0)]

# the Warring States around 300 BC; the source block also covers Qin's lands east of its own polygon
QIN_E_300 = [(107.5, 37.6), (109.0, 37.7), *along(YELLOW, (110.4, 37.5), (110.27, 34.64)), (111.0, 34.5),
             (111.2, 34.0), (110.8, 33.4), (110.3, 32.9), (110.2, 31.2), (109.6, 30.0), (108.8, 29.0), (108.0, 28.3),
             (106.0, 28.0)]
YAN_300 = [(114.6, 42.5), (115.0, 40.8), (115.2, 39.7), (115.7, 39.0), (116.6, 38.6), (117.6, 38.35), (119.5, 38.3)]
ZHONGSHAN_300 = [(113.95, 38.05), (114.25, 38.85), (115.05, 38.95), (115.45, 38.4), (114.95, 37.85), (113.95, 38.05)]
ZHAO_300 = [(110.0, 36.7), (111.6, 36.6), (112.4, 36.95), (113.4, 36.95), (113.9, 36.6), (114.4, 36.45), (115.0, 36.45),
            (115.6, 36.6), (116.2, 37.3), (116.6, 38.0), (116.7, 38.8)]
HAN_W_300 = [(112.1, 37.2), (112.0, 35.9), (112.25, 35.15), (111.3, 34.85), (109.5, 34.5)]  # Han and Wei's Hedong
HAN_E_300 = [(114.1, 36.7), (113.6, 35.6), (113.2, 35.15), (113.9, 34.7), (114.0, 33.9), (113.9, 33.2)]
WEI_QI_300 = [(115.7, 37.0), (115.5, 35.9), (115.0, 35.4), (114.7, 35.0)]
SONG_QI_300 = [(114.7, 35.2), (116.3, 35.05), (117.6, 34.6), (118.3, 34.2)]
WEI_SONG_300 = [(114.9, 35.3), (114.9, 34.2), (115.0, 33.4)]
CHU_300 = [(110.0, 33.6), (111.2, 33.6), (112.0, 33.5), (113.0, 33.45), (113.9, 33.45), (114.6, 33.6), (115.4, 33.75),
           (116.0, 33.65), (116.7, 33.85), (117.4, 34.05), (118.2, 34.35), (118.7, 34.9), (119.4, 35.25), (120.2, 35.4)]
ZHOU_300 = [(112.1, 34.55), (112.3, 34.85), (112.95, 34.82), (113.0, 34.55), (112.6, 34.4), (112.1, 34.55)]

# the early Warring States after Jin was partitioned (453 BC; the same map serves 350 BC, after Han took Zheng): Qin and Ba-Shu as in 500 BC, Zheng and Lu still
# standing, Yue holding the old lands of Wu; the other borders as in 300 BC
ZHAO_400 = [(109.3, 36.7)] + ZHAO_300[1:-1] + [(116.8, 39.1)]
ZHENG_400 = [(111.9, 35.3), (112.6, 35.0), (113.8, 35.1)]  # the Yellow River between Han's Shangdang and Zheng
# Zheng's west border, east of the Zhou domain: the lands west and south of Luoyang (Yiyang) were Han's
ZHENG_W_453 = [(113.2, 35.2), (113.1, 34.5), (113.2, 34.0), (113.3, 33.2)]
YUE_400 = [(116.3, 34.0), (116.6, 32.6), (117.2, 31.5), (117.0, 30.3), (117.6, 29.2), (118.3, 28.2), (118.6, 26.9)]

# Xia, Shang and Western Zhou (1750-800 BC), drawn from the archaeology and the traditional accounts; all approximate.
# 1750 BC: the Erlitou culture (taken to be the late Xia) in western Henan and southern Shanxi, and the cultures around it
XIA_1750 = [(110.6, 34.3), (110.4, 34.75), (110.7, 35.2), (111.3, 35.7), (111.9, 35.75), (112.3, 35.3), (112.9, 35.15),
            (113.6, 34.95), (114.0, 34.5), (113.9, 33.9), (113.4, 33.55), (112.7, 33.6), (112.0, 33.75), (111.3, 33.95), (110.6, 34.3)]
PROTO_SHANG_1750 = [(113.75, 35.15), (114.0, 36.2), (114.2, 37.3), (114.6, 38.3), (115.4, 38.4), (115.6, 37.3), (115.4, 36.0),
                    (114.8, 35.3), (114.1, 35.0), (113.75, 35.15)]  # the Xiaqiyuan culture
DONGYI_1750 = [(115.8, 36.6), (116.6, 37.6), (118.0, 38.0), (119.5, 37.6), (121.0, 37.6), (122.6, 37.4), (122.6, 36.8),
               (120.8, 35.8), (119.6, 34.9), (118.8, 34.3), (117.6, 34.2), (116.6, 34.5), (115.9, 35.4), (115.8, 36.6)]  # Yueshi
# the Chengdu plain, which the source gives to the Tibetans, to no one or to the rice cultures until Qin took Shu in 316 BC:
# the Sanxingdui culture, then Shu
SHU = [(103.3, 30.2), (103.4, 31.4), (104.2, 31.8), (105.4, 31.6), (105.4, 30.0), (104.2, 29.7), (103.3, 30.2)]
XIAJIADIAN_1750 = [(115.5, 40.0), (116.0, 41.4), (117.5, 42.6), (119.5, 43.2), (121.0, 42.5), (121.5, 41.3), (120.0, 40.2),
                   (118.5, 39.7), (117.0, 39.6), (115.5, 40.0)]
QIJIA_1750 = [(102.6, 35.0), (102.8, 36.6), (104.0, 37.3), (105.6, 36.8), (106.4, 35.9), (106.0, 34.8), (104.6, 34.4), (103.4, 34.5),
              (102.6, 35.0)]
# 1500 BC: the early Shang (Erligang) from eastern Guanzhong to western Shandong and central Hebei, with Panlongcheng on the
# Yangtze
SHANG_1500 = [(108.8, 34.0), (108.9, 34.6), (109.8, 34.95), (110.6, 35.4), (111.4, 35.8), (112.2, 36.1), (113.0, 36.6), (113.6, 37.5),
              (114.2, 38.3), (115.0, 38.6), (115.9, 38.0), (116.5, 37.3), (117.5, 37.0), (117.7, 36.3), (117.3, 35.5), (117.0, 34.7),
              (116.7, 33.8), (116.1, 32.9), (115.4, 32.1), (114.9, 31.3), (114.6, 30.5), (114.0, 30.4), (113.8, 31.1), (113.6, 31.9),
              (113.0, 32.6), (112.2, 33.0), (111.4, 33.4), (110.4, 33.7), (109.6, 33.8), (108.8, 34.0)]
DONGYI_1500 = [(116.6, 37.6), (118.0, 38.1), (119.5, 37.6), (121.0, 37.6), (122.6, 37.4), (122.6, 36.8), (120.8, 35.8), (119.6, 34.9),
               (118.8, 34.3), (117.8, 34.0), (117.0, 34.7), (117.3, 35.5), (117.7, 36.3), (117.5, 37.0), (116.5, 37.3), (116.6, 37.6)]
# 1250 BC: the late Shang under Wu Ding, out of Guanzhong and the Yangtze; the Zhou on the Jing River and at Zhouyuan, the
# Guifang in the northern loess plateau, the Qiang in the west, the Yi in the east
SHANG_1250 = [(112.0, 34.3), (112.2, 35.1), (112.8, 35.5), (113.3, 36.3), (113.7, 37.3), (114.2, 38.2), (114.9, 38.8), (115.8, 38.6),
              (116.5, 37.8), (117.2, 37.3), (118.0, 37.2), (118.7, 36.8), (118.5, 35.9), (117.8, 35.1), (117.4, 34.2), (116.8, 33.4),
              (115.9, 32.8), (114.8, 32.6), (113.8, 32.8), (113.0, 33.3), (112.3, 33.7), (112.0, 34.3)]
ZHOU_1250 = [(107.0, 34.5), (107.3, 35.6), (108.2, 35.9), (108.8, 35.5), (108.7, 34.5), (108.0, 34.3), (107.0, 34.5)]
GUIFANG_1250 = [(108.4, 36.6), (108.6, 38.4), (109.6, 39.5), (111.0, 40.0), (112.4, 39.5), (112.9, 38.5), (112.6, 37.5), (111.8, 36.9),
                (110.6, 36.6), (109.4, 36.4), (108.4, 36.6)]
QIANG_1250 = [(103.6, 34.4), (103.8, 36.3), (105.0, 36.9), (106.3, 36.4), (106.8, 35.4), (106.4, 34.7), (105.2, 34.2), (103.6, 34.4)]
DONGYI_1250 = [(117.2, 37.5), (118.5, 38.0), (119.5, 37.6), (121.0, 37.6), (122.6, 37.4), (122.6, 36.8), (120.8, 35.8), (119.6, 34.9),
               (118.8, 34.0), (118.0, 33.6), (117.4, 34.2), (117.8, 35.1), (118.5, 35.9), (118.7, 36.8), (118.0, 37.2), (117.2, 37.5)]
# the rest of the block: the peoples of the Chinese sphere
SINIC_SEEDS = [(110.0, 29.5), (113.5, 27.5), (107.0, 38.0), (117.0, 31.0), (119.8, 29.0), (106.0, 26.0), (124.0, 42.0), (113.5, 40.6),
               (101.0, 37.5), (110.0, 33.0)]
# 1000 and 800 BC: the Western Zhou royal domain from Zongzhou (Guanzhong) to Chengzhou (Luoyi), and the major fiefs; the
# others as in 700 BC. Jin and Chu were smaller in 1000 BC; Qin was a Zhou dependency in the far west by 800 BC
WZHOU_1000 = [(106.6, 34.2), (106.8, 34.9), (107.6, 35.2), (108.6, 35.1), (109.6, 34.95), (110.4, 34.85), (111.2, 34.9), (111.7, 34.95),
              (112.9, 35.05), (113.1, 34.6), (112.9, 34.1), (112.0, 34.0), (111.0, 34.1), (110.2, 33.9), (109.2, 33.8), (108.0, 33.85),
              (107.2, 34.0), (106.6, 34.2)]
JIN_1000 = [(111.15, 35.35), (111.25, 36.15), (111.9, 36.35), (112.35, 35.95), (112.15, 35.4), (111.6, 35.25), (111.15, 35.35)]
CHU_1000 = [(110.8, 31.6), (110.9, 32.7), (111.6, 33.2), (112.3, 32.7), (112.3, 31.6), (111.6, 31.1), (110.8, 31.6)]
QIN_800 = [(104.6, 34.0), (104.7, 35.0), (105.8, 35.2), (106.5, 34.9), (106.5, 34.25), (105.6, 33.9), (104.6, 34.0)]

# The early Spring and Autumn period (700, 650 and 600 BC): the major states drawn as closed outlines; the rest of the
# source's block stays "Zhou states", the many small states and the Rong, Di and Yi peoples among them
ZHOU_700 = [(111.6, 34.4), (111.9, 35.05), (113.1, 35.1), (113.1, 34.3), (112.1, 34.1), (111.6, 34.4)]
ZHENG_700 = [(113.2, 34.95), (114.4, 34.95), (114.6, 34.2), (113.9, 33.9), (113.2, 34.2), (113.2, 34.95)]
WEY_700 = [(114.0, 36.2), (115.3, 36.2), (115.6, 35.5), (114.9, 35.15), (114.0, 35.4), (114.0, 36.2)]
SONG_700 = [(115.0, 34.9), (116.4, 34.8), (116.6, 34.0), (115.6, 33.8), (115.0, 34.2), (115.0, 34.9)]
LU_700 = [(116.4, 35.9), (117.6, 35.9), (117.7, 35.1), (116.6, 35.0), (116.4, 35.9)]
QI_700 = [(116.8, 37.3), (117.4, 36.1), (118.8, 35.9), (119.6, 36.5), (119.4, 37.3), (118.3, 37.8), (116.8, 37.3)]
JIN_700 = [(110.9, 35.1), (110.8, 36.0), (111.6, 36.4), (112.4, 36.1), (112.3, 35.4), (111.6, 35.0), (110.9, 35.1)]
QIN_700 = [(104.5, 35.8), (106.5, 35.6), (108.7, 35.0), (108.9, 34.0), (107.5, 33.7), (105.5, 33.9), (104.5, 34.5), (104.5, 35.8)]
CHU_700 = [(110.8, 32.6), (112.6, 32.6), (113.6, 31.8), (113.8, 30.6), (113.2, 29.6), (111.8, 29.6), (110.8, 30.5), (110.8, 32.6)]
YAN_700 = [(115.3, 40.6), (115.5, 39.3), (116.6, 38.9), (117.9, 39.2), (118.4, 40.0), (117.2, 40.8), (115.3, 40.6)]
# 650 BC: Qi under Duke Huan, Jin under Duke Xian, Chu north to the Nanyang basin, Qin under Duke Mu; Wey moved south
QI_650 = [(116.3, 37.8), (116.6, 36.4), (117.6, 36.0), (118.8, 35.9), (119.8, 36.2), (119.9, 37.0), (119.2, 37.9), (117.8, 38.2),
          (116.3, 37.8)]
JIN_650 = [(110.5, 34.6), (110.5, 36.0), (111.0, 37.2), (112.0, 37.4), (112.8, 36.6), (112.6, 35.4), (111.9, 35.1), (111.2, 34.6),
           (110.5, 34.6)]
QIN_650 = [(104.5, 35.8), (106.5, 35.9), (108.5, 35.5), (109.9, 35.0), (110.0, 34.3), (108.9, 33.8), (107.5, 33.7), (105.5, 33.9),
           (104.5, 34.5), (104.5, 35.8)]
CHU_650 = [(110.6, 33.0), (111.8, 33.3), (113.0, 33.5), (114.2, 33.0), (115.0, 32.4), (114.8, 31.2), (114.0, 30.3), (113.2, 29.2),
           (111.8, 29.3), (110.6, 30.4), (110.6, 33.0)]
WEY_650 = [(114.3, 35.2), (114.4, 35.8), (115.2, 35.8), (115.4, 35.3), (114.9, 35.0), (114.3, 35.2)]
WU_650 = [(117.8, 32.8), (119.2, 33.6), (121.0, 33.0), (121.6, 31.5), (121.0, 30.8), (119.6, 30.6), (118.6, 30.6), (117.8, 31.4),
          (117.8, 32.8)]
YUE_650 = [(119.6, 30.6), (121.0, 30.8), (122.0, 30.0), (121.5, 28.8), (120.2, 28.6), (119.4, 29.3), (119.6, 30.6)]
BASHU = [(103.5, 33.4), (107.5, 33.3), (110.2, 32.4), (110.4, 31.4), (109.8, 30.5), (109.3, 29.0), (108.6, 27.0), (103.5, 27.0),
         (103.5, 33.4)]
# 600 BC: Jin and Chu at their contest, Qin master of the western Rong
JIN_600 = [(110.4, 34.6), (110.4, 36.5), (110.8, 38.0), (112.2, 38.4), (113.6, 38.0), (114.2, 36.8), (114.6, 35.6), (113.6, 35.1),
           (112.5, 34.95), (111.6, 34.7), (110.4, 34.6)]
CHU_600 = [(110.6, 33.4), (111.8, 33.6), (113.2, 33.8), (114.6, 33.6), (115.8, 33.0), (116.6, 32.2), (117.2, 31.0), (116.6, 29.6),
           (115.0, 28.8), (113.4, 28.6), (111.6, 28.8), (110.4, 30.0), (110.6, 33.4)]
QIN_600 = [(103.8, 36.4), (106.0, 36.4), (108.5, 35.6), (109.9, 35.0), (110.0, 34.3), (108.9, 33.8), (107.5, 33.7), (105.5, 33.9),
           (103.8, 34.6), (103.8, 36.4)]
WEY_600 = [(114.7, 35.3), (114.7, 36.1), (115.6, 36.1), (115.9, 35.6), (115.5, 35.1), (114.7, 35.3)]
ZHOU_600 = [(111.9, 34.5), (112.2, 34.95), (112.95, 34.92), (113.05, 34.5), (112.6, 34.25), (111.9, 34.5)]
# the rest of the block: the small states and the peoples among them
OTHERS = [(113.0, 37.8), (115.5, 37.5), (109.5, 37.0), (106.0, 36.8), (115.6, 32.6), (117.0, 30.0), (112.0, 27.8), (110.0, 39.5),
          (117.0, 34.0)]
OTHERS_600 = [(113.0, 39.2), (115.5, 37.5), (109.5, 37.0), (106.0, 37.0), (117.0, 33.6), (118.2, 29.5), (112.0, 27.5), (110.0, 39.5)]

# the late Warring States in 260 BC, before Changping: Qin holds Hedong, Nanyang and the Chu heartland around Ying
QIN_E_260 = [(107.5, 39.0), (110.0, 38.6), (110.6, 37.5), (111.0, 36.8), (112.0, 36.3), (112.6, 35.6), (113.0, 35.15), (112.7, 34.6),
             (112.3, 34.0), (112.6, 33.3), (113.4, 32.6), (113.8, 31.5), (113.6, 30.2), (113.0, 29.2), (111.5, 28.5), (110.0, 27.5),
             (108.0, 25.0)]
ZHAO_260 = [(110.0, 36.7), (111.6, 36.4), (112.4, 35.9), (113.2, 35.5), (113.9, 36.2), (114.4, 36.45), (115.0, 36.45), (115.6, 36.6),
            (116.2, 37.3), (116.6, 38.0), (116.7, 38.8)]  # Zhao with Shangdang (262)
HAN_260 = [(112.9, 34.7), (113.9, 34.8), (114.2, 34.2), (113.9, 33.6), (113.0, 33.6), (112.7, 34.1), (112.9, 34.7)]
CHU_260 = [(112.4, 33.6), (113.6, 33.6), (114.6, 33.9), (115.6, 34.2), (116.6, 34.6), (117.6, 35.0), (118.6, 35.4), (120.6, 35.6)]
WEI_QI_260 = [(115.7, 37.0), (115.5, 35.9), (115.9, 35.1), (116.4, 34.4)]

# the Spring and Autumn states around 500 BC
QIN_500 = [(109.6, 41.0), (110.0, 37.5), (109.9, 35.6), (110.1, 34.6), (110.6, 33.9), (109.0, 33.7), (107.0, 33.6),
           (105.5, 33.7), (103.8, 33.5)]
BA_500 = [(110.5, 34.2), (110.4, 31.6), (109.8, 30.5), (109.3, 29.0), (108.6, 26.8)]
YAN_500 = [(114.0, 41.5), (114.6, 40.2), (115.3, 39.4), (116.2, 38.9), (117.3, 38.6), (119.0, 38.4)]
JIN_S_500 = [(109.8, 34.7), (111.3, 34.85), (112.2, 35.0), (113.0, 35.05), (114.0, 35.15), (114.8, 35.3), (115.6, 35.5),
             (116.1, 35.8), (116.6, 36.0)]
JIN_QI_500 = [(116.2, 39.3), (116.4, 38.0), (116.3, 37.0), (116.0, 36.3), (116.1, 35.6)]
CHU_500 = [(110.4, 34.0), (111.3, 33.8), (112.3, 33.6), (113.3, 33.75), (114.2, 34.0), (115.0, 33.95), (115.8, 33.6),
           (116.4, 33.2), (116.8, 32.8), (117.0, 32.0), (116.8, 31.0), (116.3, 30.0), (116.6, 29.0), (117.2, 28.0),
           (117.4, 26.8)]
WU_N_500 = [(116.0, 33.2), (117.2, 33.8), (118.2, 34.3), (119.2, 34.6), (120.5, 34.7)]
WU_YUE_500 = [(116.2, 30.3), (117.5, 30.4), (118.6, 30.6), (119.6, 30.7), (120.3, 30.75), (122.5, 30.8)]
ZHENG_SONG_500 = [(114.75, 35.4), (114.7, 34.6), (114.6, 33.8)]
QI_S_500 = [(115.9, 36.2), (116.8, 36.0), (117.5, 36.05), (118.0, 35.6), (118.2, 34.9), (118.6, 34.3)]
LU_SONG_500 = [(116.0, 36.0), (116.3, 35.1), (116.9, 34.75), (117.45, 33.85)]
ZHOU_500 = [(111.9, 34.5), (112.2, 34.95), (112.95, 34.92), (113.05, 34.5), (112.6, 34.25), (111.9, 34.5)]
QI_S_400 = [(115.3, 36.3)] + QI_S_500[1:]

# the Three Kingdoms in 229, when Sun Quan became the third emperor (Shu had just taken Wudu and Yinping), and in 262, the
# year before Wei conquered Shu: the same borders, but until 238 the Gongsun family held Liaodong and the commanderies
# in Korea, Wei's vassals in name only. T is where the three met
GONGSUN = [(120.7, 38.5), (120.9, 40.2), (121.7, 40.7), (121.8, 41.4), (121.9, 43.0), (130.0, 43.5), (130.0, 37.0), (124.2, 37.0), (123.6, 38.5)]
T_262 = (110.0, 31.5)
WEI_SHU_262 = [T_262, (108.3, 32.4), (108.0, 33.6), (107.2, 33.8), (106.4, 34.0), (105.6, 33.9), (104.8, 34.0),
               (104.0, 33.7), (103.2, 33.2), (102.6, 32.0), (101.5, 31.0), (99.5, 30.5), (97.0, 30.0)]
WEI_WU_262 = [(122.5, 32.5), (120.5, 32.5), (119.3, 32.45), (118.6, 32.35), (118.0, 31.75), (117.3, 31.5), (116.6, 31.0),
              (116.0, 30.9), (115.3, 30.85), (114.6, 31.0), (113.8, 31.0), (113.0, 31.05), (112.4, 31.3), (111.7, 31.35),
              (110.9, 31.45), (110.3, 31.5), T_262]  # north of the Yangtze: Wu held Jianye, Ruxu and Jiangling
SHU_WU_262 = [T_262, (109.6, 31.0), (109.4, 30.0), (109.0, 29.0), (108.6, 27.5), (107.5, 25.5), (106.2, 24.2),
              (105.0, 23.3), (103.8, 22.7), (103.0, 21.0), (102.0, 20.0)]

NINGZHOU_N_320 = [(95.0, 28.6), (101.0, 28.7), (103.3, 28.7), (104.4, 27.6), (106.0, 27.8), (108.6, 27.5)]  # Ningzhou fell to the Cheng Han only in 334

# Liaodong, held by Goguryeo from 404 until 668
LIAODONG = [(121.0, 38.6), (121.8, 40.2), (122.3, 41.0), (122.8, 42.2), (123.8, 43.4), (125.5, 44.5), (129.5, 44.5), (129.5, 38.5)]

# the Sixteen Kingdoms around 320: the Eastern Jin, the two Zhaos, the Cheng Han in Shu, the Former Liang in Hexi,
# the Tuoba of Dai and the Murong in Liaoxi; the Cheng Han borders follow those of Shu Han in 262
EJIN_N_320 = [(120.6, 34.4), (119.2, 33.9), (118.0, 33.7), (116.8, 34.0), (115.8, 34.2), (114.8, 34.3), (113.8, 33.9), (112.9, 33.2),
              (112.0, 32.7), (111.0, 32.6), (110.3, 32.5), T_262]
ZHAOS_320 = [(110.9, 41.5), *along(YELLOW, (111.12, 40.24), (110.27, 34.64)), (111.3, 34.5), (111.8, 34.2),
             (112.3, 33.6), (112.7, 32.7)]  # Han Zhao in Guanzhong, Later Zhao east of the Yellow River
LIANG_E = [(105.5, 41.0), (104.8, 38.5), (104.4, 37.0), (104.2, 35.8), (103.6, 34.9), (102.5, 34.4), (100.5, 30.0)]  # Former Liang
DAI_S = [(110.3, 39.6), (111.5, 39.4), (112.6, 39.2), (113.6, 39.4), (114.5, 40.2), (115.0, 41.0), (115.3, 43.0)]  # Tuoba Dai
MURONG_W = [(118.6, 43.0), (119.2, 41.0), (119.7, 40.0), (120.2, 39.5)]
# around 360: the Former Yan in the east, the Former Qin in Guanzhong; the Eastern Jin has Shu (347) and Luoyang (356)
EJIN_N_360 = [(120.6, 34.4), (119.2, 33.9), (118.0, 33.7), (116.8, 33.9), (115.6, 33.6), (114.6, 33.4), (113.6, 33.4), (113.2, 34.0),
              (112.9, 34.9), (112.0, 34.9), (111.8, 34.3), (111.0, 33.8), (110.4, 33.5), (109.0, 33.6), (107.2, 33.8), (106.4, 34.0),
              (105.6, 33.9), (104.8, 34.0), (104.0, 33.7), (103.2, 33.2), (102.6, 32.0), (101.5, 31.0), (99.5, 30.5), (97.0, 30.0)]
QIN_YAN_360 = [*along(YELLOW, (111.12, 40.24), (110.27, 34.64)), (111.3, 34.6), (111.9, 34.0)]
# around 400, after the Former Qin broke up: the Northern Wei, the Later Yan in Liaoxi, the Southern Yan in Shandong,
# the Later Qin in Guanzhong and Henan, the Liang states in Hexi, the Eastern Jin to the Huai and the Qinling
JIN_N_400 = [(120.6, 35.0), (119.4, 34.9), (118.4, 34.7), (117.6, 34.6), (116.6, 34.4), (115.6, 34.0), (114.6, 33.8), (113.6, 33.6),
             (112.6, 33.3), (111.6, 33.1), (110.6, 33.2), (110.2, 33.5), (109.0, 33.7), (107.2, 33.8), (106.4, 34.0), (105.6, 33.9),
             (104.8, 34.0), (104.0, 33.7), (103.2, 33.2), (101.0, 32.8)]
YAN_S_400 = [(118.8, 38.2), (117.6, 37.4), (116.5, 36.7), (115.7, 35.9), (115.4, 35.0), (115.2, 33.6)]  # the Southern Yan
WEI_QIN_400 = [(113.4, 38.0), (113.8, 36.5), (114.2, 35.4), (114.8, 34.9), (115.6, 34.8)]
YAN_WEI_400 = [(118.2, 43.0), (118.4, 41.0), (119.0, 40.0), (119.6, 39.5)]  # the Later (then Northern) Yan in Liaoxi
WEI_W_400 = [(110.8, 43.0), *along(YELLOW, (111.12, 40.24), (110.27, 34.64)), (110.3, 34.0)]  # the Yellow River below the Ordos
LLIANG_400 = [(104.8, 41.0), (104.2, 38.5), (103.6, 37.3), (102.0, 37.4), (100.5, 37.8), (99.5, 38.5)]  # the Later Liang at Guzang
SLIANG_400 = [(100.6, 37.3), (102.6, 37.2), (103.2, 36.4), (102.6, 35.6), (100.8, 35.7), (100.4, 36.6), (100.6, 37.3)]
NL_WL = [(97.4, 42.0), (97.6, 39.5), (97.2, 37.0)]  # the Northern Liang at Zhangye, the Western Liang at Dunhuang
# 420: the Liu Song holds the land to the Yellow River and Luoyang; the Xia holds Guanzhong (418)
SONG_N_420 = [(118.8, 38.2), (117.6, 37.4), (116.5, 36.7), (115.4, 35.9), (114.6, 35.45), (113.5, 35.05), (112.6, 34.95), (111.6, 34.8),
              (110.6, 34.6), (110.3, 34.0), (110.0, 33.6), (109.0, 33.7), (107.2, 33.8), (106.4, 34.0), (105.6, 33.9), (104.8, 34.0),
              (104.0, 33.7), (103.2, 33.2), (101.0, 32.8)]
XIA_WEI_420 = [*along(YELLOW, (111.12, 40.24), (110.27, 34.64)), (110.7, 34.3)]
XIA_QIN_420 = [(104.0, 38.8), (105.5, 37.2), (106.5, 36.0), (107.5, 35.0), (107.8, 34.0)]  # the Xia and the Western Qin
# north Shaanxi, below the Ordos: the south of the 300 layer's Han Zhao polygon
HZ_S = [(105.5, 35.5), (110.6, 35.5), (110.5, 38.0), (105.5, 38.0)]
# its part east of the Yellow River, in south-west Shanxi around Pingyang
HZ_E = [(110.55, 35.4), (112.6, 35.4), (112.6, 39.2), (110.55, 39.2)]
# 439: the Liu Song still holds Shandong and the land north of the Huai, lost to the Northern Wei in 466-469
HUAIBEI_440 = [(114.0, 32.8), (114.3, 34.0), (114.8, 35.2), (115.8, 36.0), (116.8, 36.9), (117.8, 37.6), (118.8, 38.0), (123.0, 38.0),
               (123.0, 32.5)]
# 540: the Eastern and Western Wei, and the Liang to the Huai, Hanzhong and Shu
WEI_SPLIT_540 = [(110.6, 43.5), *along(YELLOW, (111.12, 40.24), (110.6, 36.0)), (111.0, 35.6), (110.9, 35.0), (111.4, 34.6), (112.0, 34.2),
                 (112.3, 33.5), (112.5, 32.8), (112.6, 32.1)]
LIANG_N_540 = [(120.6, 34.3), (119.0, 33.6), *along(HUAI, (118.4, 33.1), (113.72, 32.42)), (112.6, 32.4), (111.6, 32.6), (110.6, 33.0), (110.0, 33.5), (109.0, 33.7), (107.2, 33.8), (106.4, 34.0), (105.6, 33.9),
               (104.8, 34.0), (104.0, 33.7), (103.2, 33.2), (101.0, 32.8), (99.0, 33.0), (96.0, 33.5), (94.0, 34.0)]
# 560 and 580: the Chen south of the Yangtze, the Western Liang at Jiangling under the Zhou, the Northern Zhou with Shu
QI_ZHOU_560 = WEI_SPLIT_540[:-1] + [(113.2, 31.8), (113.9, 30.0)]
CHEN_N_560 = [(121.8, 31.75), (120.3, 31.95), *along(YANGTZE, (119.61, 32.2), (113.12, 29.46)), (112.4, 29.7),
              (111.6, 29.9), (110.8, 30.2), (110.0, 30.4), (109.4, 30.0), (109.0, 29.0), (108.6, 27.5), (107.5, 25.5),
              (106.2, 24.2), (105.0, 23.3), (103.8, 22.7), (103.0, 21.0), (102.0, 20.0)]
WLIANG_LOOP = [(111.5, 31.0), (112.7, 31.0), (112.9, 30.3), (112.2, 30.0), (111.5, 30.1), (111.5, 31.0)]
CHANGAN, YE, XIANGGUO, GUZANG, PINGCHENG, LONGCHENG = (108.94, 34.27), (114.62, 36.33), (114.5, 37.07), (102.64, 37.93), \
    (113.3, 40.09), (120.45, 41.57)

# the Former Qin and the Eastern Jin before the battle of the Fei River (383)
QIN_JIN_383 = [(120.6, 34.3), (119.0, 33.6), *along(HUAI, (118.4, 33.1), (114.6, 32.3)), (113.6, 31.9), (112.6, 31.65), (111.6, 31.6), (110.6, 31.2), (109.8, 30.6), (109.0, 29.5), (107.8, 28.3),
               (106.0, 27.6), (104.0, 27.3), (102.0, 26.5), (98.5, 26.0)]

# the Five Dynasties and Ten Kingdoms in 950: the Later Han, the Later Shu, the Southern Tang, Wuyue, Chu,
# the Southern Han and Jingnan
HAN_S_950 = [(121.0, 34.6), (119.9, 34.15), (119.0, 33.6), *along(HUAI, (118.5, 33.05), (115.5, 32.45)), (114.8, 32.15), (114.6, 31.5), (114.3, 30.95), (113.6, 30.75), (113.0, 30.55),
             (112.7, 30.7), (112.1, 30.85), (111.4, 31.2), (110.6, 31.5), (110.0, 31.9), (109.3, 32.5), (108.6, 33.4),
             (108.0, 33.8), (107.2, 34.2), (106.9, 34.4), (106.4, 34.75), (105.6, 34.95), (104.8, 35.0), (103.8, 34.8),
             (102.0, 34.5), (99.0, 34.0)]
SHU_E_950 = [(109.9, 32.4), (109.6, 31.3), (109.4, 29.8), (108.8, 29.0), (108.3, 28.0), (107.5, 27.3), (106.2, 27.4),
             (104.5, 27.0), (103.0, 26.5), (100.0, 27.0)]
CHU_W_950 = [(109.0, 29.6), (109.4, 28.0), (109.3, 27.0), (108.8, 26.0), (108.0, 24.5)]
SHAN_N_950 = [(103.0, 25.5), (104.0, 25.8), (105.3, 26.2), (106.5, 26.0), (107.6, 25.7), (108.5, 24.8), (109.5, 24.5), (110.5, 24.2), (111.4, 24.4), (112.2, 24.9),
              (113.2, 25.1), (114.0, 25.2), (114.6, 24.9), (115.3, 24.7), (116.2, 24.6), (116.9, 24.3), (117.4, 23.8),
              (117.9, 23.4)]
CHU_E_950 = [(113.9, 31.1), (113.8, 30.2), (113.6, 29.6), (113.9, 28.9), (114.0, 28.0), (113.9, 27.0), (114.0, 26.2),
             (114.3, 25.6), (114.5, 24.6)]
JINGNAN_950 = [(110.8, 30.95), (111.5, 30.95), (112.1, 30.75), (112.6, 30.6), (112.9, 30.3), (112.6, 29.85),
               (111.6, 29.9), (110.8, 30.3), (110.8, 30.95)]
WUYUE_950 = [(121.8, 31.7), (120.45, 31.55), (119.95, 31.2), (119.6, 30.6), (119.0, 30.0), (118.4, 29.2), (118.2, 28.3),
             (118.9, 27.4), (119.1, 26.7), (118.9, 26.0), (119.8, 25.3)]

# the other Five Dynasties years reuse the 950 lines, with these
JIN_910 = [(113.6, 41.6), (113.5, 40.2), (113.8, 39.3), (114.0, 38.6), (114.1, 37.5), (113.9, 36.6), (113.4, 35.9), (112.5, 35.8),
           (111.6, 36.0), *along(YELLOW, (110.4, 37.0), (111.12, 40.24)), (111.0, 40.8), (111.2, 41.6)]  # Li Cunxu's Hedong
YAN_910 = [(113.3, 40.0), (114.2, 39.9), (114.8, 39.5), (115.4, 39.2), (116.0, 38.8), (116.6, 38.6), (117.5, 38.4), (118.5, 38.3),
           (119.5, 38.3)]  # Liu Shouguang's Youzhou
QI_910 = [(108.5, 33.2), (108.3, 34.6), (108.0, 35.2), (107.8, 36.0), (107.3, 36.8), (106.5, 37.5), (105.0, 37.3), (103.5, 36.5),
          (101.0, 36.0)]  # Li Maozhen's Fengxiang
WUYUE_910 = [(121.8, 31.7), (120.45, 31.55), (119.95, 31.2), (119.6, 30.6), (119.0, 30.0), (118.4, 29.2), (118.2, 28.3),
             (118.9, 27.6), (119.6, 27.3), (120.6, 27.1)]  # before Wuyue took Fuzhou in 947
MIN_910 = [(118.5, 28.6), (117.6, 27.9), (117.0, 27.3), (116.4, 26.3), (116.3, 25.3), (116.8, 24.0)]  # Min, until 945
QINGYUAN = [(120.0, 25.6), (118.6, 25.6), (117.8, 25.4), (117.3, 25.0), (116.8, 24.1)]  # Quanzhou and Zhangzhou, 949-978
NHAN_958 = [(114.2, 41.0), (114.1, 39.6), (114.0, 38.6), (113.9, 37.6), (113.5, 36.9), (112.6, 36.6), (111.6, 36.7),
            *along(YELLOW, (110.9, 37.3), (111.12, 40.24)), (111.0, 41.0)]  # the Northern Han, 951-979
# the Later Zhou border after it took the land north of the Yangtze from the Southern Tang (958) and Qin, Feng, Cheng
# and Jie from the Later Shu (955)
ZHOU_S_958 = [(121.8, 31.75), (120.3, 31.95), *along(YANGTZE, (119.61, 32.2), (114.3, 30.55)), (113.6, 30.75), (113.0, 30.55), (112.7, 30.7),
              (112.1, 30.85), (111.4, 31.2), (110.6, 31.5), (110.0, 31.9), (109.3, 32.5), (108.6, 33.4), (108.0, 33.8),
              (107.4, 33.5), (106.6, 33.2), (105.8, 33.0), (105.0, 32.8), (104.3, 32.9), (103.5, 33.4), (102.0, 33.8), (99.0, 34.0)]
SHAN_N_958 = [(103.0, 25.5), (104.0, 25.8), (105.3, 26.2), (106.5, 26.0), (107.6, 25.7), (108.5, 24.8), (109.5, 25.95), (110.6, 25.9), (111.5, 25.5), (112.2, 25.2), (113.2, 25.1),
              (114.0, 25.2), (114.6, 24.9), (115.3, 24.7), (116.2, 24.6), (116.9, 24.3), (117.4, 23.8), (117.9, 23.4)]  # after 951
# the Sixteen Prefectures, ceded to the Khitans in 938; the 1000 layer already draws them as Liao
SIXTEEN = [(111.3, 39.0), (111.6, 40.6), (113.2, 41.2), (115.4, 41.1), (116.8, 40.9), (118.0, 40.4), (118.5, 39.6), (117.8, 38.8)]
# Balhae, destroyed by the Khitans in 926
BALHAE = [(122.5, 40.6), (123.3, 42.5), (124.5, 44.5), (126.0, 46.5), (129.0, 47.5), (133.0, 48.0), (135.5, 47.0), (135.0, 43.0),
          (130.7, 42.3), (128.0, 40.0), (127.3, 39.6), (126.0, 39.5), (124.5, 39.7), (123.5, 39.8)]
# the Hexi Corridor, held by the Ganzhou Uyghurs and the Guiyi circuit until the Tangut Xia took it (1028-1036)
HEXI = [(93.0, 36.5), (103.8, 36.5), (103.8, 42.5), (93.0, 42.5)]
# GUIZHOU: the strip between the Shu and Southern Han lines, given to the Shu side every year
GUIZHOU = (105.5, 26.8)
YANGZHOU, FUZHOU, QUANZHOU, CHANGSHA, GUANGZHOU, JIANGLING, TAIYUAN = (119.42, 32.39), (119.3, 26.08), (118.68, 24.87), \
    (112.98, 28.2), (113.26, 23.13), (112.2, 30.35), (112.55, 37.87)

# the Song and the Jin after the peace of Shaoxing (1142): the Huai, then west along the Qinling to the Dasan Pass
SHAOXING = [(121.0, 34.6), (119.9, 34.15), (119.0, 33.6), *along(HUAI, (118.5, 33.05), (113.72, 32.42)), (113.4, 32.45), (112.6, 32.35), (111.8, 32.65), (111.0, 33.0),
            (110.3, 33.2), (109.5, 33.5), (108.5, 33.8), (107.5, 34.05), (106.95, 34.3), (106.3, 34.35), (105.6, 34.4),
            (104.9, 34.5), (104.2, 34.55), (103.5, 34.5), (102.0, 34.3), (99.0, 34.0)]

# the Song and the Mongols in 1234, after the fall of the Jin: the Song took over Tang, Deng, Shouzhou, Sizhou, Pizhou and Haizhou,
# and the south-east of Chen and Cai was to be theirs; Xuzhou fell to the Mongols early that year; roughly drawn. West of the Funiu mountains the line is that of 1142.
LINE_1234 = [(121.0, 34.8), (119.0, 34.65), (118.0, 34.45), (117.6, 34.1), (116.6, 33.8), (116.0, 33.4), (115.2, 33.15), (114.5, 33.2), (113.6, 33.1), (112.8, 33.2),
             (112.0, 33.2), (111.3, 33.3), (110.3, 33.2), (109.5, 33.5), (108.5, 33.8), (107.5, 34.05), (106.95, 34.3), (106.3, 34.35), (105.6, 34.4), (104.9, 34.5), (104.2, 34.55), (103.5, 34.5),
             (102.0, 34.3), (99.0, 34.0)]

LUOYANG, CHENGDU, JIANKANG, KAIFENG, HANGZHOU = (112.45, 34.62), (104.07, 30.67), (118.8, 32.05), (114.3, 34.8), (120.16, 30.25)

# CUT: (years, NAME or None for unrecorded land, area, new NAME or None): the part of NAME inside the area goes to new NAME;
# the area is a ring of points or the NAME of another polity, whose outline in that snapshot is used
CUT = [
    *[((-1750, -1500, -1250), n, SHU, "Ancient Shu") for n in ("Tibetans", "Sinic")],
    *[((-1000, -800, -700, -650, -600, -500, -453, -350), n, SHU, "Ba and Shu")
      for n in ("Tibetans", "Sinic", None, "Austro-Asiatic rice cultures", "Proto-Thai cultures")],
    # the 400 layer's Jin overlaps its Sixteen Kingdoms across the north; there the north wins
    ((400,), "Jin", "Sixteen Kingdoms", "Sixteen Kingdoms"),
    ((420,), "Liu Song", "Sixteen Kingdoms", "Sixteen Kingdoms"),
    ((229,), "Cao Wei", GONGSUN, "Gongsun (Liaodong)"),
    ((229, 262), "Southern Xiongnu", WORLD, "Xianbei"),  # the 200 layer's Southern Xiongnu, north of the Hexi Corridor
    *[((669, 700, 742), n, WESTERN_REGIONS, "Tang Empire") for n in ("Tibetan Empire", "Karluks", "Göktürks", "Uyghurs", None)],
    ((669, 700, 742), "Göktürks", QAIDAM, "Tibetan Empire"),
    ((910,), "Khitans", SIXTEEN, "Later Liang"),
    ((926,), "Liao", SIXTEEN, "Later Tang"),
    *[((910,), n, BALHAE, "Balhae") for n in ("Khitans", "Silla", None)],
    ((910, 926, 938, 950, 958, 970, 1000), "Dingnan", HEXI, "Ganzhou Uyghurs"),
    ((420,), "Sixteen Kingdoms", LIAODONG, "Koguryo"),
    ((439, 500), "Toba Wei", LIAODONG, "Koguryo"),
    ((540,), "Eastern Wei", LIAODONG, "Koguryo"),
    ((560,), "Northern Qi", LIAODONG, "Koguryo"),
    ((580,), "Northern Zhou", LIAODONG, "Koguryo"),
    ((589,), "Sui Empire", LIAODONG, "Koguryo"),
    ((439,), "Toba Wei", HUAIBEI_440, "Liu Song"),
    ((500,), "Southern Qi", HUAIBEI_440, "Toba Wei"),  # the 500 layer still gives the south Shandong, lost in 466-469
    ((320,), "Dai", HZ_S, "Han Zhao"),
    ((320,), "Dai", HZ_E, "Later Zhao"),
    ((360,), "Dai", HZ_S, "Former Qin"),
    ((360,), "Dai", HZ_E, "Former Yan"),
    ((1142,), "Mongols", MANCHURIA, "Jurchen Jin"),
    ((1234,), "Mongol Empire", KOREA, "Goryeo"),
    ((1279, 1330), "Great Khanate", KOREA, "Goryeo"),  # a Yuan vassal; the 1279 layer draws it inside the Yuan
    ((1400,), "Northern Yuan", KOREA, "Korea"),
    ((1400,), "Northern Yuan", MANCHURIA, "Jurchens"),
    ((1500,), "Moghulistan", MONGOLIA, "Northern Yuan"),  # the 1500 layer gives Mongolia to the Chagatai khanate
    ((1500,), "Moghulistan", MANCHURIA, "Jurchens"),
    ((1600,), "Oirat Confederation", MONGOLIA, "Northern Yuan"),
    ((1600,), "Oirat Confederation", WESTERN_REGIONS, "Yarkent Khanate"),
    ((1600,), "Oirat Confederation", MANCHURIA, "Jurchens"),
    ((1600,), "Ming Chinese Empire", MANCHURIA, "Jurchens"),  # the 1600 layer stretches the Ming over the Jurchens
    ((1650, 1676), "Dzungar Khanate", MONGOLIA, "Khalkha"),
    ((1650, 1676), "Dzungar Khanate", WESTERN_REGIONS, "Yarkent Khanate"),
    ((1650, 1676), "Dzungar Khanate", MANCHURIA, "Qing Empire"),
]
# SPLIT: (years, NAME, border lines, {NAME: [seed points]}): NAME is cut along the lines; each piece goes to the name
# whose seed it holds, a piece without a seed (an island) to the piece nearest to it
SPLIT = [
    ((-1750,), "Sinic", [XIA_1750, PROTO_SHANG_1750, DONGYI_1750, XIAJIADIAN_1750, QIJIA_1750],
     {"Xia (Erlitou)": [(112.69, 34.69)], "Proto-Shang": [(114.6, 36.8)], "Dongyi": [(118.6, 36.2)],
      "Lower Xiajiadian culture": [(118.9, 41.8)], "Qijia culture": [(104.8, 35.8)], "Sinic": SINIC_SEEDS}),
    ((-1500,), "Sinic", [SHANG_1500, DONGYI_1500, XIAJIADIAN_1750],
     {"Shang": [(113.67, 34.76)], "Dongyi": [(119.5, 36.4)], "Lower Xiajiadian culture": [(118.9, 41.8)],
      "Sinic": SINIC_SEEDS}),
    ((-1250,), "Sinic", [SHANG_1250, ZHOU_1250, GUIFANG_1250, QIANG_1250, DONGYI_1250],
     {"Shang": [(114.31, 36.12)], "Zhou (pre-dynastic)": [(107.9, 35.0)], "Guifang": [(110.6, 38.2)], "Qiang": [(105.0, 35.6)],
      "Dongyi": [(120.0, 36.5)], "Sinic": SINIC_SEEDS}),
    ((-1000,), "Zhou states", [WZHOU_1000, QI_700, LU_700, WEY_700, SONG_700, YAN_700, JIN_1000, CHU_1000, BASHU],
     {"Western Zhou": [(108.9, 34.3), LUOYANG], "Qi": [(118.35, 36.85)], "Lu": [(117.0, 35.6)], "Wey": [(114.6, 35.7)],
      "Song": [(115.65, 34.4)], "Yan": [(116.4, 39.9)], "Jin (Spring and Autumn)": [(111.7, 35.8)], "Chu": [(111.6, 32.2)],
      "Ba and Shu": [(106.55, 29.56)], "Zhou states": OTHERS}),
    ((-800,), "Zhou states", [WZHOU_1000, QI_700, LU_700, WEY_700, SONG_700, YAN_700, JIN_700, CHU_700, QIN_800, BASHU],
     {"Western Zhou": [(108.9, 34.3), LUOYANG], "Qi": [(118.35, 36.85)], "Lu": [(117.0, 35.6)], "Wey": [(114.6, 35.7)],
      "Song": [(115.65, 34.4)], "Yan": [(116.4, 39.9)], "Jin (Spring and Autumn)": [(111.4, 35.65)], "Chu": [(112.2, 31.0)],
      "Qin": [(106.2, 34.7)], "Ba and Shu": [(106.55, 29.56)], "Zhou states": OTHERS}),
    ((-500,), "Zhou states", [QIN_500, BA_500, YAN_500, JIN_S_500, JIN_QI_500, CHU_500, WU_N_500, WU_YUE_500,
                              ZHENG_SONG_500, QI_S_500, LU_SONG_500, ZHOU_500],
     {"Qin": [(107.4, 34.5)], "Ba and Shu": [(106.55, 29.56)], "Jin (Spring and Autumn)": [(111.3, 35.6), (114.5, 36.6)],
      "Qi": [(118.35, 36.85)], "Lu": [(117.0, 35.6)], "Song": [(115.65, 34.4)], "Zheng": [(113.7, 34.4)],
      "Eastern Zhou": [LUOYANG], "Chu": [(112.2, 30.4)], "Wu": [(120.6, 31.3)], "Yue": [(120.58, 30.0)],
      "Yan": [(116.4, 39.9)]}),
    ((-700,), "Zhou states", [ZHOU_700, ZHENG_700, WEY_700, SONG_700, LU_700, QI_700, JIN_700, QIN_700, CHU_700, YAN_700, BASHU],
     {"Eastern Zhou": [LUOYANG], "Zheng": [(113.7, 34.4)], "Wey": [(114.6, 35.7)], "Song": [(115.65, 34.4)], "Lu": [(117.0, 35.6)],
      "Qi": [(118.35, 36.85)], "Jin (Spring and Autumn)": [(111.4, 35.65)], "Qin": [(107.6, 34.4)], "Chu": [(112.2, 31.0)],
      "Yan": [(116.4, 39.9)], "Ba and Shu": [(106.55, 29.56)], "Zhou states": OTHERS}),
    ((-1000, -800, -700), "Wu", [WU_YUE_500], {"Wu": [(120.6, 31.3)], "Yue": [(120.58, 30.0)]}),
    ((-650,), "Zhou states", [ZHOU_700, ZHENG_700, WEY_650, SONG_700, LU_700, QI_650, JIN_650, QIN_650, CHU_650, YAN_700, WU_650,
                              YUE_650, BASHU],
     {"Eastern Zhou": [LUOYANG], "Zheng": [(113.7, 34.4)], "Wey": [(114.8, 35.4)], "Song": [(115.65, 34.4)], "Lu": [(117.0, 35.6)],
      "Qi": [(118.35, 36.85)], "Jin (Spring and Autumn)": [(111.4, 35.65)], "Qin": [(107.4, 34.5)], "Chu": [(112.2, 31.0)],
      "Yan": [(116.4, 39.9)], "Wu": [(120.6, 31.3)], "Yue": [(120.58, 30.0)], "Ba and Shu": [(106.55, 29.56)], "Zhou states": OTHERS}),
    ((-600,), "Zhou states", [ZHOU_600, ZHENG_700, WEY_600, SONG_700, LU_700, QI_650, JIN_600, QIN_600, CHU_600, YAN_700, WU_650,
                              YUE_650, BASHU],
     {"Eastern Zhou": [LUOYANG], "Zheng": [(113.7, 34.4)], "Wey": [(115.1, 35.7)], "Song": [(115.65, 34.4)], "Lu": [(117.0, 35.6)],
      "Qi": [(118.35, 36.85)], "Jin (Spring and Autumn)": [(111.4, 35.65), (113.0, 37.0)], "Qin": [(107.4, 34.5)],
      "Chu": [(112.2, 31.0)], "Yan": [(116.4, 39.9)], "Wu": [(120.6, 31.3)], "Yue": [(120.58, 30.0)], "Ba and Shu": [(106.55, 29.56)],
      "Zhou states": OTHERS_600}),
    ((-350,), "Zhou states", [QIN_500, BA_500, YAN_500, ZHONGSHAN_300, ZHAO_400, HAN_W_300, HAN_E_300, WEI_QI_300,
                              SONG_QI_300, WEI_SONG_300, CHU_300, YUE_400, QI_S_400, ZHENG_400, ZHOU_300],
     {"Qin": [(107.4, 34.5)], "Ba and Shu": [(106.55, 29.56)], "Wei": [(111.2, 35.1), (114.35, 34.8)],
      "Zhao": [(112.55, 37.85), (114.5, 36.6)], "Han (Warring States)": [(113.1, 36.2), (113.7, 34.4)],
      "Qi": [(118.35, 36.85)], "Lu": [(117.0, 35.6)], "Song": [(115.65, 34.4)], "Chu": [(112.2, 30.4)],
      "Yue": [(120.58, 30.0)], "Yan": [(116.4, 39.9)], "Zhongshan": [(114.4, 38.3)], "Eastern Zhou": [LUOYANG]}),
    ((-260,), "Zhou states", [QIN_E_260, YAN_300, ZHAO_260, HAN_260, CHU_260, WEI_QI_260, ZHOU_300],
     {"Qin": [(111.2, 35.1), (112.5, 33.0), (112.2, 30.4), (109.6, 36.0)], "Zhao": [(114.5, 36.6), (112.55, 37.85), (113.1, 36.2)],
      "Yan": [(116.4, 39.9), (123.2, 41.3)], "Qi": [(118.35, 36.85)], "Wei": [(114.35, 34.8)], "Han (Warring States)": [(113.7, 34.4)],
      "Chu": [(114.9, 33.7), (117.0, 31.0), (113.0, 28.2)], "Eastern Zhou": [LUOYANG]}),
    ((-453,), "Zhou states", [QIN_500, BA_500, YAN_500, ZHONGSHAN_300, ZHAO_400, HAN_W_300, HAN_E_300, WEI_QI_300,
                              SONG_QI_300, WEI_SONG_300, CHU_300, YUE_400, QI_S_400, ZHENG_400, ZHENG_W_453, ZHOU_300],
     {"Qin": [(107.4, 34.5)], "Ba and Shu": [(106.55, 29.56)], "Wei": [(111.2, 35.1), (114.35, 34.8)],
      "Zhao": [(112.55, 37.85), (114.5, 36.6)], "Han (Warring States)": [(113.1, 36.2), (111.9, 34.3)], "Zheng": [(113.7, 34.4)],
      "Qi": [(118.35, 36.85)], "Lu": [(117.0, 35.6)], "Song": [(115.65, 34.4)], "Chu": [(112.2, 30.4)],
      "Yue": [(120.58, 30.0)], "Yan": [(116.4, 39.9)], "Zhongshan": [(114.4, 38.3)], "Eastern Zhou": [LUOYANG]}),
    ((-300,), "Zhou states", [QIN_E_300, YAN_300, ZHONGSHAN_300, ZHAO_300, HAN_W_300, HAN_E_300, WEI_QI_300, SONG_QI_300,
                              WEI_SONG_300, CHU_300, ZHOU_300],
     {"Qin": [(109.6, 36.0), (108.5, 33.0), (107.5, 30.0)], "Yan": [(116.4, 39.9), (123.2, 41.3)], "Zhongshan": [(114.4, 38.3)],
      "Zhao": [(114.5, 36.6), (112.55, 37.85), (113.3, 40.1)], "Wei": [(114.35, 34.8), (111.2, 35.1)],
      "Han (Warring States)": [(113.7, 34.4), (113.1, 36.2)], "Song": [(115.65, 34.4)], "Qi": [(118.35, 36.85)],
      "Chu": [(112.2, 30.4)], "Eastern Zhou": [LUOYANG]}),
    ((229, 262), "Cao Wei", [WEI_SHU_262, WEI_WU_262, SHU_WU_262],
     {"Cao Wei": [LUOYANG], "Shu Han": [CHENGDU], "Eastern Wu": [JIANKANG, (113.26, 23.13)]}),
    ((320,), "Jin", [EJIN_N_320, WEI_SHU_262, SHU_WU_262, NINGZHOU_N_320, ZHAOS_320, LIANG_E, DAI_S, MURONG_W],
     {"Jin": [JIANKANG, (102.7, 25.0)], "Han Zhao": [CHANGAN], "Later Zhao": [XIANGGUO], "Cheng Han": [CHENGDU],
      "Former Liang (Zhang)": [GUZANG], "Dai": [PINGCHENG], "Murong": [(121.5, 41.5)]}),
    ((360,), "Jin", [EJIN_N_360, QIN_YAN_360, LIANG_E, DAI_S],
     {"Jin": [JIANKANG, CHENGDU, LUOYANG], "Former Qin": [CHANGAN], "Former Yan": [YE], "Former Liang (Zhang)": [GUZANG],
      "Dai": [PINGCHENG]}),
    ((400,), "Jin", [JIN_N_400, YAN_S_400, WEI_QIN_400],
     {"Jin": [JIANKANG, CHENGDU], "Later Qin": [CHANGAN, LUOYANG, (105.7, 34.58)], "Southern Yan": [(118.47, 36.69)],
      "Toba Wei": [YE]}),
    ((400,), "Sixteen Kingdoms", [YAN_WEI_400, WEI_W_400, LLIANG_400, SLIANG_400],
     {"Toba Wei": [PINGCHENG, (112.55, 37.87)], "Later Yan": [LONGCHENG, (123.2, 41.27)], "Later Qin": [(108.5, 37.5), (103.83, 36.06)],
      "Later Liang (Lü)": [GUZANG], "Southern Liang (Tufa)": [(102.4, 36.5)]}),
    ((400, 420), "Northern Liang", [NL_WL], {"Northern Liang": [(100.45, 38.93)], "Western Liang (Li)": [(95.8, 40.5)]}),
    ((420,), "Liu Song", [SONG_N_420, XIA_WEI_420],
     {"Liu Song": [JIANKANG, LUOYANG, (118.47, 36.69)], "Xia (Helian)": [CHANGAN], "Toba Wei": [YE]}),
    ((420,), "Sixteen Kingdoms", [YAN_WEI_400, WEI_W_400, LLIANG_400, XIA_QIN_420],
     {"Toba Wei": [PINGCHENG, (112.55, 37.87)], "Northern Yan": [LONGCHENG], "Xia (Helian)": [(108.5, 37.5)],
      "Northern Liang": [GUZANG], "Western Qin": [(103.83, 36.06), (101.78, 36.62)]}),
    ((540,), "Eastern Wei", [WEI_SPLIT_540, LIANG_N_540],
     {"Eastern Wei": [YE], "Western Wei": [CHANGAN], "Liang (Xiao)": [JIANKANG, CHENGDU]}),
    ((560,), "Northern Qi", [QI_ZHOU_560, CHEN_N_560, WLIANG_LOOP],
     {"Northern Qi": [YE, (116.78, 32.58)], "Northern Zhou": [CHANGAN, CHENGDU, (112.12, 32.01)],
      "Western Liang (Xiao)": [JIANGLING], "Chen": [JIANKANG, CHANGSHA]}),
    ((580,), "Northern Zhou", [CHEN_N_560, WLIANG_LOOP],
     {"Northern Zhou": [CHANGAN, YE, CHENGDU], "Western Liang (Xiao)": [JIANGLING], "Chen": [JIANKANG, CHANGSHA]}),
    ((383,), "Jin", [QIN_JIN_383], {"Former Qin": [(112.1, 32.05), CHENGDU, (117.2, 34.25)], "Jin": [JIANKANG]}),
    ((910,), "Later Liang", [HAN_S_950, SHU_E_950, CHU_W_950, SHAN_N_950, CHU_E_950, JINGNAN_950, WUYUE_910, MIN_910, JIN_910,
                             YAN_910, QI_910],
     {"Later Liang": [KAIFENG], "Jin (Hedong)": [TAIYUAN], "Yan (Youzhou)": [(116.4, 39.9)], "Qi (Fengxiang)": [(107.4, 34.5)],
      "Former Shu": [CHENGDU, GUIZHOU], "Wu (Yang)": [YANGZHOU], "Wuyue": [HANGZHOU], "Min": [FUZHOU], "Ma Chu": [CHANGSHA],
      "Southern Han": [GUANGZHOU], "Jingnan": [JIANGLING]}),
    ((926,), "Later Tang", [HAN_S_950, SHU_E_950, CHU_W_950, SHAN_N_950, CHU_E_950, JINGNAN_950, WUYUE_910, MIN_910],
     {"Later Tang": [KAIFENG, CHENGDU, GUIZHOU], "Wu (Yang)": [YANGZHOU], "Wuyue": [HANGZHOU], "Min": [FUZHOU], "Ma Chu": [CHANGSHA],
      "Southern Han": [GUANGZHOU], "Jingnan": [JIANGLING]}),
    ((938,), "Later Jin", [HAN_S_950, SHU_E_950, CHU_W_950, SHAN_N_950, CHU_E_950, JINGNAN_950, WUYUE_910, MIN_910],
     {"Later Jin": [KAIFENG], "Later Shu": [CHENGDU, GUIZHOU], "Southern Tang": [JIANKANG], "Wuyue": [HANGZHOU], "Min": [FUZHOU],
      "Ma Chu": [CHANGSHA], "Southern Han": [GUANGZHOU], "Jingnan": [JIANGLING]}),
    ((950,), "Later Han", [HAN_S_950, SHU_E_950, CHU_W_950, SHAN_N_950, CHU_E_950, JINGNAN_950, WUYUE_950, QINGYUAN],
     {"Later Han": [KAIFENG], "Later Shu": [CHENGDU, GUIZHOU], "Southern Tang": [JIANKANG], "Wuyue": [HANGZHOU], "Qingyuan": [QUANZHOU],
      "Ma Chu": [CHANGSHA], "Southern Han": [GUANGZHOU], "Jingnan": [JIANGLING]}),
    ((958,), "Later Zhou", [ZHOU_S_958, SHU_E_950, CHU_W_950, SHAN_N_958, CHU_E_950, JINGNAN_950, WUYUE_950, QINGYUAN, NHAN_958],
     {"Later Zhou": [KAIFENG], "Northern Han": [TAIYUAN], "Later Shu": [CHENGDU, GUIZHOU], "Southern Tang": [JIANKANG],
      "Wuyue": [HANGZHOU], "Qingyuan": [QUANZHOU], "Wuping": [CHANGSHA], "Southern Han": [GUANGZHOU], "Jingnan": [JIANGLING]}),
    ((970,), "Song Empire", [ZHOU_S_958, CHU_E_950, SHAN_N_958, WUYUE_950, QINGYUAN, NHAN_958],
     {"Song Empire": [KAIFENG, CHENGDU, CHANGSHA, JIANGLING, GUIZHOU], "Northern Han": [TAIYUAN], "Southern Tang": [JIANKANG],
      "Wuyue": [HANGZHOU], "Qingyuan": [QUANZHOU], "Southern Han": [GUANGZHOU]}),
    ((1142,), "Song Empire", [SHAOXING], {"Jurchen Jin": [KAIFENG], "Song Empire": [HANGZHOU]}),
    ((1234,), "Song Empire", [LINE_1234], {"Mongol Empire": [KAIFENG], "Song Empire": [HANGZHOU]}),
]

# ASSIGN: (years, area, NAME or None, keep): all land inside the area (a ring of points) goes to NAME, or becomes unrecorded
# land for None, whoever held it, except the polities named in keep. Applied after CUT and SPLIT, in order.
ASSIGN = []

# ---------------------------------------------------------------------------------------------------------------------
# Corrections from the map audit of November 2026: polities the source puts in the wrong place, under a name they did
# not yet bear or beyond their real extent, and polities it leaves out. Areas are rough outlines, or boxes where the edge
# runs through steppe, desert or sea.
rect = lambda w, s, e, n: [(w, s), (e, s), (e, n), (w, n)]

LINEAGE_NAMES["vietnam"] += ["Vạn Xuân", "Ngô dynasty", "Đại Cồ Việt", "Đại Ngu"]  # also their identity group
IDENTITY_GROUPS["nanzhao"].append("Six Zhaos")
PEOPLES |= {"Northern Hu peoples", "Rong and Di", "Sushen", "Tarim basin cultures", "Western Regions oasis states", "Dingling",
            "Wuhuan", "Samhan", "Tatar tribes", "Andronovo culture", "Mon-Khmer", "Qiang", "Kurykans"}
VARIANTS["Southern Tang"] = [(lambda y: y == 938, "qi")]  # the state was called Qi until 939
RENAMES.update({
    "Xiongnu": [(lambda y: y in (-453, -350), "Northern Hu peoples")],  # the Xiongnu are attested from the 3rd century BC
    "Proto-Thai cultures": [(lambda y: y in (-453, -350), "Rong and Di")],  # the 400 layer puts them in north China
    "Donghu tribes": [(lambda y: y in (-453, -350), "Sushen")],  # the 400 layer puts the Donghu on the Amur
    "Achaemenid Empire": [(lambda y: y < -550, "Median Empire")],
    "Karasuk culture": [(lambda y: y < -1500, "Andronovo culture")],
    "Turcik tribes": [(lambda y: y < 500, "Dingling")],
    "Mauryan Empire": [(lambda y: y > -185, "Shunga Empire")],
    "Kushan Empire": [(lambda y: y < 30, "Yuezhi")],  # the Da Yuezhi in Bactria before the Kushans
    "Gupta Empire": [(lambda y: y < 320, "Hindu kingdoms")],
    "Silia": [(lambda y: y == -1, "Samhan"), (always, "Silla")],
    "Silla": [(lambda y: y == -1, "Samhan")],  # Silla was then a statelet around Gyeongju
    "Palas": [(lambda y: y < 750, "Hindu kingdoms")],  # the 700 layer has them half a century early
    "Uyghurs": [(lambda y: y in (669, 700, 742), "Tibetan Empire"),  # the 700 layer's "Uyghurs" sit in the Qaidam
                (lambda y: y in (851, 900), "Tatar tribes")],  # the khaganate fell in 840
    "Rajput Clans and Small States": [(lambda y: y in (763, 800, 819, 851), "Mon-Khmer")],  # the 800 layer's label for mainland South-East Asia
    "Annam": [(lambda y: y < 939, "Tĩnh Hải"), (lambda y: y < 968, "Ngô dynasty"), (lambda y: y < 1054, "Đại Cồ Việt"),
              (lambda y: y == 1400, "Đại Ngu"), (lambda y: y < 1804, "Đại Việt")],
    "Đại Việt": [(lambda y: y == 1400, "Đại Ngu")],  # the Hồ dynasty's name, 1400–1407
    "Pyu state": [(lambda y: y >= 1000, "Pagan")],  # the Pyu city-states were gone by then
    "Bagan": [(always, "Pagan")],
    "Kingdom of Pagan": [(always, "Pagan")],
    **{n: [(lambda y: y == 1234, "Khmer Empire")] for n in ("Sukhothai", "Luva")},  # Sukhothai broke away in 1238
    "Kingdom of Sukhotai": [(lambda y: y < 1238, "Mon-Khmer")],  # founded 1238
    "Bundelkhand": [(lambda y: y == 1800, "East India Company")],  # the 1800 layer's polygon is mostly Bengal and Bihar
})
OVERLORD_FIXES.update({
    "Protectorate of the Western Regions": [(always, "Han")],
    "Gongsun (Liaodong)": [(lambda y: y == 229, "Cao Wei")],
    # the protectorates and jimi ("loose rein") commands of the Tang: local chiefs under Tang titles and garrisons
    **{n: [(lambda y: y == 669, "Tang Empire")] for n in ("Anbei Protectorate", "Chanyu Protectorate", "Kunling and Mengchi Protectorates",
                                                         "Andong Protectorate", "Ungjin Commandery", "Songmo and Raole Commanderies", "Six Zhaos")},
    "Cuan clan": [(lambda y: y in (669, 700, 742), "Tang Empire")],  # held Tang prefectures by inheritance until 748
    "Goryeo": [(lambda y: y in (1279, 1330), "Great Khanate")],  # a Yuan vassal from 1270
    "Kingdom of Qocho": [(lambda y: y == 1142, "Kara Khitai Khaganate"), (lambda y: y == 1234, "Mongol Empire")],  # it submitted in 1209
    "Chagatai Khanate": [(lambda y: y == 1279, "")],  # Kaidu's ally, at war with Kublai
    "Khoshut Khanate": [(lambda y: y == 1715, "Qing Empire")],
})

# the Tarim basin (without the Hexi end of WESTERN_REGIONS)
TARIM = [(73.5, 39.0), (75.0, 40.6), (78.0, 41.8), (80.5, 42.2), (83.0, 42.8), (86.0, 43.2), (89.0, 43.6), (91.5, 43.2), (92.0, 41.5),
         (91.0, 39.5), (89.0, 38.5), (86.0, 37.0), (82.0, 36.0), (79.0, 36.0), (76.5, 36.6), (75.0, 37.2), (73.8, 38.2)]
HEXI_CORRIDOR = [(92.8, 39.6), (93.5, 41.0), (96.5, 41.2), (99.0, 40.6), (101.5, 39.7), (103.8, 38.6), (104.2, 37.0), (103.0, 36.4),
                 (101.5, 37.0), (100.0, 38.0), (98.0, 38.9), (95.5, 39.4)]
ORDOS = [(105.8, 37.6), (106.0, 41.6), (110.9, 41.6), (110.9, 40.3), (110.6, 39.0), (110.4, 37.8), (108.6, 37.3), (107.0, 37.3)]
LINGNAN = [(104.6, 22.9), (105.2, 24.4), (107.6, 25.2), (110.0, 25.8), (112.6, 25.5), (114.6, 25.0), (116.2, 24.8), (117.2, 24.0),
           (117.3, 23.4), (116.6, 22.6), (114.0, 22.0), (111.0, 21.0), (109.6, 21.4), (108.0, 21.5), (106.6, 21.9)]
HAINAN_ISLAND = [(108.4, 18.0), (108.4, 20.3), (110.3, 20.3), (111.2, 19.5), (110.0, 18.0)]
DONGHU = [(116.0, 41.2), (116.2, 43.6), (118.2, 45.6), (121.5, 45.9), (123.6, 44.4), (123.4, 42.4), (121.5, 41.2), (118.8, 40.9)]
GOJOSEON = [(123.6, 40.4), (124.6, 41.6), (126.2, 41.6), (127.6, 40.4), (127.4, 38.6), (126.4, 38.0), (125.0, 38.2), (124.0, 39.2)]
DIAN = [(102.0, 24.0), (101.9, 25.5), (102.7, 26.0), (103.6, 25.6), (103.6, 24.3), (102.8, 23.8)]
YELANG = [(104.2, 25.0), (104.4, 26.8), (105.4, 27.8), (106.8, 27.6), (107.6, 26.6), (107.2, 25.2), (105.8, 24.8)]
AU_LAC = [(104.6, 20.0), (104.7, 21.6), (105.8, 22.5), (107.0, 22.0), (107.4, 21.5), (106.6, 20.3), (106.0, 19.8)]
BUYEO = [(124.0, 43.0), (124.2, 45.6), (125.6, 46.6), (127.6, 46.4), (128.6, 45.0), (127.8, 43.3), (126.0, 42.8)]
XIANBEI = [(98.0, 41.5), (98.0, 49.5), (110.0, 50.5), (120.0, 50.5), (125.0, 48.5), (124.5, 44.5), (122.0, 42.6), (118.0, 41.8),
           (114.0, 41.7), (111.5, 41.4), (107.5, 41.6), (104.0, 42.0), (101.0, 42.0)]
NORTH_FRONTIER_262 = [(105.8, 37.6), (105.9, 41.9), (114.2, 42.2), (114.3, 40.7), (113.0, 39.8), (111.6, 39.3), (110.8, 38.4), (110.2, 37.5),
                      (108.5, 37.1), (107.0, 37.2)]  # the Hetao and Ordos, given up by Cao Cao in 215
HWANGHAE = [(125.3, 37.6), (125.3, 38.9), (126.5, 39.2), (127.6, 38.8), (127.6, 37.7), (126.6, 37.6)]  # southern Lelang, Daifang
SAMHAN = [(125.8, 34.0), (126.0, 37.0), (126.6, 37.6), (127.6, 37.7), (128.6, 37.9), (129.6, 37.0), (129.8, 35.0), (128.5, 34.4)]
# Korea in the Three Kingdoms period: Goguryeo's southern edge before 475, from 475 to 551, and after Silla took the Han basin
KOG_S_439 = [(124.0, 37.6), (124.0, 39.6), (129.8, 39.6), (129.8, 37.3), (128.5, 37.4), (127.2, 37.8), (126.4, 37.9), (125.5, 37.7)]
KOG_S_500 = [(124.0, 37.0), (124.0, 39.6), (129.8, 39.6), (129.8, 36.9), (128.6, 36.8), (127.6, 37.0), (126.7, 37.1), (125.8, 36.9)]
KOG_S_560 = [(124.0, 37.7), (124.0, 39.6), (128.0, 39.6), (128.2, 38.6), (127.4, 38.2), (126.6, 37.9), (125.6, 37.7)]
SILLA_439 = [(127.4, 34.6), (127.9, 35.6), (127.8, 36.6), (128.4, 37.0), (129.8, 37.3), (129.8, 35.0), (129.0, 34.6)]
SILLA_560 = [(127.4, 34.6), (127.9, 35.6), (127.3, 36.3), (126.7, 36.9), (126.3, 37.3), (126.6, 37.9), (127.4, 38.2), (128.2, 38.6),
             (128.0, 39.6), (129.8, 39.6), (129.8, 35.0), (129.0, 34.6)]
PAEKCHE_439 = [(125.8, 34.2), (126.0, 36.7), (126.4, 37.6), (127.3, 37.8), (127.8, 37.0), (127.9, 35.6), (127.4, 34.6), (126.6, 34.2)]
PAEKCHE_500 = [(125.8, 34.2), (126.0, 36.7), (126.7, 37.1), (127.6, 37.0), (127.9, 35.6), (127.4, 34.6), (126.6, 34.2)]
PAEKCHE_560 = [(125.8, 34.2), (126.0, 36.6), (126.6, 36.9), (127.3, 36.3), (127.9, 35.6), (127.4, 34.6), (126.6, 34.2)]
GAYA = [(127.8, 34.8), (127.7, 35.6), (128.4, 35.9), (128.9, 35.3), (128.8, 34.9), (128.3, 34.7)]
TUYUHUN = [(94.0, 35.2), (94.5, 37.9), (97.0, 38.6), (99.5, 38.0), (100.6, 37.2), (100.8, 36.0), (101.5, 34.8), (101.0, 33.6), (98.5, 33.3),
           (96.0, 33.9)]
GAOCHANG = [(88.2, 42.4), (88.0, 43.3), (89.5, 43.6), (91.2, 43.2), (91.3, 42.3), (89.8, 42.0)]
VAN_XUAN = [(104.0, 21.0), (104.2, 22.4), (105.6, 22.9), (106.8, 22.4), (107.4, 21.6), (106.6, 20.5), (106.0, 19.6), (105.2, 19.4), (104.3, 20.2)]
CUAN = [(100.4, 23.0), (100.2, 26.4), (102.0, 26.8), (104.0, 26.6), (106.5, 26.2), (106.5, 23.0)]
NANZHAO_742 = [(98.6, 24.0), (98.5, 25.2), (99.0, 26.4), (99.6, 27.4), (100.6, 27.6), (101.3, 26.8), (101.5, 25.6), (101.2, 24.5), (100.4, 23.8),
               (99.4, 23.6)]
SIX_ZHAOS = [(99.7, 24.9), (99.6, 25.9), (100.0, 26.6), (100.6, 26.5), (100.9, 25.6), (100.6, 24.8), (100.1, 24.6)]
NANZHAO_800 = [(97.5, 24.0), (97.8, 25.8), (98.6, 27.2), (99.4, 28.3), (100.6, 28.0), (101.4, 27.3), (102.2, 26.8), (103.0, 26.6), (104.0, 26.3),
               (104.5, 25.0), (104.4, 23.6), (103.6, 22.6), (102.3, 21.8), (101.0, 21.6), (100.0, 21.9), (99.0, 22.3), (98.2, 23.0)]
TANG_SW_800 = [(104.4, 21.6), (104.4, 26.9), (106.5, 27.0), (109.5, 26.5), (109.5, 21.6)]  # Guangxi, Guizhou and east Yunnan
BALHAE_700 = [(127.0, 42.0), (126.8, 43.4), (127.6, 44.6), (129.0, 44.8), (130.2, 44.0), (130.0, 42.6), (128.6, 41.9)]
BALHAE_742 = [(125.0, 41.5), (125.4, 43.6), (126.5, 45.6), (128.5, 46.4), (131.5, 46.2), (134.0, 45.0), (133.0, 42.8), (130.7, 42.3),
              (129.5, 41.0), (128.0, 40.2), (126.5, 40.0), (125.0, 40.3)]
LIAODONG_PEN = [(121.0, 38.6), (121.2, 40.0), (122.2, 41.2), (123.6, 41.9), (124.6, 41.0), (124.2, 39.8), (122.5, 39.0)]
MANCHURIA_N = [(121.5, 46.0), (121.5, 53.5), (137.5, 54.0), (141.5, 52.5), (141.5, 46.0), (134.0, 45.0), (131.5, 46.2), (128.5, 46.4),
               (126.5, 45.6)]
QOCHO = [(86.0, 41.6), (85.5, 43.0), (86.5, 44.6), (88.5, 45.2), (91.0, 45.0), (93.5, 44.2), (95.0, 43.0), (94.5, 41.8), (92.0, 41.5),
         (89.0, 41.3)]
KHOTAN = [(78.0, 36.4), (78.0, 37.8), (80.0, 38.2), (82.0, 38.0), (83.5, 37.6), (83.5, 36.3), (80.5, 35.9)]
KASHGAR = [(73.5, 39.0), (75.0, 40.6), (77.5, 41.3), (78.5, 40.2), (78.0, 38.4), (76.0, 37.8), (74.5, 38.0)]
GUIYI = [(93.0, 39.4), (92.8, 40.6), (94.5, 41.2), (96.5, 41.0), (97.6, 40.3), (97.3, 39.4), (95.0, 39.1)]
GANZHOU = [(97.6, 39.6), (98.5, 40.3), (100.5, 39.9), (101.8, 39.2), (101.5, 38.2), (99.5, 38.4), (98.0, 39.0)]
KYRGYZ = [(86.5, 50.5), (87.0, 53.5), (89.5, 55.6), (92.5, 56.0), (95.5, 54.5), (98.5, 52.6), (99.0, 50.6), (96.0, 49.8), (92.0, 49.9),
          (89.0, 49.6)]  # the Minusinsk basin and Tuva
XIONGNU_221 = [(104.5, 41.0), (104.0, 43.5), (106.5, 46.0), (110.5, 47.0), (113.5, 45.5), (113.8, 42.5), (113.0, 40.8), (110.9, 40.3),
               (107.0, 40.6)]
DONGHU_221 = [(113.5, 41.0), (113.0, 45.0), (115.5, 48.5), (119.5, 50.5), (123.5, 50.0), (126.5, 47.0), (125.0, 44.0), (123.5, 42.0),
              (120.0, 41.0), (116.5, 41.0)]
YUEZHI_221 = [(92.0, 38.5), (90.5, 42.0), (91.0, 45.5), (95.0, 47.0), (100.0, 46.0), (104.5, 43.0), (104.5, 38.5), (100.0, 37.6), (96.0, 37.8)]
EAST_OF_KHINGAN = [(121.5, 41.0), (122.3, 44.0), (121.2, 46.5), (120.0, 48.5), (120.5, 51.0), (122.5, 54.0), (141.0, 56.0), (141.0, 40.0)]
NORTHERN_HU = [(100.0, 41.5), (98.5, 44.0), (99.5, 47.0), (103.0, 49.2), (108.0, 50.0), (113.0, 49.6), (116.5, 47.8), (117.5, 45.0),
               (116.0, 42.6), (113.5, 41.4), (110.9, 41.6), (106.0, 41.6), (103.0, 41.4)]  # the Mongolian plateau
PLATEAU = [(78.0, 35.5), (80.0, 32.5), (82.0, 30.0), (85.0, 28.5), (88.0, 27.8), (92.0, 27.6), (95.0, 28.0), (97.5, 27.5), (99.0, 26.5),
           (101.5, 26.8), (103.0, 28.5), (104.5, 31.0), (104.0, 34.0), (102.0, 36.0), (99.0, 37.0), (96.0, 37.5), (92.0, 37.8), (88.0, 37.0),
           (84.0, 36.5), (80.0, 36.0)]  # the Tibetan plateau
EAST_OF_LIAO = [(120.5, 38.4), (121.5, 41.0), (122.0, 43.5), (121.0, 47.0), (136.0, 47.0), (136.0, 38.4)]
TAEBONG = [(124.0, 37.0), (124.0, 39.6), (127.6, 39.6), (129.0, 38.6), (129.6, 37.2), (128.6, 37.0), (127.9, 36.6), (127.5, 36.6), (126.8, 36.9),
           (125.8, 36.6)]
LATER_BAEKJE = [(125.6, 33.9), (125.8, 36.6), (126.8, 36.9), (127.5, 36.6), (127.9, 35.6), (127.6, 34.5), (126.8, 33.9)]
SILLA_SE = [(127.6, 34.5), (127.9, 35.6), (127.9, 36.6), (128.6, 37.0), (129.6, 37.2), (129.8, 35.0), (129.0, 34.5)]
KOREA_N_900 = [(124.0, 39.6), (124.0, 42.0), (130.0, 43.0), (130.5, 42.0), (129.0, 40.5), (127.6, 39.6)]
KOREA_S = [(124.5, 33.0), (124.5, 38.0), (126.5, 38.3), (129.0, 38.0), (130.2, 37.3), (130.2, 34.5), (128.0, 33.0)]
LIAO_N_EARLY = [(110.5, 41.2), (108.0, 43.0), (108.5, 46.5), (111.0, 48.5), (116.0, 49.5), (120.5, 50.0), (124.0, 49.5), (126.5, 48.0),
                (127.6, 46.5), (126.8, 44.8), (125.5, 43.8), (123.0, 43.4), (120.0, 43.4), (117.0, 43.0), (114.0, 42.2)]
LIAO_N = [(110.5, 41.2), (106.5, 42.5), (104.0, 45.0), (103.8, 47.8), (106.0, 49.0), (111.0, 49.8), (116.0, 50.0), (120.5, 50.5), (124.0, 50.0),
          (126.5, 48.5), (127.6, 46.5), (126.8, 44.8), (125.5, 43.8), (123.0, 43.4), (120.0, 43.4), (117.0, 43.0), (114.0, 42.2)]
JURCHENS_1100 = [(126.6, 44.0), (126.8, 46.5), (128.5, 48.0), (132.0, 48.0), (134.5, 46.5), (133.0, 43.5), (130.5, 42.5), (128.5, 42.5)]
YINCHUAN = [(105.4, 36.9), (105.2, 38.0), (105.8, 39.6), (106.9, 39.9), (107.3, 38.8), (107.0, 37.3), (106.2, 36.7)]
EJIN = [(99.8, 40.2), (99.8, 42.4), (102.2, 42.4), (102.2, 40.2)]
HEHUANG = [(100.8, 35.3), (100.8, 37.3), (102.5, 37.4), (104.0, 36.6), (104.2, 35.4), (102.5, 35.0)]
XINING_1142 = [(100.8, 36.0), (100.8, 37.3), (103.0, 37.3), (103.0, 36.0)]
JIANCHANG = [(101.2, 26.3), (101.4, 27.6), (102.2, 28.6), (102.6, 29.3), (103.2, 29.2), (103.6, 28.3), (104.3, 27.8), (104.6, 27.0), (104.2, 26.4),
             (103.0, 26.1), (102.0, 26.0)]
TENGCHONG = [(97.8, 24.0), (97.6, 25.2), (98.2, 26.6), (99.0, 26.4), (99.3, 25.0), (98.8, 24.0)]
NW_YUNNAN = [(98.5, 25.5), (98.6, 27.6), (100.4, 27.8), (101.2, 26.9), (100.8, 25.6)]
DIQING = [(98.6, 27.6), (98.8, 29.0), (100.5, 28.9), (100.4, 27.8)]
HARIPUNJAYA = [(98.2, 17.6), (98.0, 19.6), (99.0, 20.4), (100.6, 20.0), (100.4, 17.8), (99.2, 17.2)]
UPPER_BURMA = [(94.0, 21.5), (94.2, 24.5), (96.0, 26.5), (97.4, 25.8), (97.6, 23.6), (96.6, 21.5)]
KOREA_NW_1279 = [(124.0, 38.6), (124.0, 40.8), (125.5, 41.5), (126.6, 41.9), (127.4, 41.9), (127.4, 40.0), (126.8, 38.8)]
# Siamese until 1904 and 1907
SAYABOURY = [(100.2, 20.35), (100.6, 20.1), (101.1, 19.9), (101.7, 19.8), (102.05, 19.85), (101.95, 19.4), (101.7, 19.0), (101.5, 18.5),
             (101.45, 18.1), (101.65, 17.85), (101.3, 17.2), (100.6, 17.2), (100.0, 18.5), (100.0, 19.8)]
BATTAMBANG = [(102.0, 14.8), (102.0, 11.3), (103.2, 11.3), (103.3, 12.2), (103.5, 12.8), (104.2, 12.95), (104.6, 13.3), (105.7, 13.6), (105.7, 14.6)]
KOREA_NE_1279 = [(127.2, 39.2), (127.2, 41.6), (129.0, 42.6), (130.5, 42.5), (129.8, 41.0), (128.4, 39.6)]
# Ming and Qing
MING_WALL_N = [(97.5, 40.3), (98.2, 39.8), (99.6, 39.4), (100.9, 38.9), (102.6, 38.2), (104.2, 37.6), (105.2, 37.5), (106.3, 38.5),
               (107.8, 38.0), (109.7, 38.3), (110.8, 39.0), (111.5, 39.4), (112.5, 40.1), (113.3, 40.4), (114.9, 40.9), (116.0, 40.6),
               (117.2, 40.7), (118.5, 40.4), (119.8, 40.1), (120.6, 40.8), (121.6, 41.7), (122.6, 42.3), (123.8, 42.6), (124.3, 42.3),
               (124.3, 47.0), (97.5, 47.0)]  # north of the Ming Great Wall and the Liaodong border wall
ORDOS_1500 = [(106.2, 38.4), (106.0, 41.5), (111.6, 41.6), (111.6, 39.6), (110.9, 39.0), (110.0, 38.4), (108.0, 37.9)]
JIUQUAN = [(97.6, 38.8), (97.6, 40.6), (100.2, 40.2), (100.2, 38.8)]
KOKONOR = [(90.0, 35.5), (90.5, 38.6), (93.5, 39.4), (96.5, 39.2), (98.5, 38.8), (100.5, 38.0), (101.4, 37.0), (101.6, 35.5), (100.8, 34.2),
           (98.0, 33.8), (94.5, 34.0), (91.5, 34.5)]
DZUNGAR_EAST_1715 = [(92.6, 37.0), (92.6, 43.0), (93.0, 44.6), (95.0, 46.0), (95.0, 51.0), (106.0, 51.0), (106.0, 37.0)]
# 1676: the mainland coast the Zheng held (Zhangzhou, Quanzhou, Tingzhou, Chaozhou and Huizhou, with Xiamen and Jinmen)
TUNGNING_COAST_1676 = [(114.0, 22.0), (114.0, 23.2), (114.4, 23.9), (115.0, 24.5), (115.6, 24.6), (116.0, 24.9), (115.85, 25.5), (116.05, 26.25),
                       (116.9, 26.3), (117.3, 25.8), (117.9, 25.65), (118.6, 25.6), (118.95, 25.15), (119.6, 24.6), (118.6, 23.4), (116.5, 22.2)]
TUNGNING_TAIWAN = [(120.0, 22.4), (120.75, 22.5), (120.95, 23.5), (120.85, 24.35), (120.35, 24.35), (119.95, 23.3)]
# Geng Jingzhong: Fujian north of the Zheng, along the Wuyi range, and Wenzhou
GENG_1676 = [(116.5, 26.3), (116.6, 26.8), (116.9, 27.1), (117.1, 27.4), (117.3, 27.8), (117.8, 28.0), (118.5, 28.3), (119.0, 27.75), (119.6, 27.6),
             (119.9, 28.1), (120.4, 28.5), (121.3, 28.5), (121.0, 26.5), (120.0, 24.8), (118.5, 25.0), (117.3, 25.8), (116.9, 26.2)]
# Shang Zhixin: Guangdong with Leizhou, Lianzhou and Hainan, up to the Nanling and the Jiangxi border
SHANG_1676 = [(107.9, 21.4), (108.0, 22.0), (108.9, 22.35), (109.8, 22.25), (110.3, 22.2), (110.6, 22.45), (111.2, 22.6), (111.5, 23.3), (111.7, 23.9),
              (112.0, 24.3), (111.9, 25.0), (112.7, 25.2), (113.3, 25.45), (114.4, 25.5), (114.75, 25.2), (114.7, 24.75), (115.1, 24.6), (116.0, 24.0),
              (117.5, 23.0), (115.0, 21.5), (112.0, 20.0), (111.5, 17.5), (108.0, 17.8), (108.0, 20.0)]
# Wu Sangui: Yunnan, Guizhou, Guangxi, Sichuan, Hanzhong and Hunan; the front runs along the Qinling, the Yangtze below the
# gorges and Lake Dongting to Yuezhou, with a salient through Yuanzhou to Ji'an in Jiangxi. South and west it is drawn wide.
ZHOU_1676 = [(102.0, 32.9), (104.2, 33.0), (105.2, 32.7), (106.0, 33.3), (106.5, 33.9), (107.5, 33.9), (108.5, 33.6), (109.3, 33.5), (110.0, 33.2),
             (110.1, 32.4), (109.6, 31.7), (110.3, 31.2), (110.6, 30.7), (111.2, 30.3), (111.7, 30.0), (112.2, 29.85), (112.75, 29.7), (113.25, 29.6),
             (113.75, 29.3), (114.0, 28.8), (114.25, 28.3), (114.95, 27.95), (115.3, 27.5), (115.3, 27.0), (115.0, 26.7), (114.2, 26.6), (114.0, 26.2),
             (113.95, 25.6), (113.4, 25.5), (112.0, 21.0), (106.0, 20.5), (100.0, 20.5), (97.0, 23.5), (97.5, 28.5), (99.5, 30.5), (101.0, 32.0)]
# the whole island with Green and Orchid Islands: Taiwan Prefecture of Fujian from 1684 (the Qing settled the western plains;
# the mountains and the east coast were left to the indigenous peoples until 1875, but lay within the prefecture)
TAIWAN = [(120.55, 21.6), (119.95, 22.5), (119.9, 23.4), (120.4, 25.0), (121.4, 25.5), (122.15, 25.15), (121.95, 24.0), (121.75, 22.0),
          (121.0, 21.6)]
LAN_XANG = [(100.4, 19.5), (101.0, 21.6), (102.2, 22.4), (103.4, 21.6), (104.2, 20.7), (104.8, 19.4), (105.8, 18.0), (106.0, 16.5), (105.4, 15.0),
            (104.0, 14.6), (103.0, 15.6), (102.0, 17.8), (101.0, 17.9), (100.5, 18.6)]
# 669: the Gobi parted the Chanyu Protectorate (south) from the Anbei (north)
CHANYU = [(100.5, 38.5), (100.5, 43.0), (105.0, 43.4), (110.0, 44.2), (114.0, 45.0), (117.0, 45.4), (118.5, 45.4), (118.5, 40.0), (110.0, 40.0)]
KHINGAN_E = [(123.9, 45.0), (121.4, 45.8), (120.2, 46.8), (120.0, 47.8), (118.9, 48.9), (117.6, 49.7), (116.4, 50.6), (115.6, 52.0), (145.0, 60.0),
             (145.0, 45.0)]
ALTAI_W = [(75.0, 46.0), (90.6, 46.4), (88.9, 47.7), (87.8, 48.7), (88.6, 49.6), (90.4, 50.3), (92.0, 51.6), (92.0, 60.0), (75.0, 60.0)]
# the Xar Moron and the Laoha, north of Yingzhou (Chaoyang)
SONGMO_RAOLE = [(116.5, 42.3), (116.6, 44.0), (118.2, 45.6), (121.5, 45.9), (123.6, 44.6), (123.2, 43.2), (122.6, 42.4), (121.2, 42.1),
                (119.6, 42.0), (118.0, 42.0)]
# from the Talas to the Altai, north of the Tianshan: the ten tribes of the Western Türks
KUNLING_MENGCHI = [(67.0, 44.2), (68.8, 42.8), (70.6, 42.3), (73.6, 41.6), (75.0, 40.6), (78.0, 41.8), (80.5, 42.2), (83.0, 42.8), (84.5, 43.6),
                   (86.0, 44.6), (88.5, 45.0), (91.0, 45.0), (90.6, 46.4), (88.9, 47.7), (87.8, 48.7), (85.6, 49.3), (82.0, 49.4), (78.0, 48.8), (74.0, 47.6),
                   (70.0, 46.6), (67.4, 45.6)]
# 1330
TURFAN_1330 = [(86.0, 41.6), (85.5, 43.0), (86.5, 44.6), (88.5, 45.2), (91.0, 45.0), (91.8, 43.8), (91.8, 41.5), (89.0, 41.3)]
HOYSALA = [(74.3, 12.4), (74.6, 14.4), (76.2, 14.8), (77.6, 14.2), (78.6, 12.6), (77.6, 11.6), (76.2, 11.5)]
LAN_NA = [(97.6, 17.6), (97.8, 19.6), (98.8, 20.6), (100.4, 20.5), (100.8, 19.0), (100.3, 17.6), (99.0, 17.2)]
TUMEN_S = [(126.0, 41.0), (126.4, 41.8), (127.4, 41.6), (128.3, 42.0), (129.0, 42.4), (129.8, 42.9), (130.6, 42.4), (130.2, 41.6), (128.5, 40.8)]
YANBIAN = [(127.5, 42.2), (127.8, 44.0), (131.6, 44.0), (131.0, 42.6), (129.8, 42.9), (129.0, 42.4), (128.3, 42.0)]
VN_NORTH = [(102.2, 21.5), (102.4, 22.4), (103.4, 22.8), (104.4, 22.9), (105.4, 23.2), (106.6, 22.9), (107.0, 22.4), (108.0, 21.6), (107.6, 21.4),
            (106.0, 21.4)]
SICHUAN_S_1650 = [(101.5, 28.0), (101.8, 30.6), (103.5, 30.9), (105.5, 30.8), (107.5, 30.6), (109.5, 30.2), (109.0, 28.5), (107.0, 28.2), (104.5, 27.8)]
LIJIANG = [(98.8, 26.3), (98.9, 28.6), (100.5, 28.6), (101.5, 27.4), (101.0, 26.3)]
ARUNACHAL = [(91.6, 27.8), (91.7, 29.0), (94.0, 29.4), (96.0, 29.5), (97.4, 28.4), (96.9, 27.9), (96.0, 27.9), (95.3, 27.8), (94.5, 27.6),
             (93.8, 27.35), (92.8, 27.1), (92.0, 26.95)]  # the hills north of the Brahmaputra valley
RYUKYU = rect(123.4, 24.0, 130.4, 28.6)
DYNASTY = {910: "Later Liang", 926: "Later Tang", 938: "Later Jin", 950: "Later Han", 958: "Later Zhou", 970: "Song Empire", 1000: "Song Empire"}
FIVE = tuple(DYNASTY)

CUT += [
    # 1000–700 BC: Wu was a small polity south of the Yangtze; the rest of the source's Sinic block was Rong, Di, Yi and Yue
    *[(ys, "Wu", a, "Zhou states") for ys in [(-1000, -800, -700)] for a in (rect(115, 32.3, 123, 36), rect(115, 29, 118.5, 32.3))],
    ((-1000, -800, -700), "Sinic", EAST_OF_LIAO, "Sushen"),
    ((-1000, -800, -700), "Sinic", rect(100, 38.4, 136, 47), "Rong and Di"),
    ((-1000, -800, -700), "Sinic", rect(100, 18, 124, 29.6), "Baiyue"),
    # 453 and 350 BC: Gojoseon between the Liao and the Taedong
    ((-453, -350), "Gojoseon", rect(127.8, 30, 145, 56), "Sushen"),
    ((-453, -350), "Gojoseon", rect(118, 42.8, 127.8, 56), "Sushen"),
    ((-453, -350), "Gojoseon", rect(118, 30, 127.8, 38.4), "Paleo-Koreans"),
    ((-300,), "Qin", rect(95, 26, 103, 35), "Qiang"),
    # 221 BC: before Modu the Xiongnu held the Yinshan and Ordos; the Donghu the east, the Yuezhi the west
    ((-221,), "Xiongnu", WORLD, "Dingling"),  # redrawn below: the Xiongnu, the Donghu and the Yuezhi
    *[((y,), "Xiongnu", EAST_OF_KHINGAN, "Tungus") for y in (-200, -100, -1)],  # Manchuria was Buyeo, Wuhuan and others
    *[((y,), n, PLATEAU, "Qiang") for y in (-221, -200) for n in ("Thai", "Yuezhi")],
    *[((y,), "Yuezhi", TARIM, "Western Regions oasis states") for y in (-221, -200)],
    ((100, 200), "Southern Xiongnu", WORLD, None),  # drawn in the Alxa Gobi; redrawn in the Ordos and Shanxi below
    ((-1,), "Koguryo", rect(127.3, 37, 135, 46), None),  # Goguryeo was then on the Hun and middle Yalu
    # 320–900
    *[((y,), "Thai Kingdoms", CUAN, "Cuan clan") for y in (540, 560, 580, 589, 669, 700, 742)],
    ((700,), "Balhae", WORLD, None),  # the 700 layer gives Balhae all of Goguryeo; it was founded small in 698
    ((669, 700, 742), "Karluks", rect(96.5, 39.2, 102, 41.6), "Göktürks"),
    # 669: the steppe under the Tang after the falls of the Eastern Türks (630), Xueyantuo (646) and the Western Türks (657)
    ((669,), "Göktürks", KHINGAN_E, "Tungus"),  # Shiwei and Mohe
    ((669,), "Göktürks", rect(123.9, 40, 145, 60), "Tungus"),
    ((669,), "Göktürks", ALTAI_W, None),  # the part on the Irtysh is redrawn below
    ((669,), "Göktürks", CHANYU, "Chanyu Protectorate"),
    ((669,), "Göktürks", WORLD, "Anbei Protectorate"),
    ((669,), "Karluks", rect(80, 42, 96, 60), "Kunling and Mengchi Protectorates"),  # what the Tang garrisons left north of Beiting
    ((669,), "Western Gokturk Khaganate", rect(60, 38.4, 80, 41.8), "Sogdiana"),
    ((669,), "Western Gokturk Khaganate", rect(60, 30, 80, 38.4), "Tokharistan"),
    ((669,), "Western Gokturk Khaganate", WORLD, None),  # redrawn below on the Ili, the Chu and the Talas
    ((669, 700, 742), "Nanzhao", WORLD, None),  # drawn in northern Burma; redrawn at Erhai below
    ((900,), "Oghuz Turks", rect(97, 45, 120, 58), "Kurykans"),
    ((900,), "Oghuz Turks", rect(75, 44, 97, 58), "Kimek-Kipchak khaganate"),
    # 910–1142: Dingnan held only Xia, Sui, Yin, You and Jingbian; the source's Xia reaches to Lop Nor
    *[((y,), "Dingnan", a, None) for y in FIVE for a in (rect(80, 36, 94.5, 44), rect(104, 39.7, 112, 43))],
    *[((y,), "Dingnan", YINCHUAN, DYNASTY[y]) for y in FIVE],  # Lingzhou was Chinese until 1002
    ((1100, 1142), "Xixia", rect(80, 36, 93.5, 44), None),
    ((1142,), "Kamarupa", WORLD, None),  # drawn over Kachin and north-west Yunnan; it was in Assam
    # 1330: Pagan broke up after 1287; the Delhi sultanate held the Deccan and the far south from 1323 to about 1336
    ((1330,), "Burmese kingdoms", rect(97.0, 18.5, 102, 27.5), "Shan states"),
    ((1330,), "Burmese kingdoms", rect(94.3, 23.6, 97, 28), "Shan states"),
    ((1330,), "Burmese kingdoms", rect(94.3, 14, 100, 18.5), "Pegu"),
    *[((1330,), n, WORLD, "Sultanate of Delhi") for n in ("minor Hindu kingdoms", "Chola Empire", "Pandya state")],
    # 1234: what the outlines of the Song and Dali leave of the later empire south of them and on the edge of Tibet
    ((1234,), "Mongol Empire", [(98.5, 26.0), (98.5, 33.9), (103.2, 33.9), (103.2, 27.0)], "Tibet"),
    ((1234,), "Mongol Empire", rect(97, 19, 103.9, 25), "Dali"),
    ((1234,), "Mongol Empire", rect(103.9, 19, 108.5, 24), "Đại Việt"),
    # Sukhothai broke away from the Khmer in 1238
    ((1234,), "Khmer Empire", rect(95, 5, 101.2, 12.8), "minor Hindu and Buddhist states"),
    # 1400–1900
    ((1400,), "Ava", rect(97.0, 20.5, 102, 27.5), "Shan states"),
    ((1400,), "Ava", rect(94, 23.6, 97, 28), "Shan states"),
    ((1330,), "Champa", rect(105, 16.2, 109, 18), "Đại Việt"),  # Thuận Hóa, ceded in 1306
    ((1400,), "Champa", rect(105, 16.2, 109, 18), "Đại Ngu"),
    ((1500,), "Moghulistan", rect(88, 51, 140, 58), "Siberians"),  # the 1500 layer's stray Moghulistan pieces in Siberia
    ((1500,), "Moghulistan", rect(88, 49, 100, 51), "Oirat Confederation"),
    ((1500,), "Moghulistan", rect(100, 48, 140, 51), "Northern Yuan"),
    ((1500,), "Moghulistan", rect(110, 40.5, 125, 44), "Northern Yuan"),
    ((1600,), "Oirat Confederation", rect(100, 52, 145, 60), "Siberians"),
    ((1600,), "Oirat Confederation", rect(100, 40, 145, 52), "Northern Yuan"),
    ((1650, 1676), "Dzungar Khanate", rect(100, 52.5, 145, 60), "Siberians"),
    ((1650, 1676), "Dzungar Khanate", rect(100, 40, 145, 52.5), "Khalkha"),
    ((1600,), "Ming Chinese Empire", rect(124, 53.5, 132, 58), "Jurchens"),  # the Ming never held the upper Zeya
    ((1600,), "Tsardom of Muscovy", rect(60, 40, 75, 55.8), "Quazaq Khanate"),  # Russia's frontier was the Tara–Narym line
    ((1600,), "Tsardom of Muscovy", rect(75, 40, 92, 55.8), "Oirat Confederation"),
    ((1600,), "Tsardom of Muscovy", rect(92, 40, 150, 55.8), "Siberians"),
    ((1650, 1676), "Tsardom of Muscovy", rect(85, 45, 100, 53.5), "Dzungar Khanate"),
    ((1650, 1676), "Tsardom of Muscovy", rect(100, 45, 125, 53.5), "Khalkha"),
    # 1676, the Revolt of the Three Feudatories at its widest (summer): the Zheng on the coast first, then Geng Jingzhong
    # and Shang Zhixin, so that Wu Sangui's wide outline takes only what is left of the Qing south and west
    ((1676,), "Qing Empire", TUNGNING_COAST_1676, "Kingdom of Tungning"),
    ((1676,), "Qing Empire", GENG_1676, "Geng Jingzhong"),
    ((1676,), "Qing Empire", SHANG_1676, "Shang Zhixin"),
    ((1676,), "Qing Empire", ZHOU_1676, "Wu Sangui (Zhou)"),
    ((1715,), "Dzungar Khanate", DZUNGAR_EAST_1715, "Qing Empire"),  # Hami, Barkol, Hexi, Alxa and Khalkha were Qing
    ((1800,), "central Asian khanates", rect(74, 36, 80, 42), "Qing Empire"),  # Kashgar was Qing from 1759
    ((1600,), "Laos", rect(98.8, 20.5, 100.3, 22), "Burmese kingdoms"),  # Kengtung
    ((1600,), "Laos", rect(99, 21.2, 101.6, 23), "Ming Chinese Empire"),  # Sipsongpanna
    ((1800,), "Rattanakosin Kingdom", rect(97, 21, 101.5, 24.5), "Burma"),
    ((1895, 1900), "Rattanakosin Kingdom", rect(97, 21, 101.5, 24.5), "British Raj"),
    ((1895, 1900), "British Raj", ARUNACHAL, "Qing Empire"),  # the McMahon Line dates from 1914
    # Kokand (1876), Merv (1884), Panjdeh (1885) and the eastern Pamirs (March 1895) were Russian by then
    ((1895, 1900), "central Asian khanates", WORLD, "Russian Empire"),
    ((1895, 1900), "India", WORLD, "Persia"),  # Saravan, on the Persian side of the line of 1871
    # Siam ceded the Mekong's right bank at Luang Prabang in 1904, Battambang and Siem Reap in 1907
    ((1895, 1900), "French Indochina", SAYABOURY, "Rattanakosin Kingdom"),
    ((1895, 1900), "French Indochina", BATTAMBANG, "Rattanakosin Kingdom"),
    ((1895,), "Hong Kong", WORLD, "Qing Empire"),  # only the island and Kowloon until 1898, too small to draw
]

ASSIGN += [
    # 1750–260 BC
    *[((y,), TARIM, "Tarim basin cultures", ()) for y in (-1750, -1500, -1250, -1000, -800, -700, -650, -600, -500, -453, -350)],
    *[((y,), TARIM, "Western Regions oasis states", ()) for y in (-300, -260)],
    ((-500, -453), [(107.8, 35.9), (108.0, 37.8), (110.5, 37.9), (110.4, 35.8), (109.2, 35.6)], "Rong and Di",
     {"Jin (Spring and Autumn)", "Wei", "Zhao"}),  # the north Shaanxi plateau was not Qin's
    ((-500,), [(110.1, 34.0), (110.1, 34.9), (111.9, 34.95), (111.9, 34.0)], "Jin (Spring and Autumn)", ()),  # Xiao and Han passes
    ((-500,), [(111.9, 33.8), (111.9, 34.4), (113.1, 34.5), (113.1, 33.8)], "Zhou states", ()),  # the Yi and Luo valleys
    ((-700,), rect(115, 24, 123, 29.0), "Baiyue", ()),
    ((-453, -350, -300, -260), HEXI_CORRIDOR, "Yuezhi", {"Qin"}),
    ((-453, -350, -300), [(105.3, 35.4), (105.5, 37.0), (106.4, 37.9), (107.6, 37.8), (108.3, 36.8), (108.2, 35.6), (107.2, 35.2), (106.0, 35.1)],
     "Yiqu", ()),
    ((-453, -350), DONGHU, "Donghu tribes", {"Yan"}),
    ((-350,), [(109.4, 34.75), (109.3, 35.6), (109.4, 36.6), (109.6, 37.6), (110.0, 38.4), *along(YELLOW, (110.9, 38.4), (110.27, 34.64)),
               (109.9, 34.6)], "Wei", ()),  # Wei's west-of-the-river lands and Shang commandery, regained by Qin c. 330
    ((-453,), [(110.0, 26.0), (110.0, 28.8), (113.0, 29.0), (116.0, 29.2), (117.2, 28.8), (116.8, 27.5), (114.0, 27.5)], "Chu", {"Yue", "Ba and Shu"}),
    ((-350,), [(110.0, 26.0), (110.0, 28.8), (113.0, 29.0), (116.0, 29.2), (117.2, 28.8), (116.8, 27.0), (114.0, 26.0)], "Chu", {"Yue", "Ba and Shu"}),
    ((-300, -260), ORDOS, "Northern Hu peoples", {"Zhao"}),  # Linhu and Loufan; Qin took the Ordos only in 215
    ((-300, -260), NORTHERN_HU, "Northern Hu peoples", {"Zhao", "Yan"}),
    ((-300, -260), DONGHU, "Donghu tribes", {"Yan", "Zhao"}),
    ((-300, -260), GOJOSEON, "Gojoseon", {"Yan"}),
    ((-300, -260), LINGNAN, "Baiyue", {"Chu"}),
    ((-260,), DIAN, "Dian", ()),
    # 221 BC – AD 280
    ((-221,), DONGHU_221, "Donghu tribes", {"Qin Empire", "Tungus"}),
    ((-221,), YUEZHI_221, "Yuezhi", {"Qin Empire"}),
    ((-221,), XIONGNU_221, "Xiongnu", {"Qin Empire"}),
    ((-221, -200), ORDOS, "Xiongnu", ()),
    ((-221,), LINGNAN, "Baiyue", ()),  # Qin conquered Lingnan in 214
    ((-200,), LINGNAN, "Nan-Yue", ()),
    ((-200,), HAINAN_ISLAND, "Hainan", ()),
    ((-200,), [(119.2, 27.3), (119.0, 28.6), (120.0, 29.3), (121.6, 29.2), (121.5, 28.0), (120.6, 27.1)], "Dong'ou", ()),
    ((-221, -200), AU_LAC, "Âu Lạc", ()),
    ((-221, -200), GOJOSEON, "Gojoseon", {"Qin Empire", "Han"}),
    ((-221, -200), DIAN, "Dian", ()),
    ((-221, -200), YELANG, "Yelang", ()),
    ((-100,), HEXI_CORRIDOR, "Han", ()),
    ((-100,), [(124.0, 37.6), (124.2, 40.0), (125.5, 41.8), (127.5, 42.2), (129.8, 42.4), (129.8, 40.5), (128.6, 38.6), (127.0, 37.8), (126.0, 37.6)],
     "Han", ()),  # the four Korean commanderies
    ((-100,), [(100.0, 24.6), (100.4, 26.2), (101.3, 27.6), (102.2, 28.8), (103.5, 28.9), (104.5, 27.5), (104.6, 25.0), (103.8, 23.3), (102.5, 23.0),
               (101.2, 23.4)], "Han", ()),  # Yizhou and Yuexi
    ((-100,), [(104.6, 19.8), (106.0, 20.4), (106.6, 19.6), (107.3, 17.6), (108.4, 16.2), (107.8, 15.9), (106.6, 17.0), (105.6, 18.4), (104.8, 19.2)],
     "Han", ()),  # Jiuzhen and Rinan
    ((-1,), [(124.2, 37.6), (124.3, 39.0), (124.8, 40.3), (126.0, 40.5), (127.5, 40.0), (127.6, 38.6), (126.9, 37.8), (126.0, 37.6)], "Han", ()),
    ((-1,), [(128.7, 35.4), (128.7, 36.3), (129.5, 36.4), (129.6, 35.4)], "Silla", ()),
    ((-100, -1), [(117.0, 42.0), (117.2, 45.0), (119.5, 47.2), (121.8, 47.0), (122.6, 44.0), (121.5, 42.0), (119.0, 41.6)], "Wuhuan", {"Han"}),
    ((-100, -1, 100, 200, 229, 262, 280), BUYEO, "Buyeo", {"Koguryo"}),
    ((-100, -1, 100), [(73.5, 42.2), (74.0, 44.0), (77.0, 45.6), (80.5, 46.4), (84.0, 45.6), (84.5, 43.6), (82.0, 42.6), (78.0, 41.8), (75.0, 41.6)],
     "Wusun", ()),
    ((-1, 100), TARIM, "Protectorate of the Western Regions", {"Han"}),
    ((100,), [(106.5, 37.6), (106.3, 40.2), (107.5, 41.3), (110.5, 41.4), (111.6, 40.6), (111.4, 39.2), (110.6, 38.0), (109.0, 37.4)],
     "Southern Xiongnu", ()),  # the chanyu's court at Meiji, in the Ordos
    ((100, 200), XIANBEI, "Xianbei", {"Han", "Southern Xiongnu", "Koguryo", "Buyeo"}),
    ((229, 262, 280), XIANBEI, "Xianbei", {"Cao Wei", "Gongsun (Liaodong)", "Jin", "Koguryo", "Buyeo"}),
    ((229, 262, 280), NORTH_FRONTIER_262, "Xianbei", ()),
    ((100, 200), HWANGHAE, "Han", ()),
    ((229,), HWANGHAE, "Gongsun (Liaodong)", ()),
    ((262,), HWANGHAE, "Cao Wei", ()),
    ((280,), HWANGHAE, "Jin", ()),
    ((100, 200, 229, 262, 280), SAMHAN, "Samhan", {"Han", "Cao Wei", "Gongsun (Liaodong)", "Jin"}),  # the Han basin was Mahan, not Goguryeo
    ((100, 200, 229, 262, 280), [(128.7, 35.4), (128.7, 36.3), (129.5, 36.4), (129.6, 35.4)], "Silla", ()),  # Saro, around Gyeongju
    ((280,), [(126.5, 36.9), (126.5, 37.75), (127.0, 37.85), (127.6, 37.7), (127.7, 37.2), (127.2, 36.85)], "Paekche", ()),
    ((200, 229, 262, 280), [(107.0, 16.6), (107.6, 17.2), (108.6, 16.3), (109.5, 14.0), (108.8, 13.6), (108.0, 14.6)], "Linyi", ()),
    # 320–900
    *[((y,), TUYUHUN, "Tuyuhun", {"Southern Liang (Tufa)", "Western Qin"}) for y in (360, 383, 400, 420, 439, 500, 540, 560, 580, 589)],
    *[((y,), a, n, ()) for y in (383, 400, 420, 439) for a, n in ((KOG_S_439, "Koguryo"), (SILLA_439, "Silla"), (PAEKCHE_439, "Paekche"),
                                                                    (GAYA, "Gaya"))],
    *[((y,), a, n, ()) for y in (500, 540) for a, n in ((KOG_S_500, "Koguryo"), (SILLA_439, "Silla"), (PAEKCHE_500, "Paekche"), (GAYA, "Gaya"))],
    *[((y,), a, n, ()) for y in (560, 580, 589) for a, n in ((KOG_S_560, "Koguryo"), (SILLA_560, "Silla"), (PAEKCHE_560, "Paekche"))],
    ((560,), GAYA, "Gaya", ()),  # Gaya fell to Silla in 562
    ((500, 540, 560, 580, 589), GAOCHANG, "Gaochang", ()),
    ((560, 580, 589), VAN_XUAN, "Vạn Xuân", ()),  # the Early Lý, 544–602
    ((669,), KUNLING_MENGCHI, "Kunling and Mengchi Protectorates", {"Tang Empire"}),
    ((669,), LIAODONG, "Andong Protectorate", ()),
    ((669,), SONGMO_RAOLE, "Songmo and Raole Commanderies", {"Andong Protectorate"}),  # the Khitans and the Kumo Xi, from 648
    ((669,), KOG_S_560, "Andong Protectorate", ()),
    ((669,), SILLA_560, "Silla", ()),
    ((669,), PAEKCHE_560, "Ungjin Commandery", ()),  # Baekje's land under the Tang, 660 to about 672
    ((669, 700), SIX_ZHAOS, "Six Zhaos", ()),
    ((742,), NANZHAO_742, "Nanzhao", ()),
    ((700,), BALHAE_700, "Balhae", ()),
    ((700, 742), LIAODONG_PEN, "Tang Empire", ()),
    ((800, 900), LIAODONG_PEN, None, ()),  # Andong was given up in 758–761
    ((742, 800, 900), BALHAE_742, "Balhae", ()),
    ((669, 700, 742, 800, 900), MANCHURIA_N, "Tungus", ()),  # Mohe and Shiwei, not Turks or Uyghurs
    ((800, 900), rect(104.4, 19.5, 109, 21.6), None, {"Tang Empire", "Champa"}),
    ((800, 900), TANG_SW_800, "Tang Empire", ()),
    ((800, 900), NANZHAO_800, "Nanzhao", ()),  # Nanzhao held Erhai and western Yunnan, not Guangxi
    ((900,), WESTERN_REGIONS, None, ()),  # the Tibetan empire had broken up by 842
    ((900,), QOCHO, "Kingdom of Qocho", ()),
    ((900,), KHOTAN, "Khotan", ()),
    ((900,), KASHGAR, "Karkhanids", ()),
    ((900,), GUIYI, "Guiyi Circuit", ()),
    ((900,), GANZHOU, "Ganzhou Uyghurs", ()),
    ((900, 910, 926, 938, 950, 958, 970, 1000, 1100), KYRGYZ, "Yenisei Kirghiz", ()),
    # 910–1279
    ((910,), TAEBONG, "Taebong", ()),
    ((910, 926), LATER_BAEKJE, "Later Baekje", ()),
    ((926,), SILLA_SE, "Silla", ()),
    ((910, 926), KOREA_N_900, None, ()),
    ((1100,), KOREA_S, "Goryeo", ()),
    ((926, 938, 950, 958, 970), LIAO_N_EARLY, "Liao", ()),
    ((1000, 1100), LIAO_N, "Liao", ()),
    ((1100,), JURCHENS_1100, "Jurchens", ()),
    ((1100,), MANCHURIA_N, "Tungus", ()),
    ((1100,), rect(83, 41.5, 107, 52), "Mongols", {"Xixia", "Liao", "Tibet"}),  # Naiman and Kereit lands, not Kipchak
    *[((y,), QOCHO, "Kingdom of Qocho", ()) for y in (910, 926, 938, 950, 958, 970, 1000, 1100, 1142, 1234)],
    *[((y,), KASHGAR, "Karkhanids", ()) for y in (910, 926, 938, 950, 958, 970, 1000)],
    *[((y,), KHOTAN, "Khotan", ()) for y in (910, 926, 938, 950, 958, 970, 1000)],
    ((1100,), rect(81.5, 41.0, 84.5, 42.5), "Karkhanids", ()),  # Kucha, Kara-Khanid by 1096
    ((1100, 1142), EJIN, "Xixia", ()),  # Kara-Khoto
    ((910, 926), HEHUANG, "Tibet", ()),
    ((1100,), XINING_1142, "Tsongkha", ()),
    ((1142,), XINING_1142, "Xixia", ()),  # taken from the Jin in 1136
    ((910, 926), JIANCHANG, "Dachanghe", ()),  # the Song–Dali border was the Dadu River
    ((938, 950, 958, 970, 1000, 1100, 1142, 1234), JIANCHANG, "Dali", ()),
    ((1100, 1142, 1234), NW_YUNNAN, "Dali", ()),
    ((1100, 1142, 1234), DIQING, "Tibet", ()),
    ((1142, 1234), TENGCHONG, "Dali", ()),
    ((1279, 1330), TENGCHONG, "Great Khanate", ()),
    ((1100, 1234), HARIPUNJAYA, "Haripunjaya", ()),
    ((1100,), UPPER_BURMA, "Pagan", ()),
    ((1279,), KOREA_NW_1279, "Great Khanate", ()),  # Dongnyeong prefecture, returned to Goryeo in 1290
    ((1279, 1330), KOREA_NE_1279, "Great Khanate", ()),  # Ssangseong prefecture, until 1356
    ((1279,), QOCHO, "Great Khanate", ()),  # the Qocho idiqut under the Yuan
    # the Yuan's own survey of 1331 (Jingshi dadian) lists Qocho, Beshbalik and Lukchun under the Chagatai khan; Hami was Yuan
    ((1330,), TARIM, "Chagatai Khanate", ()),
    ((1330,), TURFAN_1330, "Chagatai Khanate", ()),
    ((1330,), LAN_NA, "Lan Na", ()),
    ((1330,), HOYSALA, "Hoysala Kingdom", ()),
    # 1400–1900
    ((1400,), LAN_XANG, "Lan Xang", {"Sukhothai"}),
    ((1400,), LAN_NA, "Lan Na", ()),
    ((1400,), VN_NORTH, "Đại Ngu", {"Lan Xang"}),
    ((1500,), VN_NORTH, "Đại Việt", {"Laos", "Lan Xang"}),
    ((1400, 1500), YANBIAN, "Jurchens", ()),
    ((1500,), TUMEN_S, "Korea", ()),
    ((1400, 1500, 1600), JIUQUAN, "Ming Chinese Empire", ()),
    ((1650, 1676, 1715), JIUQUAN, "Qing Empire", ()),
    ((1500,), ORDOS_1500, "Northern Yuan", ()),
    ((1600,), MING_WALL_N, "Northern Yuan", {"Jurchens", "Korea"}),
    ((1500, 1600), HAINAN_ISLAND, "Ming Chinese Empire", ()),
    ((1600,), KOKONOR, "Northern Yuan", {"Ming Chinese Empire"}),  # the Tümed in Kokonor
    ((1650, 1676, 1715), KOKONOR, "Khoshut Khanate", {"Qing Empire"}),
    ((1650,), SICHUAN_S_1650, "Post-Ming Warlords", ()),
    ((1650,), LIJIANG, "Post-Ming Warlords", ()),
    ((1715, 1800), TAIWAN, "Qing Empire", ()),
    ((1500, 1600, 1650, 1676, 1715, 1800), RYUKYU, "Ryukyu Kingdom", ()),
    # the Zheng kingdom of Tungning (1662–1683) held the western plain of Taiwan; the rest of the island was indigenous land
    ((1676,), TAIWAN, None, ()),
    ((1676,), TUNGNING_TAIWAN, "Kingdom of Tungning", ()),
    ((1895, 1900), RYUKYU, "Imperial Japan", ()),
    ((1895, 1900), rect(128.4, 30.1, 131.3, 33.4), "Imperial Japan", ()),  # Goto, Yakushima and Tanegashima
    ((1900,), rect(120.9, 38.6, 122.3, 39.5), "Kwantung Leased Territory", ()),
    ((1900,), rect(119.9, 35.85, 120.6, 36.4), "Kiautschou Bay", ()),
    ((1900,), rect(121.9, 37.25, 122.4, 37.6), "Weihaiwei", ()),
    ((1900,), rect(110.1, 20.85, 110.6, 21.45), "Kwangchowan", ()),
]

# Second pass of the audit: smaller misplacements, mostly at the edges of the map
IDENTITY_GROUPS["Göktürks"] = ["Göktürks", "Eastern Turkic Khaganate"]  # the key keeps the identity the stories use
PEOPLES |= {"Northern Zone cultures", "Northeastern cultures", "Proto-Baiyue", "Tiefu Xiongnu"}
OVERLORD_FIXES["Kumul Khanate"] = [(always, "Qing Empire")]  # the Hami begs submitted in 1697
# the Ordos inside the Yellow River loop, closed to the south along the Great Wall line
ORDOS_LOOP = [*along(YELLOW, (111.12, 40.24), (110.42, 37.03)), (109.5, 36.8), (108.0, 36.8), (106.6, 37.1), (105.8, 37.5), (106.0, 37.9),
              (106.4, 38.5), (106.6, 39.0), (106.8, 39.6), (106.9, 40.2), (107.3, 40.6), (108.0, 40.65), (109.0, 40.45), (110.0, 40.45)]
NORTH_OF_TAEDONG = [(123.5, 38.6), (125.2, 38.7), (125.75, 39.05), (126.4, 39.25), (127.5, 39.25), (131.0, 39.4), (131.0, 42.0), (123.5, 42.0)]
GORYEO_N_970 = [(124.0, 39.55), (125.5, 39.6), (126.2, 39.8), (126.9, 39.7), (127.5, 39.45), (131.0, 39.45), (131.0, 43.5), (124.0, 43.5)]
CHEOLLI_N = [(124.9, 41.0), (125.4, 40.55), (125.9, 40.2), (126.6, 39.9), (127.4, 39.8), (127.7, 39.7), (131.0, 39.7), (131.0, 43.5),
             (124.9, 43.5)]  # beyond the Thousand-li Wall of 1033–1044, Jurchen land until 1107
PENGCHENG = [(116.7, 33.9), (116.7, 34.6), (117.5, 34.75), (117.9, 34.5), (117.7, 34.0), (117.2, 33.8)]
NEPAL = [(83.9, 27.6), (84.0, 28.4), (84.9, 28.6), (85.6, 28.3), (86.4, 27.95), (87.0, 27.7), (86.8, 27.2), (85.8, 27.2), (84.8, 27.4)]
LADAKH = [(75.6, 34.4), (76.0, 35.0), (77.0, 35.6), (78.0, 35.5), (79.4, 34.6), (79.5, 33.0), (78.8, 32.4), (77.8, 32.5), (76.8, 33.2),
          (76.0, 33.7)]
KASHMIR = [(73.7, 33.2), (73.6, 34.6), (74.5, 35.0), (75.6, 34.4), (75.6, 33.6), (75.0, 33.1)]
# the Brahmaputra valley from Sadiya down to Goalpara, in four stretches, and Manipur
AS_UP = [(93.2, 26.2), (93.2, 27.15), (93.8, 27.35), (94.5, 27.6), (95.3, 27.8), (96.0, 27.9), (96.2, 27.5), (95.8, 27.0), (95.2, 26.7),
         (94.4, 26.3), (93.6, 26.05)]
AS_MID = [(92.2, 25.95), (92.2, 27.0), (92.8, 27.1), (93.2, 27.15), (93.2, 26.2), (92.4, 25.95)]
AS_KAMRUP = [(90.9, 25.85), (90.9, 26.85), (91.5, 26.85), (92.2, 27.0), (92.2, 25.95), (91.6, 25.95)]
AS_GOALPARA = [(89.0, 25.9), (89.0, 26.7), (90.0, 26.8), (90.9, 26.85), (90.9, 25.85), (90.0, 25.8)]
MANIPUR = [(93.0, 23.9), (93.0, 25.6), (93.9, 25.7), (94.6, 25.5), (94.6, 24.0), (93.9, 23.8)]
KUMUL = [(91.5, 42.2), (91.8, 43.6), (93.0, 44.0), (94.8, 43.8), (96.2, 42.9), (95.6, 41.9), (93.5, 41.6)]
WEST_OF_PATKAI = rect(89, 22.5, 94.3, 28.5)  # Assam, Manipur and the Naga, Chin and Mizo hills
SINO_EARLY = (-1750, -1500, -1250)
NORTH_EARLY = [(100.0, 38.4), (114.0, 38.4), (114.8, 39.6), (115.8, 40.2), (117.5, 40.4), (119.0, 40.2), (120.0, 40.3), (121.5, 41.0),
               (122.0, 43.5), (121.0, 47.0), (100.0, 47.0)]  # north of the Yan mountains and of 38.4N further west
EARLY_OTHERS = {"Ainu", "Ancient Shu", "Andronovo culture", "Austro-Asiatic rice cultures", "Burmese", "Dongyi", "Dravidians",
                "Finno-Ugric taiga hunter-gatherers", "Gandhara grave culture", "Guifang", "Iranian pastoralists", "Karasuk culture",
                "Late Jomon culture", "Lower Xiajiadian culture", "Paleo-Koreans", "Paleo-Siberian hunter-gatherers",
                "Proto-Altaic pastoralists", "Proto-Shang", "Qiang", "Qijia culture", "Shang", "Tarim basin cultures", "Tibetans",
                "Vedic Aryans", "Xia (Erlitou)", "Zhou (pre-dynastic)"}  # everything but the Sinic block in those years
WEST_ZHOU = (-1000, -800, -700)
VIETNAM_FIVE = ("Tĩnh Hải", "Ngô dynasty", "Đại Cồ Việt")

CUT += [
    # 1000–700 BC: what is left of the source's "Sinitic peoples" block outside the Zhou states
    (WEST_ZHOU, "Sinic", rect(100, 30.15, 112.5, 38.4), "Rong and Di"),  # Gansu, Ningxia and the Lüliang
    (WEST_ZHOU, "Sinic", rect(100, 29, 106, 30.15), "Ba and Shu"),
    (WEST_ZHOU, "Sinic", rect(112.5, 30.8, 120, 33.5), "Zhou states"),  # the Zhou fiefs north of the Han and Huai
    (WEST_ZHOU, "Sinic", rect(112.5, 29, 120, 30.8), "Baiyue"),
    # 320–742
    ((320,), "Dai", ORDOS_LOOP, "Tiefu Xiongnu"),  # Liu Hu's Tiefu held the Ordos; the Tuoba were north of the river
    *[((y,), None, TARIM, "Western Regions oasis states") for y in (320, 360, 383, 400, 420, 439, 500, 540, 560, 580, 589)],
    *[((y,), None, rect(60, 40.5, 93, 52), "Göktürks") for y in (560, 580)],  # the western wing, from the Altai to the Aral
    ((589,), "Göktürks", rect(60, 35, 92.5, 60), "Western Gokturk Khaganate"),  # the khaganate split in 581–583
    ((589,), None, rect(60, 40.5, 93, 52), "Western Gokturk Khaganate"),
    ((589,), "Göktürks", WORLD, "Eastern Turkic Khaganate"),
    ((742,), "Türgesh", rect(60, 30, 68.6, 41.0), "Umayyad Caliphate"),  # Sogdia, retaken by Nasr ibn Sayyar by 741
    ((742,), "Türgesh", rect(68.6, 30, 80, 41.0), None),  # Ferghana and the Pamirs
    ((742,), None, rect(70, 41.0, 82.5, 47), "Türgesh"),  # the Chu and Ili valleys, the Türgesh homeland
    ((800, 900), "Silla", NORTH_OF_TAEDONG, None),  # Silla's frontier was the Taedong
    # 910–1142
    *[((y,), n, rect(104, 14, 109.5, 17.95), "Champa") for y in FIVE for n in VIETNAM_FIVE],  # the Hoành Sơn pass, until 1069
    *[((y,), "Kimek-Kipchak khaganate", rect(87.5, 42, 100, 58), "Tatar tribes") for y in FIVE],  # the Kimek were on the Irtysh
    *[((y,), None, rect(88, 42.5, 120, 52), "Tatar tribes") for y in FIVE],  # the Zubu of Liao sources
    *[((y,), "Goryeo", GORYEO_N_970, "Jurchens") for y in (926, 938, 950, 958, 970)],
    *[((y,), "Goryeo", CHEOLLI_N, "Jurchens") for y in (1000, 1100, 1142)],
    ((1234,), "Goryeo", CHEOLLI_N, "Mongol Empire"),  # Eastern Xia, in the old Jurchen lands, fell in 1233
    # 1400–1800
    ((1400,), "Northern Yuan", rect(80, 34, 92.8, 41.6), "Moghulistan"),  # Lop Nor and the Kunlun foothills
    ((1400,), "Northern Yuan", rect(92.8, 35, 97.7, 41.2), "Mongols"),  # Shazhou and the Qaidam, soon Ming garrisons
    ((1400,), "Moghulistan", rect(86, 45.5, 100, 52), "Oirat Confederation"),
    ((1400,), "Northern Yuan", rect(86, 45.5, 97, 53), "Oirat Confederation"),
    ((1400,), None, rect(87.5, 21.5, 92.0, 25.2), "Bengal"),  # the Ilyas Shahi sultanate
    ((1400,), "Sultanate of Delhi", rect(87.8, 21.5, 92.6, 27), "Bengal"),
    ((1330,), "Burmese kingdoms", WEST_OF_PATKAI, None),
    ((1400,), "Ava", WEST_OF_PATKAI, None),
    ((1500,), "Burmese kingdoms", WEST_OF_PATKAI, None),
    *[((y,), "Shan states", WEST_OF_PATKAI, None) for y in (1600, 1650, 1676, 1715)],
    ((1800,), "Burma", WEST_OF_PATKAI, None),  # Burma invaded Assam in 1817 and Manipur in 1819
]

ASSIGN += [
    # 1750–1250 BC: the source's "Sinitic peoples" block reaches from Jilin to Guizhou; only that block is redrawn, after the
    # Xia, Shang and their neighbours have been split from it
    *[((y,), a, n, EARLY_OTHERS) for y in SINO_EARLY for a, n in (
        (NORTH_EARLY, "Northern Zone cultures"), (EAST_OF_LIAO, "Northeastern cultures"),
        (rect(100, 18, 124, 29.6), "Proto-Baiyue"), (rect(117.5, 29.6, 123, 31.9), "Proto-Baiyue"))],
    ((-500,), PENGCHENG, "Song", ()),  # Pengcheng was Song's
    *[((y,), NEPAL, "Nepal", ()) for y in (1400, 1500, 1600, 1650, 1676, 1715)],  # the Malla kingdoms
    *[((y,), LADAKH, "Ladakh", ()) for y in (1500, 1600, 1650, 1676, 1715, 1800)],  # the Namgyal kingdom, independent until 1834
    ((1500,), KASHMIR, "Kashmir Sultanate", ()),
    ((1800,), KASHMIR, "Afghanistan", ()),  # Durrani Kashmir; the Sikhs took it in 1819
    ((1400,), AS_UP, "Ahom kingdom", ()),
    *[((1400,), a, "Kamata kingdom", ()) for a in (AS_KAMRUP, AS_GOALPARA)],
    *[((1500,), a, "Ahom kingdom", ()) for a in (AS_UP, AS_MID)],
    ((1500,), AS_KAMRUP, "Bengal", ()),  # Husain Shah took Kamata in 1498
    *[((1600, 1650), a, "Ahom kingdom", ()) for a in (AS_UP, AS_MID)],
    *[((1676,), a, "Ahom kingdom", ()) for a in (AS_UP, AS_MID, AS_KAMRUP)],  # the Ahoms held Kamrup from 1667 to 1679
    ((1676,), AS_GOALPARA, "Mughal Empire", ()),
    *[((1600,), a, "Koch kingdom", ()) for a in (AS_KAMRUP, AS_GOALPARA)],
    *[((1650,), a, "Mughal Empire", ()) for a in (AS_KAMRUP, AS_GOALPARA)],  # Mughal Kamrup, 1639–1658
    *[((1715, 1800), a, "Ahom kingdom", ()) for a in (AS_UP, AS_MID, AS_KAMRUP)],
    ((1715,), AS_GOALPARA, "Mughal Empire", ()),
    *[((y,), MANIPUR, "Manipur", ()) for y in (1400, 1500, 1600, 1650, 1676, 1715, 1800)],
    ((1715,), KUMUL, "Kumul Khanate", ()),
]

# Snapshots that repeat the corrections of another year built from the same (or a like) layer, and then add their own below
LIKE = {-119: -100, 1644: 1650, 610: 589, 619: 589, 630: 589, 1420: 1400, 1449: 1400, 1759: 1800}
like = lambda rows: [((*ys, *(n for n, m in LIKE.items() if m in ys)), *rest) for ys, *rest in rows]
CUT, SPLIT, ASSIGN = like(CUT), like(SPLIT), like(ASSIGN)
REASSIGN += [(y, "Northern Yuan", "Ming Chinese Empire", 1500) for y in (1420, 1449)]

# Dunhuang, missing from the source's Northern and Sui dynasties: a garrison and then a prefecture of theirs
DUNHUANG = [(92.9, 39.4), (93.2, 41.0), (95.0, 41.6), (97.8, 41.2), (98.4, 39.6), (97.0, 38.9), (95.0, 38.9)]
ASSIGN += [((y,), DUNHUANG, n, {"Tuyuhun"}) for y, n in ((500, "Toba Wei"), (540, "Western Wei"), (560, "Northern Zhou"), (580, "Northern Zhou"),
                                                        (589, "Sui Empire"), (610, "Sui Empire"), (619, "Tang Empire"), (630, "Tang Empire"))]

# 610: the Sui at its widest, with the four commanderies set up in 609 on the land of the Tuyuhun and around Lop Nor (Xihai,
# Heyuan, Shanshan and Qiemo) and Yiwu (Hami), garrisoned in 608-610; the Red River had been taken back in 602
LOP_NOR = [(84.8, 37.2), (85.0, 38.8), (87.5, 40.0), (90.5, 40.8), (93.2, 40.9), (95.0, 39.2), (97.0, 39.0), (98.5, 38.0), (94.3, 37.0), (90.0, 37.4), (87.5, 37.0)]
YIWU = [(92.6, 42.2), (92.6, 43.3), (94.0, 43.5), (95.3, 42.8), (95.6, 41.6), (94.0, 41.2)]
ASSIGN += [((610,), a, "Sui Empire", ()) for a in (TUYUHUN, LOP_NOR, YIWU, DUNHUANG, VAN_XUAN)]
ASSIGN += [((630,), a, "Tang Empire", ()) for a in (YIWU, VAN_XUAN)]  # Hami submitted in 630

# 619: the end of the year, with the Sui gone; who held what is sketched from the prefectures named in the histories
RENAMES["Sui Empire"].insert(0, (lambda y: y == 619, "Other warlords"))
WARLORDS_619 = [
    ("Liang Shidu", [(107.0, 37.3), (106.9, 38.6), (107.5, 39.6), (109.0, 39.8), (110.2, 39.3), (110.6, 38.4), (110.4, 37.4), (109.4, 37.0), (108.3, 36.9)]),
    ("Liu Wuzhou", [(111.4, 42.6), (114.4, 42.6), (114.4, 40.2), (114.3, 39.2), (113.9, 38.2), (113.5, 37.2), (112.5, 36.7), (112.0, 35.9), (111.6, 35.6),
                    (111.1, 36.0), (110.9, 36.9), (110.7, 37.8), (111.0, 38.9), (111.2, 39.8), (111.7, 40.4)]),
    ("Dou Jiande", [(113.75, 35.2), (113.6, 36.2), (113.4, 37.2), (113.8, 38.1), (114.2, 39.0), (114.2, 39.7), (114.9, 39.4), (115.9, 39.2), (116.7, 38.95), (117.9, 38.75),
                    (118.3, 38.0), (117.2, 37.4), (116.7, 36.7), (116.0, 36.1), (115.3, 35.6), (114.3, 35.25)]),
    ("Wang Shichong", [(112.0, 34.85), (113.0, 34.9), (113.75, 35.0), (114.3, 35.25), (115.2, 35.0), (116.3, 34.9), (117.3, 34.8), (118.0, 34.4), (118.0, 33.7),
                       (117.0, 33.3), (116.2, 32.7), (115.0, 32.4), (114.0, 32.1), (112.9, 31.7), (111.9, 31.6), (111.5, 32.2), (112.0, 33.0), (111.9, 33.9)]),
    ("Luo Yi", [(114.9, 39.4), (114.2, 39.7), (114.4, 40.4), (114.9, 40.6), (116.6, 40.9), (117.0, 40.3), (117.0, 39.5), (117.6, 38.9), (117.9, 38.75), (116.7, 38.95), (115.9, 39.2)]),
    ("Gao Kaidao", [(114.4, 40.4), (114.4, 42.8), (118.5, 43.2), (119.5, 41.6), (119.9, 40.6), (120.2, 39.6), (118.0, 38.6), (117.0, 39.5), (117.0, 40.3), (116.6, 40.9)]),
    ("Luo Yi", [(119.5, 41.6), (118.5, 43.2), (125.0, 44.0), (125.0, 42.0), (122.0, 40.4), (120.2, 39.6), (119.9, 40.6)]),  # Yingzhou, held with Youzhou
    ("Shandong commanders", [(115.3, 35.6), (116.0, 36.1), (116.7, 36.7), (117.2, 37.4), (118.3, 38.0), (121.0, 39.0), (123.5, 37.8), (120.5, 35.0), (117.9, 35.0),
                             (117.3, 34.8), (116.3, 34.9), (115.8, 35.0)]),
    ("Li Zitong", [(118.7, 32.25), (118.5, 33.0), (118.7, 33.9), (119.7, 34.4), (122.5, 34.0), (122.5, 31.6), (120.5, 31.98), (119.5, 32.22)]),
    ("Du Fuwei", [(116.0, 32.5), (117.0, 33.3), (118.0, 33.7), (118.7, 33.9), (118.5, 33.0), (118.7, 32.25), (118.4, 31.5), (117.7, 30.9), (116.8, 30.4),
                  (115.9, 30.7), (115.7, 31.6)]),
    ("Shen Faxing", [(118.4, 31.5), (118.7, 32.25), (119.5, 32.22), (120.5, 31.98), (122.5, 31.6), (122.5, 30.5), (120.9, 30.5), (119.9, 30.6), (119.2, 31.2)]),
    ("Wang Hua", [(116.3, 29.8), (117.3, 30.5), (117.7, 30.9), (118.4, 31.5), (119.2, 31.2), (119.9, 30.6), (120.9, 30.5), (120.4, 29.6), (120.2, 28.7),
                  (118.9, 28.6), (117.6, 28.6), (116.6, 28.6)]),
    ("Xiao Xian", [(108.0, 27.8), (109.0, 28.8), (109.8, 30.3), (110.1, 31.2), (110.9, 31.6), (111.9, 31.6), (112.9, 31.7), (113.6, 31.0), (114.6, 30.3), (115.8, 29.9),
                   (115.6, 28.9), (114.2, 28.7), (113.9, 27.6), (113.9, 26.3), (112.9, 25.2), (112.0, 24.6), (111.5, 23.8), (111.0, 22.6), (110.0, 21.8),
                   (109.5, 21.2), (108.0, 20.5), (109.0, 17.0), (103.5, 17.0), (103.5, 23.2), (106.0, 23.2), (106.6, 26.2)]),
    ("Lin Shihong", [(115.6, 28.9), (115.8, 29.9), (116.3, 29.8), (116.6, 28.6), (117.6, 28.6), (117.2, 27.6), (116.5, 26.4), (116.2, 25.2), (116.9, 24.2), (117.2, 23.4),
                     (115.0, 22.3), (114.3, 23.2), (113.9, 23.9), (112.9, 25.2), (113.9, 26.3), (113.9, 27.6), (114.2, 28.7)]),
    ("Feng Ang", [(108.0, 17.8), (108.0, 20.5), (109.5, 21.2), (110.0, 21.8), (111.0, 22.6), (111.5, 23.8), (112.0, 24.6), (112.9, 25.2), (113.9, 23.9), (114.3, 23.2),
                  (115.0, 22.3), (112.0, 17.8)]),
    ("Tang Empire", [(90.0, 42.0), (90.0, 32.0), (99.0, 25.0), (104.0, 25.5), (106.6, 26.2), (108.0, 27.8), (109.0, 28.8), (109.8, 30.3), (110.1, 31.2), (110.9, 31.6),
                     (111.9, 31.6), (111.5, 32.2), (112.0, 33.0), (111.9, 33.9), (112.0, 34.85), (113.0, 34.9), (113.75, 35.0), (113.75, 35.2), (113.6, 36.2), (113.4, 37.2),
                     (112.0, 38.0), (111.7, 40.4), (111.4, 42.6), (100.0, 44.0)]),
]
CUT += [((619,), "Other warlords", a, n) for n, a in WARLORDS_619]
CUT += [((619,), "Other warlords", rect(103, 16, 107.5, 25.3), "Xiao Xian"), ((619,), "Other warlords", rect(98, 22, 107.5, 27.5), "Tang Empire")]
ASSIGN += [((619,), VAN_XUAN, "Xiao Xian", ())]
for n in ("Luo Yi", "Shandong commanders", "Du Fuwei"):
    OVERLORD_FIXES[n] = [(always, "Tang Empire")]  # they had taken Tang titles and kept their armies

# 630: after the fall of the Eastern Türks in the spring. South of the Gobi their tribes were put under the Dingxiang and Yunzhong
# commands; the Xueyantuo ruled north of it. Tibet, blank in the 600 layer, had just been united under Songtsen Gampo
YARLUNG_630 = [(86.5, 28.4), (86.8, 30.6), (89.5, 32.2), (93.5, 32.6), (96.8, 31.2), (96.2, 29.4), (94.0, 28.4), (91.5, 27.9), (89.0, 28.0)]
ZHANGZHUNG_630 = [(78.6, 32.4), (79.6, 34.4), (83.0, 34.6), (87.0, 33.6), (89.5, 32.2), (86.8, 30.6), (86.5, 28.4), (84.0, 29.2), (81.2, 30.4)]
CUT += [
    ((630,), "Eastern Turkic Khaganate", SONGMO_RAOLE, "Khitan and Kumo Xi tribes"),
    ((630,), "Eastern Turkic Khaganate", CHANYU, "Dingxiang and Yunzhong Commands"),
    ((630,), "Eastern Turkic Khaganate", KHINGAN_E, "Tungus"),
    ((630,), "Eastern Turkic Khaganate", rect(118.4, 40, 130, 47), "Tungus"),
    ((630,), "Eastern Turkic Khaganate", rect(92, 38, 100.6, 41.6), "Dingxiang and Yunzhong Commands"),
    ((630,), "Eastern Turkic Khaganate", WORLD, "Xueyantuo Khaganate"),
]
ASSIGN += [((630,), SONGMO_RAOLE, "Khitan and Kumo Xi tribes", ()), ((630,), YARLUNG_630, "Tibetan Empire", ()), ((630,), ZHANGZHUNG_630, "Zhangzhung Kingdom", ())]
PEOPLES |= {"Khitan and Kumo Xi tribes"}
OVERLORD_FIXES["Khitan and Kumo Xi tribes"] = OVERLORD_FIXES["Dingxiang and Yunzhong Commands"] = [(lambda y: y == 630, "Tang Empire")]

# 1400-1449: India after Timur's raid; the source still has the Delhi sultanate of the 1330s
INDIA_1400 = [
    ("Vijayanagara", [(73.8, 16.2), (76.5, 16.3), (78.5, 16.2), (80.8, 15.9), (81.0, 7.9), (75.5, 7.9), (73.5, 13.0)]),
    ("Bahmani Sultanate", [(72.4, 19.6), (73.8, 20.4), (76.3, 21.0), (79.3, 20.8), (80.2, 19.2), (80.3, 16.0), (78.5, 16.2), (76.5, 16.3), (73.0, 16.2)]),
    ("Gujarat Sultanate", [(68.0, 20.0), (68.0, 24.4), (71.5, 24.5), (73.5, 24.3), (74.2, 23.0), (74.0, 21.3), (73.8, 20.4), (72.4, 19.6)]),
    ("Malwa Sultanate", [(74.0, 21.3), (74.2, 23.0), (74.4, 24.3), (76.0, 25.0), (78.5, 24.7), (79.4, 23.3), (78.6, 21.9), (76.3, 21.0)]),
    ("Jaunpur Sultanate", [(79.6, 27.4), (80.8, 28.6), (84.8, 27.4), (87.8, 26.6), (87.0, 25.0), (84.8, 24.5), (82.0, 24.3), (79.6, 25.6)]),
    ("Sultanate of Delhi ", [(72.0, 30.0), (73.6, 33.0), (76.5, 32.2), (78.6, 30.8), (80.8, 28.6), (79.6, 27.4), (79.0, 26.3), (76.5, 27.2), (75.0, 28.4)]),
    ("Sindh", [(66.0, 23.4), (66.0, 28.4), (69.8, 28.6), (71.0, 26.0), (70.4, 24.45), (68.0, 24.4)]),
]
INDIA_YEARS = (1400, 1420, 1449)
CUT += [(INDIA_YEARS, "Sultanate of Delhi", a, n) for n, a in INDIA_1400]
CUT += [(INDIA_YEARS, "Sultanate of Delhi", rect(79.0, 20.5, 88, 24.6), "minor Hindu kingdoms"), (INDIA_YEARS, "Sultanate of Delhi", rect(62, 28.6, 74, 36), "Sultanate of Delhi "),
        (INDIA_YEARS, "Sultanate of Delhi", WORLD, "Rajput kingdoms"), (INDIA_YEARS, "Sultanate of Delhi ", WORLD, "Sultanate of Delhi")]
CUT += [(INDIA_YEARS, n, WORLD, "Vijayanagara") for n in ("Chola Empire", "Pandya state")]
PEGU_1400 = [(93.5, 15.0), (94.0, 18.2), (95.4, 18.9), (97.2, 18.9), (97.7, 17.0), (98.8, 15.0)]  # Hanthawaddy
CUT += [(INDIA_YEARS, "Ava", PEGU_1400, "Pegu")]

# 1420: Jiaozhi (northern Vietnam) a Ming province from 1407 to 1427; the Nurgan commission on the Amur (1409-1434) and the
# guards west of Jiayuguan and at Hami (1375-1408), whose chiefs held Ming titles, in the Ming's paler shade
# 1449: the autumn of Tumu: Esen's Oirats masters of Mongolia over a khan of their own making, Vietnam independent since 1428
CUT += [
    *[((1420,), n, WORLD, "Ming Chinese Empire") for n in ("Đại Ngu", "Đại Việt")],
    ((1420,), "Jurchens", WORLD, "Nurgan Commission"),
    ((1420, 1449), "Mongols", WORLD, "Western Guards"),
    ((1420, 1449), "Northern Yuan", [(86, 44.6), (99, 44.6), (102, 47), (102, 53), (86, 53)], "Oirat Confederation"),
    ((1449,), "Đại Ngu", WORLD, "Đại Việt"),
    ((1449,), "Khmer Empire", WORLD, "Cambodia"),  # Angkor was given up after 1431
    ((1449,), "Sukhothai", WORLD, "Ayutthaya"),  # annexed in 1438
]
ASSIGN += [
    ((1420,), VN_NORTH, "Ming Chinese Empire", {"Lan Xang"}),
    ((1449,), VN_NORTH, "Đại Việt", {"Lan Xang"}),
    ((1420,), YANBIAN, "Nurgan Commission", ()),
    ((1420,), KUMUL, "Western Guards", ()),
    ((1449,), KUMUL, "Oirat Confederation", ()),
    ((1449,), TUMEN_S, "Korea", ()),  # the Four Commanderies and Six Forts, 1433-1449
]
OVERLORD_FIXES["Nurgan Commission"] = OVERLORD_FIXES["Western Guards"] = [(always, "Ming Chinese Empire")]
OVERLORD_FIXES["Northern Yuan"].insert(0, (lambda y: y == 1449, "Oirat Confederation"))

# 1759: the Dzungars destroyed (1755-1757) and the Tarim oases taken; from the 1783 layer, set back a generation
for old, new in (("India", "Nizam's Dominions"), ("Golconda", "Nizam's Dominions"), ("Assam", "Bhutan"), ("Mahratta states", "Rajputs"), ("Lahore", "Afghanistan"),
                 ("Multan", "Afghanistan"), ("Sind", "Sindh"), ("Japan", "Tokugawa shogunate"), ("Rattanakosin Kingdom", "Ayutthaya"), ("Nepal", "Himalayan hill states")):
    RENAMES.setdefault(old, []).insert(0, (lambda y: y == 1759, new))
LAOS_1759 = [(101.0, 21.6), (102.2, 22.6), (103.4, 21.6), (104.2, 20.7), (104.8, 19.4), (105.8, 18.0), (107.0, 16.5), (107.6, 14.6), (105.4, 14.0), (104.5, 14.5), (102.5, 16.5),
             (101.0, 18.0), (100.4, 19.5)]
CUT += [
    ((1759,), "Ayutthaya", rect(97, 21, 101.5, 24.5), "Burma"),
    ((1759,), "Ayutthaya", LAOS_1759, "Laotian states"),
    ((1759,), "Ayutthaya", LAN_NA, "Lan Na"),
]
ASSIGN += [((1759,), HAINAN_ISLAND, "Qing Empire", ()), ((1759,), NEPAL, "Nepal", ())]
OVERLORD_FIXES["Lan Na"] = [(lambda y: y == 1759, "Burma")]
OVERLORD_FIXES["Bengal"] = [(always, "")]
OVERLORD_FIXES["Nizam's Dominions"] = [(lambda y: y == 1759, "")]

# Blank gaps along the northern frontier of the same layers, filled without touching anyone's land: the bend of the Yellow River
# above Xining (the Tuyuhun's; the Sui's in 610), the lower Heihe north of Zhangye (the dynasty's), the edge of the steppe
# north of the Yin and Yan mountains (the nomads') and a strip north of Koguryo
NORTH_GAPS = [(100.0, 35.2), (100.0, 37.8), (101.9, 37.8), (101.9, 35.2)], [(97.7, 39.5), (97.7, 41.1), (101.2, 41.1), (101.2, 39.5)], \
    [(110.5, 40.4), (110.5, 42.3), (119.1, 42.3), (119.1, 40.4)], [(123.8, 42.2), (123.8, 43.1), (125.7, 43.1), (125.7, 42.2)], \
    [(92.9, 40.8), (92.9, 42.0), (94.0, 42.0), (94.0, 40.8)]
for _y, _west, _dyn, _steppe in ((540, "Tuyuhun", "Western Wei", "Ruanruan"), (560, "Tuyuhun", "Northern Zhou", "Göktürks"), (580, "Tuyuhun", "Northern Zhou", "Göktürks"),
                                 (589, "Tuyuhun", "Sui Empire", "Eastern Turkic Khaganate"), (610, "Sui Empire", "Sui Empire", "Eastern Turkic Khaganate"),
                                 (619, "Tuyuhun", "Tang Empire", "Eastern Turkic Khaganate"), (630, "Tuyuhun", "Tang Empire", "Dingxiang and Yunzhong Commands")):
    _keep = {"Tuyuhun", "Western Wei", "Eastern Wei", "Northern Zhou", "Northern Qi", "Sui Empire", "Tang Empire", "Ruanruan", "Göktürks", "Eastern Turkic Khaganate",
             "Western Gokturk Khaganate", "Dingxiang and Yunzhong Commands", "Khitan and Kumo Xi tribes", "Liu Wuzhou", "Luo Yi", "Gao Kaidao", "Koguryo", "Tungus"}
    ASSIGN += [((_y,), a, n, _keep) for a, n in zip(NORTH_GAPS, (_west, _dyn, _steppe, "Koguryo"))]
ASSIGN += [((610,), NORTH_GAPS[4], "Sui Empire", {"Western Gokturk Khaganate", "Eastern Turkic Khaganate"})]


def as_in(old, *new):
    """the CUT, SPLIT and ASSIGN rules of the snapshot `old` also hold for the snapshots `new`"""
    for table in (CUT, SPLIT, ASSIGN):
        table[:] = [((*r[0], *new), *r[1:]) if old in r[0] else r for r in table]


# 111, 127, 177: the Later Han after the pull-back of 107. The Western Regions, given up that year, fell back under the Northern
# Xiongnu; in 111 the rising of the Xianling Qiang under Dianling, who called himself Son of Heaven at Beidi, made the court move the
# seats of Longxi, Anding, Beidi and Shang inland. Ban Yong brought the Tarim back in 123-127 as Chief Clerk (no Protector was
# named again). By 177 Tanshihuai had united the Xianbei from Liaodong to the Wusun. The edges in the steppe are guesses
as_in(100, 111, 127, 177)
XIANLING = [(103.0, 35.3), (102.5, 36.2), (103.2, 37.0), (104.5, 37.1), (105.2, 38.0), (105.8, 39.0), (106.7, 39.0), (107.6, 38.1), (108.7, 37.5), (109.3, 37.0),
            (108.7, 36.2), (107.9, 35.6), (106.9, 35.2), (105.8, 35.15), (104.6, 35.0)]
N_XIONGNU = [(84.5, 43.7), (84.0, 45.6), (86.0, 48.5), (90.0, 50.0), (96.0, 50.0), (98.0, 49.5), (98.0, 42.6), (95.5, 42.6), (92.6, 42.9), (90.0, 43.5), (87.0, 43.4)]
XIANBEI_177 = [(88.0, 44.4), (88.5, 48.5), (95.0, 51.0), (110.0, 51.5), (120.0, 51.5), (125.0, 48.5), (124.5, 44.5), (122.0, 42.6), (118.0, 41.8), (114.0, 41.7), (111.5, 41.4),
               (107.5, 41.6), (104.0, 42.0), (101.0, 42.0), (96.5, 42.2), (93.0, 43.4), (90.5, 44.0)]
KUSHAN_INDIA = [(69.0, 33.5), (73.0, 34.6), (76.0, 33.0), (78.5, 30.8), (81.0, 28.4), (83.5, 27.0), (83.2, 25.1), (80.0, 25.2), (77.5, 26.0), (75.0, 27.4), (72.5, 28.4), (70.0, 28.0)]
ASSIGN += [
    ((111,), TARIM, "Western Regions oasis states", {"Han"}),
    ((111, 127), N_XIONGNU, "Northern Xiongnu", {"Han", "Wusun", "Western Regions oasis states", "Protectorate of the Western Regions"}),
    ((111,), XIANLING, "Xianling Qiang", {"Southern Xiongnu"}),
    ((127, 177), TARIM, "Chief Clerk of the Western Regions", {"Han", "Northern Xiongnu"}),
    ((127, 177), KUSHAN_INDIA, "Kushan Empire", ()),  # the Rabatak inscription: Kanishka's rule reached the middle Ganges in his first year
    ((177,), XIANBEI_177, "Xianbei confederation", {"Han", "Buyeo", "Koguryo", "Wusun", "Chief Clerk of the Western Regions"}),
]
CUT += [((177,), "Xianbei", WORLD, "Xianbei confederation")]
ASSIGN += [((177,), XIANBEI, "Xianbei confederation", {"Han", "Southern Xiongnu", "Koguryo", "Buyeo"})]
IDENTITY_GROUPS["Protectorate of the Western Regions"] = ["Protectorate of the Western Regions", "Chief Clerk of the Western Regions"]
LINEAGE_NAMES["steppe"] += ["Northern Xiongnu", "Xianbei confederation"]
OVERLORD_FIXES["Chief Clerk of the Western Regions"] = [(always, "Han")]
OVERLORD_FIXES["Western Regions oasis states"] = [(lambda y: y == 111, "Northern Xiongnu")]

# 763, 800, 819, 851, 900: the Tang after An Lushan. The western border follows the line sworn at Qingshui in 783 (the Liupan and Long
# mountains, the Western Hills of Sichuan, the Dadu); the source drew it through Chengdu. The provinces that named their own governors
# and kept their taxes are drawn in the Tang's paler shade: the four given to An's generals in 763; five in 800; none in 819, when
# Emperor Xianzong had brought the last of them back; the three of Hebei, lost again in 821-822, in 851; nearly all in 900.
as_in(800, 763, 819, 851)
LONGYOU_763 = [(101.5, 35.0), (101.5, 36.4), (103.0, 36.5), (104.2, 36.9), (105.2, 37.0), (105.9, 36.7), (106.4, 36.4), (106.6, 35.6), (106.65, 35.1), (106.2, 34.7), (106.25, 34.1),
               (105.7, 33.7), (105.2, 33.2), (104.6, 32.7), (103.9, 32.2), (101.5, 32.0)]
LONGYOU_800 = [(101.5, 38.0), (104.3, 38.4), (105.0, 37.4), *LONGYOU_763[5:]]
LONGYOU_851 = [(101.5, 38.0), (104.3, 38.4), (104.9, 37.7), (105.2, 37.0), (105.6, 36.2), (105.5, 35.5), (105.1, 35.0), (104.9, 34.4), (104.5, 33.7), (103.9, 33.4), (103.7, 32.9),
               (103.9, 32.4), (101.5, 32.0)]  # Qin, Yuan, Anle and seven passes came back in 849
JIANNAN_763 = [(105.0, 32.7), (104.6, 32.7), (103.9, 32.2), (103.5, 31.6), (103.1, 31.0), (102.7, 30.5), (102.3, 29.9), (102.3, 29.3), (103.0, 29.1), (103.6, 28.6), (104.0, 28.0),
               (104.3, 27.0), (105.0, 27.0)]
JIANNAN_800 = [*JIANNAN_763[:7], (102.1, 29.2), (101.8, 28.4), (101.5, 27.5), (101.4, 27.2), (102.2, 26.7), (103.0, 26.5), (104.6, 26.4), (105.0, 27.0)]  # with Xizhou
JIANNAN_851 = [(105.0, 32.7), (103.9, 32.4), (103.3, 31.9), (102.9, 31.4), *JIANNAN_800[4:]]  # with Weizhou, handed over in 849
YINGZHOU = [(118.0, 42.2), (118.9, 41.0), (119.9, 40.6), (120.5, 40.7), (121.6, 41.0), (122.6, 41.6), (125.4, 41.9), (125.4, 43.3), (122.6, 43.3), (120.0, 42.6)]
WEIBO_763 = [(114.9, 36.1), (115.0, 36.5), (115.3, 36.75), (115.9, 36.9), (116.0, 37.4), (116.0, 38.0), (115.9, 38.6), (116.4, 38.9), (117.0, 38.75), (118.2, 38.6), (118.2, 37.9),
             (117.2, 37.45), (116.6, 36.9), (116.6, 36.6), (116.3, 36.3), (115.7, 35.95)]
WEIBO = [(113.7, 35.2), (113.9, 36.2), (114.2, 36.45), (114.9, 36.5), (115.2, 37.2), (115.75, 37.45), (116.1, 37.3), (116.5, 36.9), (116.6, 36.6), (116.3, 36.3), (115.7, 35.9),
         (115.3, 35.55), (114.6, 35.3)]
XIANGWEI = [(113.7, 35.2), (113.8, 36.2), (113.6, 36.8), (113.7, 37.3), (114.5, 37.35), (115.2, 37.2), (115.75, 37.45), (116.0, 37.4), (115.9, 36.9), (115.3, 36.75), (115.0, 36.5),
            (114.9, 36.1), (115.0, 35.6), (114.6, 35.3)]
CHENGDE_763 = [(113.7, 37.75), (113.8, 38.5), (114.0, 39.1), (114.7, 39.6), (115.5, 39.6), (115.7, 39.2), (115.55, 38.75), (115.9, 38.6), (116.0, 38.0), (115.75, 37.45), (115.2, 37.2),
               (114.5, 37.35)]
CHENGDE_800 = [(113.7, 37.75), (113.8, 38.5), (114.4, 38.75), (115.0, 38.35), (115.6, 38.35), (116.0, 38.15), (116.7, 38.0), (117.6, 38.0), (118.3, 37.8), (117.6, 37.3), (116.6, 37.2),
               (116.1, 37.3), (115.75, 37.45), (115.2, 37.2), (114.5, 37.35)]  # with De and Di
CHENGDE_851 = [*CHENGDE_800[:6], (116.1, 37.75), *CHENGDE_800[12:]]
LULONG_763 = [(115.55, 38.75), (115.7, 39.2), (115.5, 39.6), (114.9, 39.9), (114.6, 40.4), (114.9, 41.2), (117.0, 41.1), (118.9, 41.0), (119.9, 40.6), (120.4, 39.8), (119.0, 38.8),
              (117.0, 38.75), (116.4, 38.9), (115.9, 38.6)]
LULONG = [*LULONG_763[:11], (117.4, 38.7), (116.9, 38.6), (116.7, 38.0), (116.0, 38.15), (115.6, 38.35)]
ZIQING = [(115.1, 35.0), (115.3, 35.55), (115.7, 35.9), (116.3, 36.3), (116.6, 36.6), (116.5, 36.9), (116.6, 37.2), (117.6, 37.3), (118.3, 37.8), (118.9, 38.5), (123.5, 38.5),
          (123.5, 36.0), (120.3, 34.3), (119.0, 34.1), (118.3, 34.4), (117.5, 34.8), (116.6, 34.95), (115.8, 34.85)]
HUAIXI = [(113.4, 32.0), (113.6, 33.2), (114.3, 33.5), (115.0, 33.2), (115.6, 32.7), (115.6, 31.9), (114.9, 31.6), (113.9, 31.7)]
CUT += [((y,), "Tang Empire", a, "Tibetan Empire") for y, a in ((763, LONGYOU_763), (800, LONGYOU_800), (819, LONGYOU_800))]
CUT += [((y,), "Tibetan Empire", a, "Tang Empire") for y, a in ((763, JIANNAN_763), (800, JIANNAN_800), (819, JIANNAN_800))]
CUT += [((y,), "Tang Empire", LONGYOU_851, "Tibet") for y in (851, 900)] + [((851,), "Tibet", JIANNAN_851, "Tang Empire"), ((900,), "Tibet", JIANNAN_763, "Tang Empire")]
CUT += [((763, 800, 819, 851), "Tang Empire", YINGZHOU, "Khitan and Kumo Xi tribes"), ((900,), "Tang Empire", YINGZHOU, "Khitans")]
CUT += [((y,), "Tang Empire", a, n) for y, n, a in (
    (763, "Xiangwei", XIANGWEI), (763, "Weibo", WEIBO_763), (763, "Chengde", CHENGDE_763), (763, "Lulong", LULONG_763),
    (800, "Weibo", WEIBO), (800, "Chengde", CHENGDE_800), (800, "Lulong", LULONG), (800, "Ziqing", ZIQING), (800, "Huaixi", HUAIXI),
    (851, "Weibo", WEIBO), (851, "Chengde", CHENGDE_851), (851, "Lulong", LULONG))]
ASSIGN += [((763, 800, 819, 851), SONGMO_RAOLE, "Khitan and Kumo Xi tribes", ())]
OVERLORD_FIXES["Khitan and Kumo Xi tribes"].append((lambda y: y in (763, 800, 819), "Uyghurs"))  # until 842
OVERLORD_FIXES["Nanzhao"] = [(lambda y: y == 763, "Tibetan Empire")]  # "younger brother" of the tsenpo from 752 to 794
# 763: the Hexi corridor, the Tarim and Beiting were still Tang, cut off; Liangzhou fell in 764, Shazhou about 786, Beiting in 790
ASSIGN += [((763,), a, "Tang Empire", {"Abbasid Caliphate"}) for a in (HEXI_CORRIDOR, WESTERN_REGIONS)]
ASSIGN += [((763, 800, 819, 851, 900), [(120.6, 40.3), (120.5, 40.75), (121.6, 41.05), (122.6, 41.65), (125.4, 41.95), (125.6, 41.0), (123.0, 40.5)], None,
            {"Balhae", "Khitans", "Khitan and Kumo Xi tribes"})]  # east of the Liao, given up with the Andong command
# 819: the Uyghurs had driven the Tibetans from the oases along the Tianshan (the Karabalgasun inscription); the south stayed Tibetan
UYGHUR_TIANSHAN = [(79.0, 41.2), (80.5, 42.2), (83.0, 42.8), (84.0, 44.2), (84.0, 46.7), (91.5, 46.2), (91.5, 45.0), (93.5, 44.2), (94.6, 42.7), (92.0, 41.8), (89.5, 41.6), (86.5, 40.9),
                   (84.0, 40.9), (81.5, 40.7)]
# 851: Zhang Yichao, who drove the Tibetans from Shazhou in 848, sent the registers of eleven prefectures to Chang'an and was made
# governor of Guiyi; drawn as far as Ganzhou and Hami. The Uyghurs who had fled west in 840 held Karashahr and Kucha
GUIYI_851 = [(93.0, 39.4), (92.4, 40.6), (92.4, 42.6), (93.3, 43.3), (94.6, 43.2), (95.6, 42.3), (96.5, 41.0), (98.5, 40.3), (100.5, 39.9), (101.8, 39.2), (101.5, 38.2), (99.5, 38.4),
             (97.3, 39.2), (95.0, 39.1)]
WEST_UYGHUR = [(81.5, 40.9), (82.0, 42.3), (84.5, 43.4), (86.5, 43.4), (88.0, 42.6), (88.0, 41.6), (86.0, 41.0), (84.0, 40.9)]
ASSIGN += [((819,), UYGHUR_TIANSHAN, "Uyghurs", ()), ((851,), WESTERN_REGIONS, None, ()), ((851,), WEST_UYGHUR, "Western Uyghurs", ()), ((851,), KHOTAN, "Khotan", ()),
           ((851,), GUIYI_851, "Guiyi Circuit", ()), ((851,), KYRGYZ, "Yenisei Kirghiz", ())]
OVERLORD_FIXES["Guiyi Circuit"] = [(lambda y: y == 851, "Tang Empire")]
RENAMES["Chen-La"] = [(lambda y: y > 802, "Khmer Empire")]
RENAMES["Pyu state"].insert(0, (lambda y: y == 851, "Pagan"))  # Nanzhao sacked the Pyu capital in 832
# 900: who held what late in the year, after the lines of 910; the darker red is what still took governors from the court
GOVERNORS_900 = [
    ("Hedong", [(113.6, 42.0), (113.5, 40.2), (113.8, 39.3), (114.0, 38.8), (113.8, 38.5), (113.7, 37.75), (113.7, 36.9), (113.8, 36.2), (113.5, 35.6), (112.6, 35.3), (111.6, 35.9),
                *along(YELLOW, (110.45, 36.2), (111.3, 39.5)), (109.5, 40.0), (109.5, 42.0)]),
    ("Weibo", WEIBO), ("Chengde", CHENGDE_763),
    ("Lulong", [(113.5, 40.2), (113.6, 42.0), (118.0, 42.0), *LULONG_763[7:11], (118.7, 38.2), (118.3, 37.8), (117.2, 37.3), (116.5, 36.9), (116.1, 37.3), (115.75, 37.45), (116.0, 38.0),
                (115.9, 38.6), (115.55, 38.75), (115.7, 39.2), (115.5, 39.6), (114.7, 39.6), (114.0, 39.1), (113.8, 39.3)]),
    ("Ziqing", [(116.6, 36.6), (116.5, 36.9), (117.2, 37.3), (118.3, 37.8), (118.9, 38.5), (123.5, 38.5), (123.5, 36.0), (120.3, 35.0), (119.0, 35.3), (118.0, 35.7), (117.2, 36.2)]),
    ("Xuanwu", [(110.9, 34.2), (111.2, 34.85), (112.0, 35.2), (112.6, 35.3), (113.5, 35.6), (113.7, 35.2), (114.6, 35.3), (115.3, 35.55), (115.7, 35.9), (116.3, 36.3), (116.6, 36.6), (117.2, 36.2),
                (118.0, 35.7), (119.0, 35.3), (119.0, 34.9), (118.6, 34.2), (118.0, 33.7), (117.2, 33.3), (116.3, 32.9), (115.4, 32.5), (114.9, 31.8), (113.9, 31.7), (113.3, 32.4), (112.4, 33.0),
                (111.4, 33.6)]),
    ("Huainan", [(120.3, 35.0), (119.0, 35.3), (119.0, 34.9), (118.6, 34.2), (118.0, 33.7), (117.2, 33.3), (116.3, 32.9), (115.4, 32.5), (114.9, 31.8), (115.3, 31.1), (115.8, 30.1), (116.3, 29.9),
                 (117.2, 30.2), (117.6, 29.6), (118.5, 29.4), (119.0, 30.0), (119.2, 30.6), (119.8, 31.2), (120.0, 31.6), (120.6, 32.0), (122.5, 31.85), (122.5, 34.6)]),
    ("Zhenhai", [(120.0, 31.6), (119.8, 31.2), (119.2, 30.6), (119.0, 30.0), (118.5, 29.4), (118.3, 28.5), (118.9, 27.6), (119.6, 27.3), (120.6, 27.1), (123.0, 27.5), (123.0, 31.85), (120.6, 32.0)]),
    ("Fujian", [(118.3, 28.5), (118.9, 27.6), (119.6, 27.3), (120.6, 27.1), (121.0, 25.5), (118.5, 23.3), (117.2, 23.7), (116.8, 24.0), (116.3, 25.3), (116.4, 26.3), (117.0, 27.3), (117.6, 27.9)]),
    ("Jiangxi", [(115.8, 30.1), (116.3, 29.9), (117.2, 30.2), (117.6, 29.6), (118.5, 29.4), (118.3, 28.5), (117.6, 27.9), (117.0, 27.3), (116.4, 26.3), (116.3, 25.3), (115.4, 24.6), (114.3, 24.7),
                 (113.9, 25.5), (114.0, 26.2), (113.9, 27.0), (114.0, 28.0), (113.9, 28.9), (113.8, 29.5), (114.6, 29.4)]),
    ("Hunan", [(113.8, 29.5), (113.9, 28.9), (114.0, 28.0), (113.9, 27.0), (114.0, 26.2), (113.9, 25.5), (113.3, 24.9), (112.2, 24.6), (111.2, 24.2), (110.2, 24.3), (109.5, 25.0), (109.5, 26.2),
               (110.0, 27.2), (110.6, 28.3), (112.2, 28.8), (113.0, 29.4)]),
    ("Jingnan", JINGNAN_950),
    ("Xichuan", [(105.0, 32.6), (106.3, 32.0), (107.3, 31.6), (107.9, 30.8), (108.0, 30.0), (107.6, 29.2), (106.6, 28.4), (105.6, 27.8), (104.4, 27.4), (104.0, 26.8), (101.0, 28.0), (101.0, 32.5),
                 (104.0, 33.0)]),
    ("Fengxiang", [(103.0, 33.4), (104.0, 33.0), (105.0, 32.6), (106.3, 32.0), (107.3, 32.1), (108.3, 32.6), (108.4, 33.2), (108.2, 33.9), (108.2, 34.5), (108.5, 35.2), (108.3, 36.0), (107.2, 36.6),
                   (105.9, 36.7), (104.5, 36.8), (103.5, 35.0)]),
    ("Dingnan", [(107.4, 37.4), (107.4, 38.6), (108.2, 39.6), (109.5, 40.0), *along(YELLOW, (111.3, 39.5), (110.62, 37.5)), (109.6, 37.0), (108.6, 37.1)]),
    ("Other governors", [(107.3, 31.6), (107.3, 32.1), (108.3, 32.6), (108.4, 33.2), (109.5, 33.4), (111.4, 33.6), (112.4, 33.0), (113.3, 32.4), (113.9, 31.7), (114.9, 31.8), (115.3, 31.1), (115.8, 30.1),
                         (114.6, 29.4), (113.8, 29.5), (113.0, 29.4), (112.2, 28.8), (110.6, 28.3), (110.0, 27.2), (109.5, 26.2), (107.0, 26.6), (105.6, 27.8), (106.6, 28.4), (107.6, 29.2),
                         (108.0, 30.0), (107.9, 30.8)]),
    ("Other governors", [(103.0, 36.8), (103.0, 42.0), (109.5, 42.0), (109.5, 40.0), (108.2, 39.6), (107.4, 38.6), (107.4, 37.4), (107.2, 36.6), (105.9, 36.7)]),
]
CUT += [((900,), "Tang Empire", a, n) for n, a in GOVERNORS_900]
# what the lines above leave between two provinces: Xing, Ming and Ci, which Zhu Wen had taken in 898, and strips along the edges
CUT += [((900,), "Tang Empire", rect(113.0, 35.3, 116.0, 37.9), "Xuanwu"), ((900,), "Tang Empire", rect(106.8, 31.4, 108.7, 32.7), "Other governors"), ((900,), "Tang Empire", rect(101.0, 32.0, 106.5, 37.0), "Fengxiang"),
        ((900,), "Tang Empire", rect(106.0, 31.6, 107.2, 32.3), "Fengxiang"), ((900,), "Tang Empire", rect(113.6, 38.8, 114.2, 39.5), "Hedong"),
        ((900,), "Tang Empire", rect(113.5, 35.1, 113.9, 35.45), "Xuanwu"),
        ((763, 800, 851, 900), "Tang Empire", rect(114.9, 40.0, 121.5, 42.6), "Lulong")]
for n in ("Weibo", "Xiangwei", "Chengde", "Lulong", "Ziqing", "Huaixi", "Hedong", "Xuanwu", "Huainan", "Zhenhai", "Fujian", "Jiangxi", "Hunan", "Xichuan", "Fengxiang", "Other governors"):
    OVERLORD_FIXES[n] = [(always, "Tang Empire")]
# the governors of 900 and the states that they or their heirs made of their provinces after 907
IDENTITY_GROUPS.update({"Jin (Hedong)": ["Jin (Hedong)", "Hedong"], "Yan (Youzhou)": ["Yan (Youzhou)", "Lulong"], "Qi (Fengxiang)": ["Qi (Fengxiang)", "Fengxiang"],
                        "Wu (Yang)": ["Wu (Yang)", "Huainan"], "Wuyue": ["Wuyue", "Zhenhai"], "Min": ["Min", "Fujian"], "Ma Chu": ["Ma Chu", "Hunan"],
                        "Former Shu": ["Former Shu", "Xichuan"]})
OVERLORD_FIXES["Jingnan"] = OVERLORD_FIXES["Dingnan"] = [(lambda y: y == 900, "Tang Empire")]

# ---------------------------------------------------------------------------------------------------------------------------
# 119 BC: after Wei Qing and Huo Qubing crossed the Gobi. The Hexi corridor and the Ordos were Han; the south and Korea not yet.
NORTH_GOBI = [(91.5, 43.9), (94.5, 43.2), (98.0, 42.7), (101.0, 42.6), (104.0, 43.0), (107.5, 43.6), (111.0, 44.4), (114.0, 45.2), (117.0, 46.2), (121.0, 47.6)]
SOUTH_OF_GOBI = [*NORTH_GOBI, (123.0, 47.0), (123.0, 41.0), (104.0, 37.0), (96.0, 39.5), (92.0, 42.8)]  # "no royal court south of the desert"
ZANGKE_YULIN = [(104.4, 28.3), (108.5, 28.2), (110.6, 27.0), (111.7, 25.0), (111.7, 22.2), (108.0, 22.2), (104.4, 22.4)]
DAYUAN = [(69.7, 40.0), (70.2, 41.2), (71.5, 41.7), (73.3, 41.2), (73.6, 40.2), (72.2, 39.6), (70.6, 39.5)]  # Ferghana
CUT += [
    ((-119,), "Xiongnu", SOUTH_OF_GOBI, None),
    ((-100,), None, ZANGKE_YULIN, "Han"),  # the commanderies set up in 111 BC on the land of Yelang and of western Nanyue
]
ASSIGN += [
    ((-119,), [(123.9, 36.5), (123.9, 40.2), (126.0, 43.0), (131.0, 43.5), (131.0, 36.5)], None, {"Buyeo"}),
    ((-119,), GOJOSEON, "Gojoseon", {"Han"}),
    ((-119,), [(99.0, 22.0), (99.5, 27.6), (102.1, 28.9), (103.6, 28.95), (104.6, 28.2), (108.5, 28.2), (109.9, 26.4), (108.0, 22.0)], None, ()),
    ((-119,), LINGNAN, "Nan-Yue", ()), ((-119,), AU_LAC, "Nan-Yue", ()),
    ((-119,), [(104.6, 19.8), (106.0, 20.4), (106.6, 19.6), (107.3, 17.6), (108.4, 16.2), (107.8, 15.9), (106.6, 17.0), (105.6, 18.4), (104.8, 19.2)], "Nan-Yue", ()),
    ((-119,), HAINAN_ISLAND, "Hainan", ()),
    ((-119,), DIAN, "Dian", ()), ((-119,), YELANG, "Yelang", ()),
    ((-119,), TARIM, "Western Regions oasis states", {"Han", "Wusun"}),
    *[((y,), DAYUAN, "Dayuan", ()) for y in (-119, -100)],
    # Lingju and the crossing of the Yellow River, which joined the corridor to the rest of the empire
    ((-119, -100), [(102.6, 36.3), (103.2, 37.6), (103.7, 38.6), (104.9, 38.3), (106.0, 37.6), (105.4, 36.0), (104.2, 35.4), (103.0, 35.5)], "Han", ()),
]
OVERLORD_FIXES["Western Regions oasis states"] = [(lambda y: y == -119, "Xiongnu")]  # until the last years of the century
RENAMES["Nan-Yue"].insert(0, (lambda y: y == -119, "Nan-Yue"))
RENAMES["Min-Yue"].insert(0, (lambda y: y == -119, "Min-Yue"))

# 1644: the end of the year. The Qing in Beijing; Li Zicheng (Shun) driven back to Shaanxi; Zhang Xianzhong (Xi) in Sichuan; the
# court of the Prince of Fu at Nanjing behind the Yellow River, which then ran past Xuzhou to the sea south of its present delta
OLD_YELLOW = [(113.6, 34.95), (114.35, 34.92), (115.0, 34.85), (115.7, 34.65), (116.4, 34.6), (117.2, 34.35), (118.0, 34.1), (118.4, 33.9), (119.0, 33.7), (119.6, 34.0),
              (120.4, 34.25), (123.0, 34.5)]
SHUN_SE = [(113.4, 34.2), (113.2, 33.4), (113.8, 32.7), (114.0, 31.9), (113.95, 31.0), (113.4, 30.3), (112.4, 30.0), (111.3, 30.1), (110.6, 30.8)]
SHUN_W = [(110.9, 31.6), (111.0, 32.4), (111.1, 32.95), (110.6, 33.2), (109.9, 33.05), (109.4, 32.5)]  # Yunyang held out for the Ming
DABA = [(110.2, 31.6), (109.6, 32.3), (108.2, 32.4), (106.6, 32.6), (105.5, 32.9), (104.4, 33.0), (103.3, 33.6)]
SHUN_1644 = [(113.6, 34.95), *SHUN_SE, *SHUN_W, *DABA[2:], (101.0, 33.8), (96.5, 38.6), (97.3, 40.3), (98.6, 40.2), (100.5, 39.6), (101.8, 39.0), (103.2, 38.9), (104.3, 37.8),
             (105.4, 38.4), (105.8, 39.2), (106.6, 39.3), (107.0, 38.4), (107.7, 37.7), (109.0, 38.3), (110.0, 38.9), *along(YELLOW, (111.1, 39.4), (110.3, 34.65)),
             (111.2, 34.8), (112.0, 34.85), (112.4, 34.86)]  # the Qing had all of Shanxi by December
XI_1644 = [(101.6, 29.4), (102.2, 31.0), (103.3, 32.4), *DABA[-2::-1], (110.1, 31.0), (109.5, 30.6), (108.4, 30.1), (107.3, 29.3), (106.0, 28.9), (104.6, 28.4), (103.2, 28.5),
           (102.2, 28.9)]
SOUTH_1644 = [*OLD_YELLOW, (123.0, 15.0), (100.0, 15.0), (100.0, 33.75), (103.3, 33.6), *DABA[-2:1:-1], *SHUN_W[::-1], *SHUN_SE[::-1]]
CUT += [((1644,), "Qing Empire", SHUN_1644, "Shun"), ((1644,), "Qing Empire", SOUTH_1644, "Post-Ming Warlords")]
ASSIGN += [((1644,), XI_1644, "Xi (Zhang Xianzhong)", {"Tibet", "Khoshut Khanate"}),
           ((1644,), JIUQUAN, "Shun", {"Khoshut Khanate"})]

# 1860: after the Convention of Peking (14 November), with the Taiping in Suzhou but not yet in Zhejiang. From the layer of 1900, whose
# line on the Amur and Ussuri is that of 1860; the north-west up to Lake Balkhash was ceded in 1864 and comes back from the layer of 1800
UPPER_BURMA = [(94.3, 19.3), (93.6, 21.2), (93.3, 22.5), (94.1, 23.9), (94.6, 25.2), (95.1, 26.3), (96.1, 27.2), (97.3, 27.7), (97.5, 28.8), (99.5, 28.8), (102.0, 24.0), (102.0, 19.3)]
UNNAMED += [((1860,), (121.0, 23.8), "Qing Empire")]
RENAMES["Imperial Japan"] = [(lambda y: y == 1860, "Japan")]
REASSIGN += [
    (1860, "Russian Empire", "Qing Empire", 1800, rect(60, 35, 100, 57)),
    (1860, "Russian Empire", "central Asian khanates", 1800), (1860, "British Raj", "Burma", 1800, UPPER_BURMA),
    (1860, "French Indochina", "Rattanakosin Kingdom", 1800), (1860, "French Indochina", "Cambodia", 1800),
]
KAZAKH_STEPPE = [(60.0, 45.2), (63.0, 45.0), (66.0, 44.4), (68.0, 44.2), (70.0, 43.6), (72.0, 43.3), (75.2, 43.0), (75.2, 45.4), (79.5, 46.4), (81.6, 46.4), (86.0, 48.2), (90.0, 49.0), (90.0, 57.0), (60.0, 57.0)]
SEMIRECHYE = [(73.4, 47.2), (80.5, 47.2), (80.2, 45.6), (79.2, 44.4), (78.2, 43.3), (76.9, 42.95), (75.0, 43.0), (73.4, 42.9)]  # Kopal 1847, Verny 1854
TAIPING_1860 = [(116.6, 30.3), (116.4, 30.9), (116.7, 31.6), (117.0, 32.1), (118.0, 32.45), (118.9, 32.45), (119.2, 32.12), (119.6, 32.0), (120.2, 32.05), (120.8, 31.9), (121.3, 31.6),
                (121.15, 31.2), (120.95, 30.75), (120.6, 30.6), (120.4, 30.9), (119.9, 31.1), (119.6, 30.7), (118.9, 30.4), (118.6, 29.7), (118.1, 29.6), (117.8, 30.1), (117.3, 30.25)]
CUT += [
    ((1860,), "central Asian khanates", [(73.9, 40.2), (73.9, 43.0), (77.0, 43.0), (76.5, 40.0)], "Qing Empire"),  # the western limit of 1800
    ((1860,), "Russian Empire", rect(60.0, 35.0, 75.2, 42.0), "central Asian khanates"),  # Bukhara, down to the Amu Darya
    ((1860,), "central Asian khanates", KAZAKH_STEPPE, "Russian Empire"), ((1860,), "Qing Empire", SEMIRECHYE, "Russian Empire"),
    ((1860,), "French Indochina", SAYABOURY, "Rattanakosin Kingdom"), ((1860,), "French Indochina", BATTAMBANG, "Rattanakosin Kingdom"),
    ((1860,), "French Indochina", WORLD, "Vietnam"),  # the French had only just come back to Saigon
    ((1860,), "Rattanakosin Kingdom", rect(97, 21, 101.5, 24.5), "Burma"),
    ((1860,), "British Raj", ARUNACHAL, "Qing Empire"), ((1860,), "India", WORLD, "Persia"), ((1860,), "Hong Kong", WORLD, "Qing Empire"),
    ((1860,), "Russian Empire", rect(141.6, 45.7, 145.5, 54.6), None),  # Sakhalin, held in common with Japan from 1855 to 1875
    ((1860,), "Qing Empire", TAIPING_1860, "Taiping Heavenly Kingdom"),
]
ASSIGN += [((1860,), RYUKYU, "Ryukyu Kingdom", ()), ((1860,), rect(128.4, 30.1, 131.3, 33.4), "Japan", ()), ((1860,), TAIWAN, "Qing Empire", ())]

# after an independent check of the three maps
MINYUE = [(116.2, 24.9), (116.0, 25.9), (116.5, 26.5), (116.7, 27.0), (117.1, 27.5), (117.6, 27.9), (118.4, 28.2), (118.8, 27.9), (119.3, 27.5), (120.0, 27.25), (120.9, 27.1), (120.9, 25.0),
          (118.6, 23.9), (117.4, 23.6), (117.0, 24.2)]  # Fujian: the Wuyi range in the west, Dongye (Fuzhou) on the coast
HINDU_KUSH = [(66.0, 34.4), (67.5, 34.7), (68.8, 35.3), (70.0, 35.7), (71.3, 36.2), (72.5, 36.8), (73.8, 36.9), (75.0, 37.0)]
SHAN_S = [(97.0, 18.6), (97.6, 18.6), (97.8, 19.6), (98.2, 19.75), (98.9, 19.75), (99.1, 20.1), (99.5, 20.35), (100.1, 20.4), (100.1, 21.2), (97.0, 21.2)]  # Burma's side of the Thai border
CUT += [
    ((-119,), "Min-Yue", WORLD, "Han"), ((-200,), "Min-Yue", rect(112, 24.8, 116.0, 29), "Han"),
    # the Yuezhi were north of the Hindu Kush; Kabul, Gandhara and the Punjab were the Indo-Greeks'
    ((-119, -100), "Yuezhi", [*HINDU_KUSH, (75.2, 34.5), (76.0, 33.0), (76.6, 31.5), (75.5, 30.3), (73.5, 29.5), (71.5, 29.0), (70.2, 30.5), (69.5, 32.0), (67.5, 32.8), (66.0, 33.5)],
     "Indo-Greek kingdoms"),
    ((-119, -100), "Yuezhi", [(60.0, 34.4), *HINDU_KUSH, (80.0, 37.0), (80.0, 15.0), (60.0, 15.0)], None),
    # the Mughals had annexed Ahmadnagar in 1636, Bijapur Bidar in 1619
    ((1644, 1650, 1676), "Ahmadnagar", WORLD, "Mughal Empire"), ((1644, 1650, 1676), "Bidar", WORLD, "Bijapur"),
    # Siam held Battambang and Siem Reap from 1795, and by 1860 the north bank up to Stung Treng
    ((1800, 1860), "Cambodia", BATTAMBANG, "Rattanakosin Kingdom"),
    ((1860,), "Cambodia", [(103.5, 13.6), (105.0, 13.5), (106.9, 13.4), (107.8, 14.0), (107.8, 15.0), (103.5, 15.0)], "Rattanakosin Kingdom"),
    ((1800, 1860), "Rattanakosin Kingdom", SHAN_S, "Burma"), ((1895, 1900), "Rattanakosin Kingdom", SHAN_S, "British Raj"),
    ((1860,), "Vietnam", rect(105.5, 13.8, 106.95, 14.65), "Rattanakosin Kingdom"),
    # Baluchistan: the Khanate of Kalat came under Britain in 1876
    ((1860,), "British Raj", [(60.0, 24.0), (66.7, 24.8), (67.0, 26.2), (67.6, 27.5), (68.3, 28.4), (69.4, 28.7), (69.3, 29.6), (68.0, 30.5), (66.6, 30.7), (66.3, 29.9), (62.5, 29.5), (60.0, 29.6)],
     "Khanate of Kalat"),
]
ASSIGN += [((-119,), MINYUE, "Min-Yue", {"Nan-Yue"})]

# --- after checking the owner of some 200 towns on every snapshot against histories of each place (December 2026) ---
KASHMIR_W = [(72.0, 32.6), (72.0, 35.6), (75.0, 35.4), (75.7, 34.5), (75.7, 33.4), (75.2, 32.6)]
BHUTAN = [(88.7, 26.6), (88.8, 27.6), (89.4, 28.2), (90.6, 28.2), (91.7, 27.95), (92.2, 26.8), (91.0, 26.7), (89.8, 26.65)]
LIAO_PLAIN = [(121.6, 40.9), (121.9, 41.9), (122.8, 42.4), (124.1, 42.4), (124.6, 41.6), (124.4, 40.6), (123.0, 40.3)]  # Shenyang, in the commandery of Liaodong
LIAODONG_KOG = [(121.0, 38.4), (121.0, 39.6), (122.0, 40.5), (122.2, 41.2), (122.7, 42.2), (123.6, 43.1), (126.0, 43.1), (127.0, 41.0), (126.0, 39.2), (124.0, 38.4)]
YALU_S = [(124.0, 39.4), (124.4, 40.2), (125.2, 40.9), (126.4, 41.4), (128.6, 41.4), (128.6, 39.4)]
NINGXIA = [(105.0, 36.9), (105.1, 37.6), (105.6, 38.3), (105.9, 39.1), (106.6, 39.3), (106.9, 38.6), (107.3, 37.9), (107.4, 37.3), (107.0, 36.8)]
RINAN = [(104.6, 19.8), (106.0, 20.4), (106.6, 19.6), (107.3, 17.6), (108.4, 16.2), (107.8, 15.9), (106.6, 17.0), (105.6, 18.4), (104.8, 19.2)]
LINYI_360 = [(105.6, 18.0), (106.6, 18.05), (107.8, 17.2), (108.7, 16.3), (109.6, 14.0), (108.8, 13.4), (107.8, 14.6), (106.9, 16.2)]  # from the Hoành Sơn pass
CAMBODIA = [(102.3, 14.2), (104.5, 14.9), (105.9, 14.9), (107.2, 13.8), (107.3, 12.2), (107.7, 11.5), (107.7, 10.3), (107.0, 7.9), (103.6, 7.9), (102.2, 11.6)]
XIONGNU_E = [(116.2, 41.6), (116.2, 43.6), (118.2, 45.0), (121.0, 45.2), (121.8, 43.8), (121.0, 42.4), (119.4, 41.5), (117.6, 41.3)]  # the upper Liao: the Yuwen, then the Kumo Xi and Khitans
SHAZHOU = [(92.9, 38.6), (92.9, 42.0), (97.9, 42.0), (97.7, 40.2), (97.4, 39.3), (97.2, 38.6)]
LIANGZHOU = [(101.7, 37.0), (101.5, 38.2), (101.8, 39.3), (103.0, 39.7), (104.4, 39.0), (104.8, 37.8), (104.2, 36.9), (102.6, 36.8)]
TAO_MIN = [(100.8, 33.6), (100.8, 35.4), (104.2, 35.5), (104.8, 35.1), (104.75, 34.6), (104.4, 34.1), (103.8, 33.6)]  # Tao, Min, He and Xi prefectures
QINZHOU = [(104.75, 34.6), (104.8, 35.1), (105.5, 35.25), (106.4, 35.05), (107.0, 34.6), (107.0, 33.9), (106.0, 33.3), (105.0, 33.1), (104.4, 33.4), (104.4, 34.1)]
TIANDE_ZHENWU = [(105.6, 39.9), (105.6, 41.5), (109.0, 41.6), (112.0, 41.4), (113.6, 41.1), (113.6, 39.4), (110.0, 39.4)]
TRANSOXIANA = [(62.0, 38.4), (62.0, 42.4), (66.0, 43.4), (69.0, 43.2), (71.0, 42.2), (73.4, 41.2), (73.6, 40.0), (72.4, 38.6), (71.5, 37.0), (68.0, 36.9), (65.0, 37.3), (63.4, 38.4)]
CHU_ILI = [(69.0, 43.2), (71.0, 42.2), (73.4, 41.2), (73.0, 39.4), (73.5, 39.0), (75.0, 40.6), (78.0, 41.8), (80.5, 42.2), (82.0, 43.4), (80.5, 45.4), (77.0, 45.8), (73.0, 45.2), (70.0, 44.2)]
SOUTH_OF_OXUS = [(60.0, 31.0), (63.5, 31.5), *HINDU_KUSH[:7], (74.0, 39.0), (70.0, 42.0), (60.0, 42.0)]  # Merv, Herat, Balkh
MAURYAN_WEST = [*HINDU_KUSH, (80.0, 37.0), (80.0, 15.0), (60.0, 15.0), (60.0, 31.0), (64.0, 32.6)]  # what Seleucus ceded about 303 BC
BIHAR_1600 = [(83.0, 23.6), (83.0, 27.2), (84.8, 27.5), (88.0, 26.6), (88.8, 25.4), (88.6, 24.0), (88.9, 21.4), (87.0, 21.0), (85.0, 19.6), (84.0, 20.4), (85.0, 22.4)]
BHATI_1600 = [(88.6, 24.0), (88.8, 25.4), (90.0, 25.4), (92.2, 25.0), (92.2, 23.8), (91.2, 22.4), (91.0, 21.4), (88.9, 21.4)]  # Isa Khan and the twelve chiefs
GUJARAT_SIND_1600 = [(66.6, 23.0), (67.4, 27.6), (69.8, 29.4), (70.4, 26.6), (70.6, 24.6), (73.2, 23.6), (75.8, 24.4), (78.2, 24.2), (80.6, 24.2), (80.0, 22.6), (76.0, 21.6), (73.8, 21.2), (72.6, 20.2),
                     (68.4, 20.2)]
EZO = [(138.0, 42.3), (140.4, 42.3), (141.2, 42.2), (143.2, 41.6), (147.8, 43.0), (147.8, 45.0), (144.6, 44.7), (142.4, 45.7), (138.0, 45.7)]  # Hokkaido north of the Matsumae domain
BAIKAL_1676 = [(101.0, 51.8), (103.5, 51.6), (105.8, 50.9), (108.0, 50.6), (111.0, 50.7), (115.0, 51.0), (119.0, 51.5), (121.4, 53.0), (122.0, 58.0), (100.0, 58.0)]  # Selenginsk 1665, Nerchinsk 1658
WEST_MONGOLIA = [(90.4, 45.6), (89.6, 47.6), (87.8, 49.0), (88.5, 51.5), (100.0, 53.0), (100.0, 45.0)]  # east of the Altai
FERGHANA_1500 = [(63.0, 37.0), (63.0, 41.2), (67.8, 41.2), (69.2, 40.7), (70.6, 41.6), (73.4, 41.3), (73.8, 39.8), (72.0, 39.2), (72.0, 36.0), (68.0, 35.0)]
LAOS_W = [(99.5, 23.0), (102.9, 22.4), (103.5, 21.4), (104.3, 20.7), (104.9, 19.4), (105.7, 18.1), (106.3, 17.2), (105.5, 14.0), (99.5, 14.0)]  # west of the Annamite range

PEOPLES |= {"Yuwen Xianbei", "Southwestern Yi"}
RENAMES.setdefault("Champa", []).insert(0, (lambda y: 439 <= y < 658, "Linyi"))  # the name Champa is first attested in 658
RENAMES.setdefault("Buwayhid Emirates", []).insert(0, (lambda y: y in (1100, 1142), "Seljuk Empire"))  # the Buyids fell in 1055-1062
OVERLORD_FIXES["Nepal"] = [(lambda y: y in (669, 700), "Tibetan Empire")]  # the Licchavi kings, from 641 to the early 8th century

CUT += [
    # 300-200 BC: the Mauryas south of the Hindu Kush; no "Thai" in Burma or the Himalayas yet, no Dingling in Manchuria
    ((-300, -260), "Seleucid Kingdom", MAURYAN_WEST, "Mauryan Empire"),
    ((-221, -200), "Thai", rect(78, 25.5, 93, 32), "Proto-Tibetan cultures"), ((-221, -200), "Thai", rect(97.5, 21.8, 112, 30.5), "Southwestern Yi"), ((-221, -200), "Thai", WORLD, "Mon-Khmer"),
    ((-221, -200), "Bactria", TARIM, "Western Regions oasis states"), ((-100,), "Yuezhi", TARIM, "Western Regions oasis states"),
    ((-221,), "Dingling", EAST_OF_KHINGAN, "Sushen"), ((-221,), "Dingling", rect(102.5, 36.5, 107, 42.5), "Xiongnu"),
    ((-221, -200), "Tungus", KOREA_S, "Paleo-Koreans"), ((-221, -200), "Tungus", WORLD, "Sushen"),
    ((-1,), "Koguryo", KOREA_S, "Samhan"),
    # 910-1142: the Samanids to 999, then the Karakhanids north of the Oxus and the Ghaznavids south of it; the Seljuks took Khorasan in 1040
    ((910, 926, 938, 950, 958, 970), "Ghaznavid Emirate", WORLD, "Samanid Empire"), ((1100, 1142), "Ghaznavid Emirate", SOUTH_OF_OXUS, "Seljuk Empire"),
    (FIVE, "Buyid Emirate", WORLD, None), ((910, 926), "Buwayhid Emirates", WORLD, None),
    ((1142,), "Khwarazmian dynasty", WORLD, "Soomra Emirate"),
    ((1142,), "Seljuk Empire", rect(68.5, 33, 77, 37.5), None),  # Badakhshan and Chitral
    ((1142,), "Bhutan", WORLD, "Kamarupa"),
    ((*FIVE, 1100), "Senas", WORLD, None),  # they rose in western Bengal at the end of the 11th century, not in Assam
    *[((y,), "Dingnan", rect(100, 36, 105.4, 42), None) for y in FIVE],
    ((910,), "Khitans", TIANDE_ZHENWU, "Jin (Hedong)"),  # the Khitans took Zhenwu in 916 and Tiande in 920
    ((1330,), "Chagatai Khanate", WEST_MONGOLIA, "Great Khanate"),
    ((1234, 1279, 1330), "Đại Việt", LAOS_W, None),
    ((1234, 1279, 1330), "Kashmir and Ladakh", KASHMIR_W, "Kingdom of Kashmir"), ((1400, 1420, 1449), "Kashmir and Ladakh", KASHMIR_W, "Kashmir Sultanate"),
    ((1234, 1279, 1330, 1400, 1420, 1449), "Kashmir and Ladakh", WORLD, "Ladakh"),
    ((1500, 1600), "Laos", WORLD, "Lan Xang"), ((1644, 1650, 1676), "Laotian states", WORLD, "Lan Xang"),  # divided in 1707
    ((1500, 1600), "Ayutthaya", rect(104.8, 13.2, 108.5, 19.5), "Lan Xang"),  # Champasak
    ((1500,), "Moghulistan", FERGHANA_1500, "Timurid Emirates"),  # Babur took Samarkand back from the Uzbeks late in the year
    ((1600, 1644, 1650, 1676, 1715), "Khiva Khanate", WORLD, "Khanate of Bukhara"),  # Khiva lay further west, on the lower Amu Darya
    ((1600,), "Bengal", BIHAR_1600, "Mughal Empire"), ((1600,), "Islamic and Hindu states", BHATI_1600, "Bengal"),
    *[((1600,), "Islamic and Hindu states", a, "Mughal Empire") for a in (BIHAR_1600, GUJARAT_SIND_1600)],
]
ASSIGN += [
    # antiquity
    ((-260,), LIAO_PLAIN, "Yan", ()), ((-221,), LIAO_PLAIN, "Qin Empire", ()), ((-200, -119, -100), LIAO_PLAIN, "Han", {"Gojoseon"}),
    ((-119,), [(99.0, 22.4), (99.5, 27.6), (102.1, 28.9), (103.6, 28.95), (104.6, 28.2), (108.5, 28.2), (109.6, 26.4), (107.6, 23.6), (104.6, 22.9)], "Southwestern Yi",
     {"Dian", "Yelang", "Nan-Yue", "Han"}),
    ((-260, -221, -200), KASHMIR, "Mauryan Empire", ()), ((-350, -300, -119, -100), KASHMIR, None, ()),
    ((-300, -260, -221, -200), KOREA_S, "Paleo-Koreans", {"Gojoseon"}), ((-300, -260, -221, -200), [(124.0, 37.3), (124.0, 39.0), (125.2, 38.6), (126.4, 38.2), (125.9, 37.3)], "Gojoseon", ()), ((-119, -100, -1), SAMHAN, "Samhan", {"Han", "Gojoseon", "Silla"}),
    ((-119, -100), NINGXIA, "Han", ()),  # Beidi, settled after 127 BC
    ((-119, -100), HEHUANG, "Qiang", {"Han"}),
    ((-100,), TARIM, "Western Regions oasis states", {"Han", "Wusun", "Dayuan"}),
    ((200, 229, 262, 280), TARIM, "Western Regions oasis states", {"Han", "Cao Wei", "Jin", "Wusun"}),
    ((-1, 100, 111, 127, 177), RINAN, "Han", ()),  # Rinan; only Xianglin, its southernmost county, broke away in 192
    # Dunhuang, the westernmost commandery, from the Han to the Northern Liang
    *[(ys, DUNHUANG, n, {"Tuyuhun"}) for ys, n in (((-1, 100, 111, 127, 177, 200), "Han"), ((229, 262), "Cao Wei"), ((280,), "Jin"), ((320, 360), "Former Liang (Zhang)"),
                                                   ((383,), "Former Qin"), ((400, 420), "Western Liang (Li)"), ((439,), "Northern Liang"))],
    # Gaochang (Turfan), a commandery of the Former Liang from 327, held for a time by whoever held Dunhuang
    ((360,), GAOCHANG, "Former Liang (Zhang)", ()), ((383,), GAOCHANG, "Former Qin", ()), ((420,), GAOCHANG, "Western Liang (Li)", ()),
    ((400, 439), GAOCHANG, "Western Regions oasis states", ()),
    # the north-east and Korea, 320-630
    ((320,), XIONGNU_E, "Yuwen Xianbei", {"Murong", "Dai", "Later Zhao"}), ((360,), XIONGNU_E, "Former Yan", {"Dai"}),
    ((383, 400, 420, 439, 500), XIONGNU_E, "Khitan and Kumo Xi tribes", {"Former Qin", "Later Yan", "Northern Yan", "Toba Wei", "Koguryo", "Ruanruan", "Rouran tribes"}),
    ((320, 360, 383, 400, 420, 439), BUYEO, "Buyeo", {"Koguryo", "Former Yan", "Later Yan", "Former Qin"}),
    ((320,), KOREA_S, "Samhan", ()), ((360,), KOREA_S, "Paekche", ()), ((320, 360), [(124.0, 37.3), *KOG_S_439[1:7], (125.9, 37.4)], "Koguryo", ()), ((320, 360), YALU_S, "Koguryo", ()),
    ((320,), [(128.7, 35.4), (128.7, 36.3), (129.5, 36.4), (129.6, 35.4)], "Silla", ()),
    ((320,), [(125.8, 36.5), (125.8, 37.9), (127.0, 37.95), (127.8, 37.7), (127.8, 37.0), (127.2, 36.6)], "Paekche", ()),
    ((360,), SILLA_439, "Silla", ()), ((360,), PAEKCHE_439, "Paekche", ()), ((360,), GAYA, "Gaya", ()),
    ((619, 630), LIAODONG_KOG, "Koguryo", ()),  # Goguryeo held Liaodong until 668
    # 910-1000: the Cao family of Shazhou, the six Tibetan tribes of Liangzhou, and the Tibetans of the Huang and Tao valleys
    *[((y,), SHAZHOU, "Guiyi Circuit", {"Kingdom of Qocho", "Tibet"}) for y in FIVE],
    *[((y,), LIANGZHOU, "Tibet", ()) for y in FIVE], *[((y,), a, "Tibet", ()) for y in FIVE for a in (HEHUANG, TAO_MIN)],
    ((910,), QINZHOU, "Qi (Fengxiang)", ()), ((938,), QINZHOU, "Later Jin", ()),  # Shu held Qinzhou in 915-925 and 947-955
    *[((y,), WEST_UYGHUR, "Kingdom of Qocho", ()) for y in (900, *FIVE)],
    *[((y,), TRANSOXIANA, "Samanid Empire", {"Karkhanids"}) for y in (910, 926, 938, 950, 958, 970)], ((1000,), TRANSOXIANA, "Karkhanids", ()),
    # the Chu, the Talas and the Ili: Karluk, and Karakhanid once Balasaghun had been taken about 942
    *[((y,), CHU_ILI, "Karluks" if y < 942 else "Karkhanids", {"Samanid Empire", "Kingdom of Qocho", "Kimek-Kipchak khaganate", "Karkhanids"}) for y in FIVE],
    # the Himalayas: the Licchavi and Malla kingdoms of Nepal, never Tang, Tibetan or Yuan land; Kashmir; Ladakh (Maryul) from about 930
    *[((y,), NEPAL, "Nepal", ()) for y in (500, 540, 560, 580, 589, 610, 619, 630, 669, 700, 742, 763, 800, 819, 851, 900, *FIVE, 1100, 1142, 1234, 1279, 1330)],
    ((1279, 1330), BHUTAN, None, ()),
    *[((y,), KASHMIR, "Kingdom of Kashmir", ()) for y in (763, 800, 819, 851, 900, *FIVE, 1100, 1142)],
    *[((y,), LADAKH, "Ladakh", ()) for y in (938, 950, 958, 970, 1000, 1100, 1142)], ((910, 926), LADAKH, "Tibet", ()),
    *[((y,), a, "Kamarupa", ()) for y in (669, 700, 742, 763, 800, 819, 851, 900, *FIVE, 1100, 1142) for a in (AS_KAMRUP, AS_GOALPARA, AS_MID)],
    # the south-east
    ((320,), [(107.0, 16.6), (107.6, 17.2), (108.6, 16.3), (109.5, 14.0), (108.8, 13.6), (108.0, 14.6)], "Linyi", ()),
    ((360, 383, 400, 420, 439, 500), LINYI_360, "Linyi", ()),  # all of Rinan was overrun in 347
    ((540, 560, 580, 589), CAMBODIA, "Funan", {"Linyi"}), ((610, 619, 630, 669, 700, 742), CAMBODIA, "Chen-La", {"Linyi", "Champa"}),
    ((1500,), rect(103.2, 21.0, 104.4, 21.8), "Đại Việt", {"Lan Xang"}), ((1500, 1600), LAN_XANG, "Lan Xang", {"Đại Việt"}), ((1500,), LAN_NA, "Lan Na", ()),
    ((1500, 1600, 1644, 1650, 1676, 1715), BATTAMBANG, "Cambodia", ()), ((1500, 1600, 1644, 1650, 1676, 1715), rect(103.0, 12.2, 105.0, 13.6), "Cambodia", ()), ((1500, 1600), rect(104.2, 14.6, 105.0, 15.2), "Lan Xang", ()),  # Siam took Battambang and Siem Reap in 1795
    # 1500-1759
    ((1500, 1600), NINGXIA, "Ming Chinese Empire", ()),  # the Ningxia garrison
    ((1600,), [(97.5, 39.0), (97.9, 40.1), (99.0, 40.2), (100.4, 39.6), (101.0, 38.9), (100.8, 38.0), (99.4, 38.0), (98.2, 38.5)], "Ming Chinese Empire", ()),  # Suzhou, behind Jiayuguan
    ((1500,), KUMUL, "Western Guards", ()), ((1500,), [*SHAZHOU[:2], (100.5, 42.0), (100.5, 38.6)], "Western Guards", {"Ming Chinese Empire", "Northern Yuan"}),  # Hami restored in 1498; Shazhou given up in 1516
    ((1676,), BAIKAL_1676, "Tsardom of Muscovy", ()),
    ((1500,), EZO, "Ainus", ()), ((1600, 1644, 1650, 1676, 1715, 1759), EZO, "Ainu", ()),
]


# ---------------------------------------------------------------------------------------------------------------------------
# 1046 BC, 89, 1206 and 1550: four more years for which the source has no layer, so that a story that begins with the year is told on
# the borders of that year. Each takes over the corrections of the snapshot named with it, and then its own.
def take_over(year, base):
    """The snapshot of that year gets every correction made so far to the base year's."""
    global REASSIGN, UNNAMED
    for table in (RENAMES, OVERLORD_FIXES):
        for name, tests in table.items():
            table[name] = [(lambda y, test=test, year=year, base=base: test(base if y == year else y), to) for test, to in tests]
    REASSIGN += [(year, *row[1:]) for row in REASSIGN if row[0] == base]
    UNNAMED += [((year,), *row[1:]) for row in UNNAMED if base in row[0]]
    for table in (CUT, SPLIT, ASSIGN):
        table[:] = [((*row[0], year), *row[1:]) if base in row[0] and year not in row[0] else row for row in table]


for year, base in ((-1046, -1250), (89, 100), (1206, 1142), (1550, 1600), (1044, 1000), (1363, 1400)):
    take_over(year, base)


def in_year(year, table, names):
    """In the snapshot of that year only, RENAMES or OVERLORD_FIXES gives this instead: {NAME: NAME}."""
    for name, to in names.items():
        table.setdefault(name, []).insert(0, (lambda y: y == year, to))


# --- 1046 BC, the eve of Muye. King Wen of Zhou had taken Mi, Li, Yu and Chong, from the Jing to the Taihang; the Shang had given up the
# middle Yangtze and the Wei valley and were at war with the Yi of the east. The outlines are rough
SHANG_1046 = [(113.15, 34.95), (113.6, 35.5), (113.75, 36.4), (113.9, 37.3), (114.4, 38.3), (115.3, 38.4), (116.4, 37.7), (117.3, 37.2), (118.3, 37.0), (118.6, 36.5), (118.0, 35.7), (117.5, 34.9),
              (116.9, 34.2), (115.9, 33.7), (114.6, 33.5), (113.7, 33.9), (113.2, 34.5)]
ZHOU_1046 = [(106.7, 34.3), (106.6, 34.9), (107.2, 35.6), (108.2, 36.1), (109.4, 35.9), (110.3, 35.7), (111.1, 36.1), (112.2, 36.6), (113.2, 36.6), (113.7, 36.3), (113.6, 35.5), (113.15, 34.95),
             (112.5, 34.75), (111.4, 34.6), (110.4, 34.35), (109.6, 33.95), (108.5, 33.8), (107.4, 33.95)]
DONGYI_1046 = [(118.3, 37.0), (119.0, 37.5), (123.0, 37.8), (123.0, 36.5), (120.4, 35.0), (120.4, 33.9), (119.3, 33.0), (117.6, 32.9), (116.2, 33.1), (115.9, 33.7), (116.9, 34.2), (117.5, 34.9),
               (118.0, 35.7), (118.6, 36.5)]
ASSIGN += [
    ((-1046,), rect(111.0, 32.0, 119.0, 39.5), "Sinic", {"Northern Zone cultures", "Northeastern cultures", "Guifang", "Proto-Baiyue", "Dongyi"}),
    ((-1046,), DONGYI_1046, "Dongyi", ()), ((-1046,), SHANG_1046, "Shang", ()), ((-1046,), ZHOU_1046, "Zhou (pre-dynastic)", {"Guifang", "Qiang"}),
]

# --- 89: the summer in which Dou Xian broke the Northern Xiongnu at Mount Jiluo. They still held Mongolia, though the Xianbei had killed
# their chanyu two years before; there was no Protector of the Western Regions between 76 and 91
N_XIONGNU_89 = [*N_XIONGNU[:5], (104.0, 51.0), (112.5, 51.2), (114.0, 48.5), (113.8, 45.0), (112.5, 42.3), (110.5, 41.6), (106.0, 41.6), (103.0, 41.6), (98.0, 41.4), *N_XIONGNU[7:]]
ASSIGN += [
    ((89,), TARIM, "Western Regions oasis states", {"Han"}),
    ((89,), N_XIONGNU_89, "Northern Xiongnu", {"Han", "Southern Xiongnu", "Wusun", "Western Regions oasis states"}),
]

# --- 1206: Temüjin, master of the steppe from the Altai to the Khingan, takes the title of Genghis Khan. In India Aibak founded the
# sultanate of Delhi the same summer, after the murder of the Ghurid sultan; the Khwarazm-Shah was taking Khorasan
FOREST_PEOPLES = [(84.0, 48.8), (88.0, 50.3), (92.0, 51.2), (97.0, 51.4), (101.0, 51.3), (103.5, 52.0), (106.5, 53.0), (110.0, 54.0), (116.0, 55.2), (124.0, 56.0), (124.0, 60.0), (84.0, 60.0)]
KIPCHAK_STEPPE = [(60.0, 46.2), (66.0, 46.2), (70.0, 46.6), (74.0, 47.4), (79.0, 47.6), (83.0, 48.6), (89.5, 50.5), (89.5, 58.0), (60.0, 58.0)]  # north of Lake Balkhash
GHURIDS_1206 = [(60.0, 30.0), (60.0, 34.9), (62.6, 35.1), (64.2, 35.9), (65.5, 36.8), (67.0, 37.3), (69.5, 37.4), (71.6, 36.9), (71.7, 35.4), (71.6, 33.6), (70.9, 32.2), (69.6, 31.0), (67.0, 29.4), (64.0, 29.2)]
DELHI_1206 = [(70.9, 32.2), (71.6, 33.6), (73.0, 34.2), (74.2, 33.2), (76.0, 32.2), (78.0, 30.2), (80.2, 28.9), (83.0, 27.6), (86.0, 26.6), (88.6, 26.4), (89.0, 25.0), (88.8, 23.2), (87.8, 23.2), (86.4, 24.4),
              (84.0, 24.6), (81.6, 24.6), (80.0, 24.4), (78.2, 25.4), (76.8, 25.8), (75.6, 25.6), (74.2, 25.9), (73.4, 27.2), (72.6, 28.4), (71.2, 28.6), (70.2, 29.2), (69.6, 31.0)]
SOUTH_OF_VINDHYA = [(72.6, 21.4), (75.0, 21.4), (77.5, 22.2), (80.5, 22.4), (82.0, 24.0), (84.0, 24.5), (86.4, 24.3), (88.0, 26.8), (93.0, 26.0), (94.0, 21.0), (90.0, 8.0), (72.3, 8.0), (72.4, 21.0)]
E_GANGA = [(81.6, 17.0), (81.4, 18.4), (82.8, 20.0), (84.0, 21.6), (86.4, 22.4), (87.6, 21.8), (87.0, 19.6), (84.0, 17.6), (82.6, 16.4)]
KHMER_1206 = [(99.2, 15.0), (98.8, 17.6), (100.6, 17.9), (101.4, 18.3), (102.6, 18.4), (104.4, 18.0), (105.6, 17.1), (105.8, 14.0), (99.2, 13.6)]  # Vientiane, by the inscription of Say Fong (1186)
in_year(1206, RENAMES, {"Sultanate of Delhi": "Rajput kingdoms", "Imperial Japan (Fujiwara)": "Shogun Japan (Kamakura)", "Champa City States": "Champa", "Harapunchai": "Haripunjaya"})
in_year(1206, OVERLORD_FIXES, {"Champa": "Khmer Empire", "Sultanate of Delhi": ""})  # a Khmer province from 1203 to 1220
CUT += [
    ((1206,), "Mongols", FOREST_PEOPLES, "Forest peoples"), ((1206,), "Mongols", WORLD, "Mongol Empire"),
    *[((1142, 1206), n, KIPCHAK_STEPPE, "Cuman Khanates") for n in ("Kara Khitai Khaganate", "Mongols", "Forest peoples")],
    ((1206,), "Seljuk Empire", rect(60.0, 24.0, 66.0, 29.9), None),  # Makran
    ((1206,), "Ghaznavid Emirate", WORLD, "Ghurid Sultanate"), ((1206,), "Seljuk Empire", WORLD, "Khwarazmian dynasty"),
    ((1100, 1142, 1206), "Mon state", WORLD, "Pagan"),  # Thaton fell in 1057; Pegu, Bassein and the coast were Pagan's until 1287
    ((1142, 1206), "Rajput kingdoms", SOUTH_OF_VINDHYA, "Hindu kingdoms"),
]
ASSIGN += [
    ((1206,), GHURIDS_1206, "Ghurid Sultanate", {"Kara Khitai Khaganate"}), ((1206,), DELHI_1206, "Sultanate of Delhi", {"Kingdom of Kashmir", "Nepal", "Tibet", "Ladakh"}),
    ((1142, 1206), E_GANGA, "Orissa", ()), ((1142, 1206), [(97.0, 14.0), (97.0, 18.6), (98.0, 18.0), (98.7, 17.0), (99.2, 15.0), (99.6, 13.5), (98.0, 13.0)], "Pagan", ()),  # to Mergui
    ((1206,), KHMER_1206, "Khmer Empire", {"Đại Việt", "Champa"}),
]

# --- 1550: Altan Khan before the walls of Beijing. Hami had gone to Turfan in 1513 and Shazhou had been given up; the Sur ruled
# northern India and Humayun only Kabul and Kandahar; the restored Lê held Thanh Hóa and Nghệ An, the Mạc the rest
TURPAN_1550 = [(85.6, 41.0), (85.6, 43.3), (88.0, 44.3), (91.0, 44.4), (94.0, 43.8), (98.0, 43.0), (98.0, 38.9), (95.0, 38.9), (92.6, 39.2), (91.0, 40.4), (89.0, 40.6)]
KOKONOR = [(88.0, 33.5), (88.0, 39.8), (97.4, 39.5), (99.4, 38.5), (102.2, 37.0), (102.2, 33.5)]  # the Mongols moved in for good from 1559
SEMIRECHYE_1550 = [(69.0, 41.6), (71.6, 42.3), (74.4, 42.75), (77.2, 42.9), (80.4, 43.0), (81.5, 44.0), (81.5, 46.5), (69.0, 46.5)]
ISSYK_KUL = [(73.6, 39.6), (72.6, 41.6), (74.4, 42.75), (77.2, 42.9), (80.4, 43.0), (81.5, 43.6), (82.5, 42.4), (80.0, 40.8), (76.0, 40.0)]
FERGHANA = [(69.6, 37.4), (69.6, 41.0), (70.6, 41.6), (72.6, 41.6), (73.6, 40.6), (73.8, 39.4), (73.8, 37.4)]
SUR = [(71.6, 28.6), (70.4, 29.6), (71.0, 32.4), (72.2, 33.8), (73.6, 34.0), (74.2, 33.2), (76.4, 32.0), (78.0, 30.2), (80.2, 28.9), (83.0, 27.5), (86.0, 26.6), (88.6, 26.5), (90.0, 25.5), (92.2, 25.0),
       (92.2, 23.8), (91.4, 22.6), (90.8, 21.4), (87.2, 21.2), (86.4, 22.6), (84.6, 23.6), (82.0, 24.2), (79.6, 24.0), (77.6, 22.2), (75.0, 22.0), (74.2, 23.4), (74.4, 25.0), (75.8, 26.2), (74.6, 27.6), (73.4, 28.4)]
GUJARAT_1550 = [(68.0, 20.0), (68.0, 23.8), (70.6, 24.7), (72.6, 24.8), (74.2, 23.6), (74.4, 22.2), (73.8, 21.0), (72.9, 20.0)]
SINDH_1550 = [(66.4, 24.0), (66.8, 25.6), (67.4, 28.0), (69.0, 29.2), (70.4, 29.6), (71.6, 28.6), (70.6, 27.0), (70.8, 25.6), (70.6, 24.7), (68.4, 23.6)]
KABUL_1550 = [(64.8, 30.6), (64.8, 33.0), (66.5, 34.6), (68.2, 35.3), (69.2, 36.4), (69.4, 37.6), (74.0, 37.6), (74.0, 35.6), (72.2, 33.8), (71.0, 32.4), (69.6, 31.0), (67.0, 30.2)]
MRAUK_U = [(91.6, 22.7), (92.4, 22.3), (92.9, 21.6), (93.6, 21.0), (94.2, 20.0), (94.6, 18.6), (94.7, 17.6), (94.0, 17.4), (91.6, 20.8)]
PANDURANGA = [(106.8, 10.2), (107.2, 11.6), (108.2, 12.4), (109.0, 12.9), (110.0, 12.9), (110.0, 10.4)]  # Nha Trang fell in 1653, Phan Rang in 1692-1697
LE_1550 = [(103.0, 20.6), (104.6, 20.5), (105.6, 20.25), (106.6, 19.9), (107.6, 19.0), (107.2, 18.0), (105.9, 17.9), (103.0, 18.2)]  # Thuận Hóa and Quảng Nam were Mạc until 1554
TOUNGOO_1550 = [(95.7, 18.2), (95.7, 20.6), (97.6, 20.6), (97.6, 18.2)]  # all that was left to the dynasty after the king was killed in April; Pegu was Mon again
AVA_1550 = [(93.0, 21.0), (95.2, 20.9), (97.0, 20.6), (101.0, 20.4), (101.0, 28.0), (93.0, 28.0)]  # held by the Shan of Mohnyin from 1527 to 1555
in_year(1550, RENAMES, {"Tsardom of Muscovy": "Khanate of Sibir"})
CUT += [
    ((1550,), "Khanate of Sibir", rect(82.0, 51.5, 150.0, 60.0), "Siberians"), ((1550,), "Khanate of Sibir", rect(82.0, 40.0, 150.0, 51.5), "Oirat Confederation"),
    ((1550,), "Oirat Confederation", rect(91.0, 51.5, 101.0, 60.0), "Siberians"), ((1550,), "Khanate of Sibir", rect(60.0, 40.0, 82.0, 54.6), "Quazaq Khanate"),
    ((1550, 1600), "Ming Chinese Empire", rect(126.0, 41.0, 131.0, 43.0), "Jurchens"),  # north of the upper Yalu and the Tumen
    ((1550, 1600), "Oirat Confederation", SEMIRECHYE_1550, "Quazaq Khanate"), ((1550, 1600), "Oirat Confederation", ISSYK_KUL, "Yarkent Khanate"),
    ((1550, 1600), "Oirat Confederation", rect(70.6, 41.0, 74.5, 43.0), "Quazaq Khanate"),
    *[((1550, 1600, 1644, 1650, 1676), n, FERGHANA, "Khanate of Bukhara") for n in ("Oirat Confederation", "Dzungar Khanate", "Yarkent Khanate")],
    *[((1550, 1600), "Oirat Confederation", a, n) for a, n in ((rect(69.0, 36.0, 73.7, 41.6), "Khanate of Bukhara"), (rect(73.7, 30.0, 98.0, 41.6), "Yarkent Khanate"), (rect(94.5, 40.0, 98.0, 43.2), "Yarkent Khanate"))],
    ((1550,), "Yarkent Khanate", TURPAN_1550, "Turpan Khanate"),
    ((1550,), "Burmese kingdoms", AVA_1550, "Shan states"), ((1550,), "Burmese kingdoms", TOUNGOO_1550, "Toungoo dynasty"), ((1550,), "Pegu", TOUNGOO_1550, "Toungoo dynasty"),
    *[((1500, 1550, 1600), n, MRAUK_U, "Arakan") for n in ("Burmese kingdoms", "Pegu", "Toungoo dynasty", "Shan states", "Islamic and Hindu states", None)],
    ((1550,), "Mughal Empire", rect(60, 8, 95, 40), "Islamic and Hindu states"), ((1550,), "Bengal", rect(84.0, 19.0, 87.1, 21.4), "Orissa"), ((1550,), "Bengal", WORLD, "Sur Empire"),
]
ASSIGN += [
    ((1550,), KOKONOR, "Tibet", {"Ming Chinese Empire", "Yarkent Khanate", "Turpan Khanate"}), ((1550,), [(73.2, 23.8), (72.6, 24.8), (73.4, 28.4), (74.6, 27.6), (75.8, 26.2), (74.6, 24.6), (74.4, 23.4)], "Rajputana", ()),  # with Mewar
    ((1550,), KABUL_1550, "Mughal Empire", {"Khanate of Bukhara", "Yarkent Khanate"}), ((1550,), SUR, "Sur Empire", {"Nepal", "Tibet", "Koch kingdom", "Ladakh"}),
    ((1550,), GUJARAT_1550, "Gujarat Sultanate", {"Ahmadnagar"}), ((1550,), SINDH_1550, "Sindh", ()), ((1550,), KASHMIR, "Kashmir Sultanate", {"Ladakh"}),
    ((1550,), LE_1550, "Revival Lê", {"Lan Xang", "Cambodia", "Champa", "Ming Chinese Empire", "Ayutthaya"}),
    *[((y,), PANDURANGA, "Champa", {"Cambodia"}) for y in (1550, 1600, 1644, 1650)], ((1676,), [(106.8, 10.2), (107.2, 11.4), (108.4, 11.75), (110.0, 11.75), (110.0, 10.4)], "Champa", {"Cambodia"}),
]
CUT += [((1550,), "Đại Việt", WORLD, "Mạc dynasty")]
PEOPLES |= {"Forest peoples"}
LINEAGE_NAMES["vietnam"] += ["Mạc dynasty", "Revival Lê"]

# --- after a second reader had gone over these four maps: faults they share with their neighbours are corrected in all of them
YONGCHANG = [(98.4, 24.3), (98.4, 26.0), (99.3, 27.3), (100.2, 27.8), (101.6, 27.4), (102.3, 25.6), (102.0, 24.4), (100.6, 23.6), (99.2, 23.6)]  # Dali and Baoshan: counties of Yizhou, then Yongchang, given up in 342
WENSHAN = [(102.9, 31.2), (102.8, 32.5), (103.2, 33.0), (104.6, 33.0), (104.6, 31.2)]  # with Songpan, the Han march of Jiandi
JUYAN = [(99.7, 39.7), (99.9, 41.0), (100.4, 42.4), (101.9, 42.5), (101.7, 41.3), (100.8, 39.7)]  # the forts down the Ejin River, from 102 BC
KANGJU = [(63.2, 39.3), (63.6, 41.0), (65.6, 42.2), (67.2, 43.8), (70.0, 44.4), (73.4, 44.2), (74.0, 42.6), (71.6, 41.9), (70.0, 41.2), (69.6, 40.0), (68.6, 39.3), (67.0, 38.9), (65.0, 38.9)]  # "Suyi belongs to Kangju", Hou Hanshu 88
KABUL_PUNJAB = [(66.2, 35.2), (65.6, 33.8), (67.4, 32.5), (69.5, 31.3), (70.5, 29.6), (72.5, 29.2), (75.4, 30.4), (76.4, 32.6), (75.0, 34.4), (73.5, 35.4), (70.0, 35.6)]  # Kujula took Gaofu and Jibin
KUSHAN_200 = [(64.4, 37.4), (66.5, 38.6), (68.5, 38.8), (71.5, 38.2), (73.4, 36.8), (75.0, 34.4), (76.6, 32.4), (77.9, 30.4), (78.6, 27.4), (76.6, 26.9), (74.4, 28.6), (72.5, 29.2), (70.5, 29.6), (69.5, 31.3), (67.4, 32.5), (65.0, 33.8), (63.8, 35.6)]
W_SICHUAN = [(100.0, 28.6), (100.0, 33.8), (104.2, 33.8), (104.1, 32.4), (103.4, 31.9), (102.9, 31.2), (102.5, 30.6), (102.35, 29.9), (102.3, 29.3), (101.9, 28.9), (101.4, 28.4), (100.9, 28.0)]  # the Song ended at Weizhou and the Dadu River
THREE_GUARDS = [(112.0, 40.0), (123.4, 42.3), (123.9, 43.4), (123.8, 44.6), (124.4, 45.6), (124.8, 47.4), (124.3, 48.6), (121.0, 50.0), (112.0, 50.0)]  # the Uriankhai, later the Khorchin and the southern Khalkha
SYR_1550 = [(66.0, 40.4), (65.8, 43.8), (68.6, 44.1), (70.4, 42.6), (71.8, 42.2), (71.8, 40.4)]  # Tashkent and Turkestan were the Uzbek Nawruz Ahmad's; Kazakh from 1598
BERAR = [(75.9, 20.0), (76.0, 21.6), (77.5, 21.8), (79.5, 21.4), (79.6, 20.0), (78.0, 19.5)]  # its own sultanate from 1490 to 1574
NAIMANS_1206 = [(81.5, 46.6), (82.0, 49.4), (86.0, 50.4), (88.6, 49.4), (90.2, 47.7), (90.6, 46.2), (86.0, 45.8)]  # Kuchlug and the Merkits, on the Irtysh until the winter of 1208-1209
JAND = [(60.0, 43.0), (60.0, 46.2), (66.4, 46.2), (67.4, 44.6), (66.4, 43.4), (64.0, 42.4)]
LINGNAN = [(106.8, 21.2), (107.4, 24.6), (113.0, 27.0), (122.0, 30.0), (123.0, 24.0), (114.0, 20.0), (108.2, 20.9)]
HIMALAYA = [(72.0, 33.4), (72.0, 38.0), (76.5, 37.6), (92.0, 31.0), (92.0, 26.9), (88.0, 26.8), (84.0, 27.3), (80.0, 29.0), (77.0, 31.4), (74.6, 32.9)]
HUAI_S = [(115.6, 31.2), (116.0, 33.2), (117.6, 33.0), (119.3, 33.1), (120.4, 34.0), (122.5, 33.6), (122.5, 31.9), (119.9, 32.25), (118.7, 32.15), (118.3, 31.6), (117.6, 30.9)]
E_OF_122 = [(122.0, 41.0), (122.0, 58.0), (150.0, 58.0), (150.0, 41.0)]
OVERLORD_FIXES["Suren Kingdom"] = [(always, "")]  # no source makes it a vassal of the Kushans
RENAMES.setdefault("Suren Kingdom", []).insert(0, (lambda y: 230 < y < 439, "Sasanian Empire"))
CUT += [
    *[((-1750, -1500, -1250, -1046), "Austro-Asiatic rice cultures", LINGNAN, "Proto-Baiyue"), ((-1000, -800, -700, -453, -350), "Austro-Asiatic rice cultures", LINGNAN, "Baiyue")],
    ((-1750, -1500, -1250, -1046), "Proto-Baiyue", rect(119.5, 10.0, 123.0, 25.6), None),  # Taiwan and Luzon
    ((-1750, -1500, -1250, -1046, -1000, -800), "Dravidians", HIMALAYA, None),
    ((-1250, -1046), "Sinic", HUAI_S, "Dongyi"), ((-1250, -1046), "Sinic", rect(117.2, 29.0, 123.0, 32.2), "Proto-Baiyue"),  # the Huai Yi; the Hushu culture
    ((-1750, -1500, -1250, -1046), "Proto-Altaic pastoralists", E_OF_122, "Northeastern cultures"), ((-1000, -800, -700, -650, -600, -500, -453, -350), "Proto-Altaic pastoralists", E_OF_122, "Sushen"),
    ((89,), "Yueban", WORLD, None),  # what was left of the Northern Xiongnu when their chanyu fled in 91
    *[(ys, "Kalinga", rect(80.0, 22.4, 90.0, 28.0), n) for ys, n in (((-1, 89, 100, 111, 127, 177, 280), "Hindu kingdoms"), ((200, 229, 262), "Magadha"), ((320, 360), "Gupta Empire"))],
    ((1142, 1206), "Jurchens", WORLD, "Jurchen Jin"),  # the circuits of Helan and Huligai
    ((1400, 1449, 1500, 1550, 1600), "Jurchens", THREE_GUARDS, "Northern Yuan"),
    ((89, 100, 111, 127, 177, 200, 229), "Saka Kingdom", rect(75.0, 32.8, 77.5, 34.3), "Kushan Empire"), ((1600,), "Burmese kingdoms", rect(94.0, 17.1, 94.8, 17.7), "Arakan"),
    ((1644, 1650, 1676), "Dzungar Khanate", rect(69.0, 37.0, 74.5, 41.6), "Khanate of Bukhara"),
    ((1550,), "Quazaq Khanate", SYR_1550, "Khanate of Bukhara"), ((1500, 1550), "Ahmadnagar", BERAR, "Berar Sultanate"),
    ((1500, 1550), "Northern Yuan", rect(86.0, 45.6, 95.5, 52.5), "Oirat Confederation"),  # driven west of the Altai later in the century
    ((1500, 1550, 1600), None, rect(126.0, 33.0, 127.1, 33.7), "Korea"), ((1550, 1600), "Islamic and Hindu states", rect(88.8, 26.8, 92.2, 28.5), "Tibet"),
]
ASSIGN += [
    *[(ys, YONGCHANG, n, ()) for ys, n in (((-100, -1, 89, 100, 111, 127, 177, 200), "Han"), ((229, 262), "Shu Han"), ((280, 320), "Jin"))],
    *[(ys, WENSHAN, n, {"Jin"} - {n}) for ys, n in (((-1, 89, 100, 111, 127, 177, 200), "Han"), ((229, 262), "Shu Han"), ((280,), "Jin"), ((320,), "Cheng Han"))],
    *[(ys, JUYAN, n, ()) for ys, n in (((-100, -1, 89, 100, 111, 127, 177, 200), "Han"), ((229, 262), "Cao Wei"), ((280,), "Jin"), ((320, 360), "Former Liang (Zhang)"))],
    ((-119, -100, -1, 89, 100, 111, 127, 177, 200, 229, 262, 280), KANGJU, "Kangju", {"Wusun", "Yuezhi", "Dayuan"}), ((-1, 89, 100, 111, 127, 177, 200, 229, 262, 280), DAYUAN, "Dayuan", {"Wusun"}),
    ((89, 100, 111, 127, 177), KABUL_PUNJAB, "Kushan Empire", ()), ((200, 229), KUSHAN_200, "Kushan Empire", {"Kangju", "Dayuan", "Western Regions oasis states"}),
    ((910, 926, 938, 950, 958, 970, 1000, 1044, 1100, 1142, 1206, 1234), W_SICHUAN, "Tibet", {"Dali", "Dachanghe", "Tsongkha", "Western Xia", "Mongol Empire"}),
    ((1100, 1142, 1206), rect(79.6, 5.5, 82.2, 9.95), "Sinhalese kingdom", ()),  # Polonnaruwa, free of the Cholas since 1070
    ((1206,), JAND, "Khwarazmian dynasty", ()), ((1206,), NAIMANS_1206, "Naimans", {"Kingdom of Qocho", "Cuman Khanates"}),
]
PEOPLES |= {"Kangju"}

# --- names kept too long, or given too early. The Satavahanas broke up in the 220s; from the time of Pravarasena I (c. 270-330) the
# Vakatakas ruled the northern Deccan, and the Kadambas Banavasi from about 345. The outlines of 439 stand in for the maps before it.
# Paithan was the Satavahana capital; Nashik and Junnar were theirs too, but for the years of the Saka Nahapana before Gautamiputra
DECCAN_N = [(72.0, 17.5), (72.0, 20.3), (73.6, 20.6), (75.5, 21.0), (77.5, 21.5), (79.6, 21.8), (80.7, 21.2), (80.0, 18.0)]
PAITHAN = [(74.7, 18.0), (74.7, 20.7), (75.5, 21.0), (77.5, 21.5), (79.6, 21.8), (80.7, 21.2), (80.0, 18.0)]
ANDHRA_COAST = [(78.8, 12.6), (78.8, 15.2), (79.3, 17.1), (81.2, 19.5), (85.0, 19.4), (86.0, 19.0), (84.0, 16.5), (81.0, 13.0)]  # Samudragupta marched through but did not stay
VAKATAKA_YEARS = (320, 360, 383, 400, 420)
RENAMES["Satavahanihara"] = [(lambda y: y > 224, "Hindu kingdoms")]
REASSIGN += [(y, n, "Vakataka", 439) for y in VAKATAKA_YEARS for n in ("Hindu kingdoms", "Saka Kingdom", "Gupta Empire")]
REASSIGN += [(y, "Hindu kingdoms", "Kadambas", 439) for y in VAKATAKA_YEARS if y > 345]
CUT += [
    ((-1, 127, 177, 200), "Saka Kingdom", DECCAN_N, "Satavahanihara"), ((89, 100, 111), "Saka Kingdom", PAITHAN, "Satavahanihara"),
    ((229, 262, 280), "Saka Kingdom", DECCAN_N, "Hindu kingdoms"),  # the Abhiras at Nashik
    ((439, 500), "Gupta Empire", rect(79.0, 9.0, 81.0, 13.4), "Pallavas"),  # the shore below Kanchi
    ((383, 400, 420, 439), "Gupta Empire", ANDHRA_COAST, "Hindu kingdoms"), ((500,), "Gupta Empire", ANDHRA_COAST, "Vishnu-Kundins"),
]
# the last Arsacid fell in 224; what the sources of 300 and 400 call Parthia and Persia near Herat was Sasanian
RENAMES["Parthian Empire"] = [(lambda y: y >= 224, "Sasanian Empire")]
RENAMES["Persia"] = [(lambda y: y < 651, "Sasanian Empire")]
# the Rashtrakutas ruled the Deccan until Tailapa II, the first of the Western Chalukyas, overthrew them in 973
RENAMES["Rashtrakuta state"] = [(always, "Rashtrakuta")]
RENAMES["Chalukya Empire"] = [(lambda y: y < 973, "Rashtrakuta"), (always, "Western Chalukyas")]
# 1100: the Gahadavalas held Kannauj and Varanasi from about 1090, the Palas Patna, the Chandellas the land south of the Yamuna;
# Kumaon, Garhwal and Mithila had kings of their own. The Ghaznavids kept the Punjab, with Lahore, until 1186
RENAMES["Pratiharas"] = [(lambda y: y == 1100, "Gahadavalas")]
N_OF_YAMUNA = [(78.0, 28.2), (78.2, 27.3), (79.0, 26.7), (79.75, 26.15), (80.6, 25.85), (81.4, 25.45), (81.9, 25.4), (82.5, 25.0), (83.3, 24.8), (84.4, 24.7), (84.4, 27.4), (80.0, 28.6)]
GHAZNAVID_PUNJAB = [(69.0, 29.4), (71.2, 28.9), (73.0, 29.7), (74.4, 30.6), (75.4, 31.1), (76.0, 31.5), (75.4, 32.3), (74.2, 33.0), (73.4, 34.2), (72.0, 35.2), (69.0, 35.2)]
CUT += [
    ((1100,), "Gahadavalas", HIMALAYA, "Hindu kingdoms"), ((1100,), "Gahadavalas", rect(84.6, 25.65, 88.6, 28.0), "Hindu kingdoms"),
    ((1100,), "Gahadavalas", rect(84.6, 24.0, 88.6, 25.65), "Palas"), *[((1100,), n, N_OF_YAMUNA, "Gahadavalas") for n in ("Chandellas", "Klachuris")],
    ((1100,), "Klachuris", rect(84.0, 24.7, 86.0, 26.4), "Palas"),
    ((1100,), "Hindu kingdoms", GHAZNAVID_PUNJAB, "Ghaznavid Emirate"), ((1142,), "Rajput kingdoms", GHAZNAVID_PUNJAB, "Ghaznavid Emirate"),
]
# Okinawa: three small kingdoms until Shō Hashi of Chūzan took Hokuzan in 1416 and Nanzan in 1429; the source draws only the first
OKINAWA = rect(127.4, 25.9, 128.6, 27.0)
MISSING_LAND = [(OKINAWA, 1500, [(1400, 1420, "Chūzan"), (1449, 1449, None)])]
CUT += [((1400, 1420), "Chūzan", rect(127.4, 25.9, 128.0, 26.19), "Nanzan"), ((1420,), "Hokuzan", WORLD, "Chūzan")]
ASSIGN += [((1449,), RYUKYU, "Ryukyu Kingdom", ())]
IDENTITY_GROUPS["ryukyu"] = ["Chūzan", "Ryukyu Kingdom"]
# the Dutch held the coast of Ceylon from 1658 to 1796 and Cochin from 1663, but not Travancore, Calicut or Tanjore; the Company
# had the Circars from 1766, Malabar from 1792 and Kanara from 1799
RENAMES["Ceylon"] = [(lambda y: 1658 <= y < 1796, "Ceylon (Dutch)")]
RENAMES["Ceylon (Dutch)"] = [(lambda y: y >= 1796, "Ceylon")]
OVERLORD_FIXES |= {
    "Ceylon (Dutch)": [(always, "Netherlands")], "Ceylon": [(lambda y: y >= 1796, "United Kingdom")],
    "Hindu kingdoms": [(lambda y: y == 1715, "")], "Travancore": [(always, "")], "Cochin": [(lambda y: y > 1790, "")],
    "Malabar": [(lambda y: y < 1792, ""), (always, "East India Company")], "Madras": [(lambda y: y == 1800, "East India Company")],
    "Kanara": [(always, "East India Company")], "Circars": [(always, "East India Company")],
}
# 900: the plain north of the Ganges, with Varanasi, was the Gurjara-Pratiharas', not Tibet's; the hills had kings of their own
CUT += [
    ((900,), "Tibet", [(78.2, 29.9), (80.0, 28.9), (82.0, 27.9), (84.0, 27.3), (85.0, 27.0), (85.0, 24.0), (79.0, 25.5), (77.0, 28.0)], "Gurjara Pratihara"),
    ((900,), "Tibet", [(85.0, 27.0), (88.6, 26.7), (88.6, 24.5), (85.0, 24.5)], "Palas"),
]

# --- 1044: the peace between the Song and the Xia. Li Yuanhao's grandfather and father had taken Lingzhou (1002) and Ganzhou (1028), he
# himself Guazhou, Shazhou and Suzhou (1036); Gusiluo held the Huangshui from Qingtang (Xining). The Song kept Huan, Qing, Yan, Lin and Fu.
# In the west the Seljuks had Khorasan since 1040, the Karakhanids Khotan since 1006 and the Ghaznavids the Punjab
XIA_1044 = [(93.2, 39.2), (93.2, 41.4), (96.0, 41.8), (99.6, 41.9), (99.8, 42.5), (102.4, 42.5), (104.5, 42.5), (106.6, 42.5), (108.6, 41.7), (109.8, 41.0), (110.5, 40.4), (110.6, 39.9), (110.3, 39.3),
            (110.05, 38.8), (110.15, 38.3), (110.55, 37.95), (110.6, 37.5), (110.1, 37.25), (109.4, 37.2), (108.8, 37.05), (108.0, 36.95), (107.3, 36.85), (106.6, 36.65), (106.0, 36.5), (105.3, 36.25),
            (104.6, 35.95), (104.0, 35.8), (103.4, 35.95), (102.9, 36.55), (102.3, 37.2), (101.3, 37.8), (100.2, 38.3), (98.8, 38.9), (97.2, 39.3), (95.0, 39.1)]
QINGTANG_1044 = [(99.6, 36.4), (100.2, 37.3), (101.3, 37.8), (102.3, 37.2), (102.9, 36.55), (103.4, 35.95), (104.0, 35.8), (104.5, 35.4), (104.5, 34.8), (103.9, 34.4), (102.8, 34.6), (101.6, 35.2), (100.2, 35.8)]
KHOTAN_1044 = [(76.0, 36.6), (77.0, 38.6), (80.0, 38.8), (83.6, 38.2), (84.4, 36.9), (83.0, 36.3), (80.5, 35.9), (78.0, 36.1)]
_gone = {"Dingnan", "Ganzhou Uyghurs", "Guiyi Circuit", "Khotan"}
ASSIGN[:] = [(tuple(y for y in r[0] if y != 1044), *r[1:]) if r[2] in _gone else r for r in ASSIGN]
CUT += [
    *[((1044,), n, WORLD, "Xixia") for n in ("Dingnan", "Ganzhou Uyghurs", "Guiyi Circuit")],
    ((1044,), "Khotan", WORLD, "Karkhanids"),
    ((1044,), "Ghaznavid Emirate", SOUTH_OF_OXUS, "Seljuk Empire"),
    ((1044,), "Dvaravati", WORLD, "Khmer Empire"),  # Lavo, by inscriptions of 1022-1025
    ((1000, 1044), "Pagan", rect(93.5, 8.0, 99.6, 18.6), "Mon state"),  # Thaton and Pegu, until 1057
]
ASSIGN += [
    ((1044,), XIA_1044, "Xixia", {"Kingdom of Qocho", "Liao"}), ((1044,), QINGTANG_1044, "Tsongkha", {"Xixia"}), ((1044,), KHOTAN_1044, "Karkhanids", {"Ladakh"}),
    ((1044,), GHAZNAVID_PUNJAB, "Ghaznavid Emirate", {"Kingdom of Kashmir"}),
]

# --- The Khitan border of 938-1125, from the source's 39.6 N to where it ran. The west: Shuo, Huan, Ying and Yu with its counties
# Lingqiu and Feihu, down to the Yanmen pass, Liao from 938. The east: Ying (Hejian) and Mo were Khitan until 959, Yi in 946-959 and
# again from 989; the peace of 1005 left the Juma and the marshes east of it as the border
YANMEN_N = [(111.2, 39.66), (111.6, 39.55), (112.0, 39.3), (112.3, 39.15), (112.7, 39.2), (113.0, 39.25), (113.4, 39.3), (113.9, 39.25), (114.4, 39.15), (114.9, 39.15), (115.05, 39.35), (115.25, 39.6), (115.3, 40.0), (111.2, 40.0)]
YING_MO = [(115.6, 39.8), (115.62, 39.55), (115.8, 39.25), (115.78, 38.95), (115.85, 38.6), (115.85, 38.25), (116.3, 38.2), (116.5, 38.45), (116.75, 38.65), (117.3, 38.7), (117.8, 38.8), (117.8, 39.8)]
YIZHOU = [(115.1, 39.8), (115.1, 39.2), (115.45, 39.15), (115.75, 39.12), (116.05, 39.15), (116.05, 39.8)]
JUMA_N = [(115.1, 39.8), (115.1, 39.25), (115.45, 39.18), (115.75, 39.14), (116.0, 39.12), (116.2, 39.17), (116.45, 39.22), (116.75, 39.15), (117.05, 39.1), (117.8, 38.95), (117.8, 39.8)]
_south = {938: ["Later Jin"], 950: ["Later Han"], 958: ["Later Zhou", "Northern Han"], 970: ["Song Empire", "Northern Han"], 1000: ["Song Empire"], 1044: ["Song Empire"], 1100: ["Song Empire"]}
CUT += [((y,), n, area, "Liao") for y, names in _south.items() for n in names
        for area in (YANMEN_N, *([YING_MO] if y < 959 else []), *([YIZHOU] if y in (950, 958) else []), *([JUMA_N] if y > 989 else []))]

# --- 200: the governors and generals who shared out the empire, late in the year of Guandu, after the biographies in the Records of the
# Three Kingdoms and the Zizhi tongjian. Cao Cao, with the emperor at Xu, held what no other line takes. The Yellow River ran north of
# today's: by Liyang, Puyang, Chiping and Pingyuan to the sea near Lijin
YUAN_CAO = [(112.9, 35.5), (113.6, 35.6), (114.2, 35.35), (114.6, 35.6), (115.1, 35.8), (115.6, 36.1), (116.2, 36.4), (116.8, 36.45), (117.3, 36.4), (118.0, 36.3), (118.5, 36.2), (118.9, 36.15),
            (119.5, 36.2), (119.9, 35.95), (120.6, 35.6), (123.5, 35.6)]
XIONGNU_YUAN = [(111.7, 39.4), (111.6, 38.6), (111.55, 37.7), (111.6, 37.0), (112.0, 36.4), (112.2, 35.95)]  # Lishi and Pingyang to the Xiongnu, Taiyuan and Shangdang to Gao Gan
YUAN_SHAO = [*YUAN_CAO, (123.5, 39.0), (120.0, 39.3), (119.6, 39.85), (119.3, 40.3), (118.8, 40.55), (117.8, 40.75), (116.6, 40.9), (115.3, 41.0), (114.6, 40.9), (114.2, 40.5), (113.0, 39.8), *XIONGNU_YUAN]
WUHUAN_200 = [(119.6, 39.85), (119.3, 40.3), (118.8, 40.55), (117.8, 40.75), (118.3, 41.0), (118.4, 42.4), (121.9, 42.8), (121.8, 41.4), (121.7, 40.7), (120.9, 40.2), (120.5, 39.6)]  # Tadun at Liucheng
XIONGNU_200 = [*ORDOS_LOOP[-8:], *along(YELLOW, (111.12, 40.24), (111.36, 39.75)), *XIONGNU_YUAN, (111.7, 35.75), (111.0, 35.75), (110.55, 35.7), (110.0, 35.75), (109.0, 36.0), (108.0, 36.4), (107.0, 36.9), (106.0, 37.3)]
CAO_LIU = [(110.1, 33.25), (110.9, 33.2), (111.5, 33.0), (112.0, 32.75), (112.6, 32.7), (113.2, 32.45), (113.7, 32.2), (114.1, 31.9), (114.7, 31.6), (115.2, 31.3), (115.6, 31.0)]
SUN_CAO = [(115.6, 31.0), (116.2, 31.0), (116.8, 31.15), (117.4, 31.3), (117.9, 31.2), (118.35, 31.55), (118.6, 32.0), (119.0, 32.2), (119.6, 32.22), (120.3, 32.0), (120.9, 31.85), (123.0, 31.6)]
LIU_SUN = [(115.6, 31.0), (115.8, 30.4), (115.5, 29.85), (114.8, 29.45), (114.3, 29.1), (114.05, 28.6), (113.9, 27.6), (114.0, 26.6), (113.9, 25.9), (114.0, 25.3), (114.1, 24.9)]
JIAO_N = [(123.0, 22.0), (117.5, 23.3), (116.9, 23.9), (116.4, 24.3), (116.0, 24.8), (115.3, 24.9), (114.7, 24.7), (114.1, 24.9)]
JIAO_LIU = [(114.1, 24.9), (114.0, 24.3), (113.4, 24.0), (112.6, 24.3), (112.0, 24.7), (111.4, 24.9), (110.7, 24.75), (110.0, 24.7), (109.5, 25.2)]
YI_E = [(109.5, 25.2), (109.3, 25.9), (109.0, 26.6), (108.8, 27.6), (108.6, 28.5), (109.0, 29.3), (109.5, 30.0), (109.7, 30.6), (109.75, 31.0), (109.75, 31.5)]
YI_S = [(109.5, 25.2), (108.6, 25.0), (107.3, 24.6), (106.3, 24.2), (105.8, 23.4), (105.2, 23.0), (104.4, 22.8), (103.5, 22.5), (102.0, 22.0)]
HANZHONG_S = [(109.75, 31.5), (109.2, 31.8), (108.6, 31.8), (107.9, 31.55), (107.2, 31.5), (106.5, 31.6), (106.2, 32.1), (105.95, 32.6), (105.7, 33.1)]
HANZHONG_N = [(105.7, 33.1), (106.0, 33.5), (106.3, 33.9), (107.0, 33.95), (108.0, 33.9), (109.0, 33.8), (109.7, 33.5), (110.1, 33.25)]
GUANXI = [*HANZHONG_N[::-1], (105.2, 32.95), (104.5, 33.0), (103.8, 33.0), (100.0, 34.5), (100.0, 37.5), (101.7, 37.5), (102.6, 36.95), (103.3, 36.75), (104.0, 36.95), (104.6, 37.1), (105.3, 37.2),
          (106.0, 37.3), (107.0, 36.9), (108.0, 36.4), (109.0, 36.0), (110.0, 35.75), (110.55, 35.7), (110.45, 35.2), (110.25, 34.65), (110.2, 34.3), (110.0, 33.8)]  # Guanzhong west of Tong Pass, Longyou
HEXI_200 = [(80.0, 44.0), (105.3, 44.0), (105.9, 41.0), (105.6, 38.5), (105.3, 37.2), *GUANXI[13:19][::-1], (100.0, 35.0), (80.0, 35.0)]
WARLORDS_200 = [
    ("Gongsun (Liaodong)", GONGSUN), ("Yuan Shao", YUAN_SHAO), ("Wuhuan", WUHUAN_200),
    ("Liu Biao", [*CAO_LIU, *LIU_SUN[1:], *JIAO_LIU[1:], *YI_E[1:], (109.7, 32.6)]),
    ("Sun Quan", [*SUN_CAO, *JIAO_N, *LIU_SUN[::-1][1:-1]]),
    ("Jiaozhou", [*JIAO_N, *JIAO_LIU[1:], *YI_S[1:], (102.0, 14.0), (123.0, 14.0)]),
    ("Zhang Lu", [*HANZHONG_S, *HANZHONG_N[1:], (109.7, 32.6)]),
    ("Guanxi generals", GUANXI), ("Hexi commanderies", HEXI_200),
    ("Liu Zhang", [*YI_E, *HANZHONG_S[1:], (105.2, 32.95), (104.5, 33.0), (103.8, 33.0), (95.0, 33.0), (95.0, 22.0), *YI_S[::-1]]),
    ("Xianbei", [(105.2, 37.3), (105.2, 43.0), (122.0, 43.0), (118.4, 42.4), (118.3, 41.0), *YUAN_SHAO[YUAN_SHAO.index((117.8, 40.75)):YUAN_SHAO.index((111.7, 39.4)) + 1], (109.0, 38.0)]),
    ("Guanxi generals", rect(103.0, 36.5, 106.5, 37.8)), ("Cao Cao", WORLD),
]


class AllBut:
    """for the keep of an ASSIGN row: every polity except these"""
    def __init__(self, *names):
        self.names = names

    def __contains__(self, name):
        return name not in self.names


# the Hetao north of the river, Yunzhong and Dingxiang, whose people had fled in the 180s: Budugen's Xianbei
ASSIGN += [((200,), NORTH_FRONTIER_262, "Xianbei", AllBut("Han")), ((200,), XIONGNU_200, "Southern Xiongnu", AllBut("Han", "Xianbei"))]
ASSIGN += [((200,), a, n, AllBut("Han")) for n, a in WARLORDS_200]
ASSIGN += [((200,), rect(112.0, 41.0, 124.3, 44.0), "Xianbei", AllBut(None))]
OVERLORD_FIXES["Southern Xiongnu"] = [(lambda y: y == 200, "")] + OVERLORD_FIXES.get("Southern Xiongnu", [])
LINEAGE_NAMES["china"].append("Cao Cao")  # with the emperor in his camp
IDENTITY_GROUPS.update({"Cao Wei": ["Cao Wei", "Cao Cao"], "Eastern Wu": ["Eastern Wu", "Sun Quan"]})

# --- 1363: the autumn of the battle of Lake Poyang, after the History of Ming (1, 123, 124) and the biographies of Chaghan and Kökö Temür
# in the History of Yuan. The Yuan court was obeyed directly round Dadu, in Liaoyang, Mongolia, Yunnan and the far south; its generals
# in the north fought one another. The outer states are those of 1400 with the clock turned back
in_year(1363, RENAMES, {"Great Khanate": "Great Khanate", "Timurid Empire": "Chagatai Khanate"})
YALU = [(124.0, 39.6), (124.3, 40.05), (124.48, 40.25), (124.9, 40.5), (125.6, 40.78), (126.0, 40.95), (126.35, 41.2), (126.8, 41.7)]
YUAN_1363 = [(90.0, 60.0), (90.0, 44.0), (92.8, 41.6), (92.8, 36.5), (101.7, 36.4), (102.3, 33.8), (100.9, 29.0), (98.4, 27.6), (98.6, 25.6), (100.2, 23.0), (101.6, 22.4), (103.0, 22.6), (106.0, 23.2), (108.3, 21.6),
             (108.3, 17.8), (112.0, 17.8), (119.0, 22.5), (122.8, 27.0), (123.5, 36.0), (121.0, 38.4), (124.2, 39.9), (125.2, 40.6), (126.9, 41.7), (127.4, 41.0), (129.8, 40.8), (131.5, 42.0), (143.0, 47.0), (143.0, 60.0)]
YANGTZE_1363 = [(119.5, 32.24), (120.1, 32.0), (120.6, 31.98), (120.95, 31.75)]
ZHANG_N = [(123.0, 31.6), *YANGTZE_1363[:0:-1], (119.75, 32.35), (119.5, 32.6), (119.1, 32.75), (118.6, 32.85), (118.0, 32.7), (117.3, 32.65), (116.95, 32.7), (116.6, 33.0), (116.1, 33.2), (115.95, 33.8), (116.2, 34.3),
           (116.5, 34.7), (116.6, 35.1), (117.2, 35.0), (117.8, 34.8), (118.6, 34.95), (119.3, 35.1), (123.0, 35.0)]
ZHANG_S = [(123.0, 31.6), (120.95, 31.75), (120.5, 31.75), (120.15, 31.65), (120.0, 31.4), (119.95, 31.05), (119.85, 30.7), (119.55, 30.45), (119.45, 30.1), (119.8, 29.95), (120.0, 29.75), (120.15, 29.5), (120.5, 29.4), (120.85, 29.35),
           (121.0, 29.5), (120.9, 29.8), (120.88, 30.2), (121.3, 30.6), (123.0, 30.9)]  # the Cao'e river was the border with Fang Guozhen
FANG = [(120.88, 30.2), (120.9, 29.8), (121.0, 29.5), (120.85, 29.35), (120.55, 29.05), (120.4, 28.6), (120.4, 28.25), (120.1, 27.9), (119.75, 27.55), (120.2, 27.3), (120.6, 27.05), (123.5, 26.5), (123.5, 30.6), (121.3, 30.6)]
ZUO_JUNBI = [(116.0, 31.7), (116.5, 31.2), (117.1, 31.15), (117.6, 31.45), (117.85, 31.8), (117.75, 32.15), (117.2, 32.3), (116.5, 32.2)]
CHEN_ZHU = [(116.0, 30.95), (115.85, 30.3), (115.45, 29.85), (114.6, 29.35), (114.1, 28.7), (113.9, 28.0), (113.95, 27.5), (114.5, 27.45), (114.8, 27.9), (115.05, 28.2), (115.55, 28.2), (115.7, 27.7), (115.95, 27.2), (116.45, 26.9)]
FUJIAN_N = [(116.45, 26.9), (117.0, 27.25), (117.4, 27.75), (118.0, 28.15), (118.5, 28.25), (118.85, 27.85), (119.2, 27.5), (119.75, 27.55)]
CHEN_S = [(116.45, 26.9), (116.35, 26.4), (116.15, 25.9), (115.95, 25.0), (115.4, 24.6), (114.7, 24.6), (114.1, 24.5), (113.3, 24.4), (112.9, 24.9), (113.3, 25.4), (113.9, 25.75), (113.95, 26.6), (113.5, 26.75), (112.8, 27.15), (112.0, 27.4),
          (111.2, 27.6), (110.3, 27.6), (109.7, 28.0), (109.5, 28.8), (109.9, 29.6), (110.1, 30.4), (110.2, 31.3)]
CHEN_N = [(110.2, 31.3), (111.2, 31.2), (112.2, 31.0), (112.9, 31.0), (113.5, 31.45), (114.3, 31.6), (115.0, 31.5), (115.6, 31.2), (116.0, 30.95)]
XIA_1363 = [(110.2, 31.3), (109.9, 31.7), (109.2, 32.0), (108.3, 32.3), (107.3, 32.6), (106.0, 32.7), (105.0, 32.9), (104.0, 33.1), (103.4, 32.5), (103.1, 31.7), (102.7, 30.9), (102.3, 30.2), (102.5, 29.4), (102.9, 28.9), (103.6, 28.5), (104.3, 28.2),
            (105.0, 27.9), (105.8, 27.7), (106.6, 27.3), (107.5, 27.5), (108.0, 28.2), (108.6, 28.5), *CHEN_S[-4:-1]]
SHILING = [(111.2, 38.9), (112.0, 38.5), (112.7, 38.35), (113.4, 38.3), (113.8, 38.2)]  # the pass that the court named in 1360 as the line between Bolad's command and Chaghan's
KOKO = [*SHILING, (113.8, 37.6), (114.1, 37.0), (115.2, 36.9), (116.0, 37.3), (117.3, 37.9), (118.3, 38.3), (121.0, 38.6), (123.5, 37.8), (123.5, 34.0), (117.3, 32.7), (117.1, 31.6), (116.5, 31.0), (110.2, 31.0), (109.9, 31.7), (110.3, 32.6), (111.2, 33.2),
        (110.8, 33.8), (110.35, 34.6), *along(YELLOW, (110.27, 34.64), (111.1, 38.9))]
BOLAD = [*SHILING, (114.2, 38.8), (114.3, 39.5), (114.0, 40.2), (114.2, 40.9), (113.5, 41.3), (111.5, 41.3), (110.0, 41.0), (109.8, 40.3), (110.6, 39.7)]
SHAANXI_1363 = [(110.35, 34.6), (110.8, 33.8), (111.2, 33.2), (110.3, 32.6), (109.9, 31.7), (109.2, 32.0), (108.3, 32.3), (107.3, 32.6), (106.0, 32.7), (105.0, 32.9), (104.0, 33.1), (103.6, 34.0), (103.4, 35.0), (104.0, 36.0), (105.3, 36.6), (107.0, 37.0),
                (108.5, 37.6), (110.0, 38.7), *along(YELLOW, (111.1, 38.9), (110.27, 34.64))]
REBELS_1363 = [
    ("Zhang Shicheng", ZHANG_N), ("Zhang Shicheng", ZHANG_S), ("Fang Guozhen", FANG), ("Zuo Junbi", ZUO_JUNBI),
    ("Zhu Yuanzhang", [*CHEN_ZHU, *FUJIAN_N[1:], (120.1, 27.9), *FANG[6:2:-1], *ZHANG_S[-6:0:-1], *YANGTZE_1363[-1:0:-1], *ZHANG_N[5:11], (117.2, 32.4), *ZUO_JUNBI[5:0:-1]]),
    ("Chen Han", [*CHEN_N, *CHEN_ZHU[1:], *CHEN_S[1:-1]]), ("Ming Xia", XIA_1363),
    ("Kökö Temür", KOKO), ("Bolad Temür", BOLAD), ("Shaanxi generals", SHAANXI_1363),
]
_after = {"Ava": "Burmese kingdoms", "Đại Ngu": "Đại Việt", "Gujarat Sultanate": "Sultanate of Delhi", "Malwa Sultanate": "Sultanate of Delhi", "Jaunpur Sultanate": "Sultanate of Delhi", "Oirat Confederation": "Moghulistan"}
ASSIGN += [
    ((1363,), YUAN_1363, "Great Khanate", AllBut("Oirat Confederation", "Ming Chinese Empire", "Jurchens")),
    ((1363,), [*YALU[:6], (126.8, 41.0), (127.6, 40.75), (128.6, 40.7), (129.4, 40.8), (131.0, 40.0), (131.0, 33.0), (124.0, 33.0)], "Goryeo", AllBut("Great Khanate")),  # with the north-east, retaken in 1356
    ((1363,), rect(80.0, 34.0, 92.8, 41.6), "Moghulistan", AllBut("Great Khanate")),
    *[((1363,), WORLD, new, AllBut(old)) for old, new in _after.items()],
]
ASSIGN += [((1363,), a, n, AllBut("Great Khanate")) for n, a in REBELS_1363]
for n in ("Kökö Temür", "Bolad Temür", "Shaanxi generals", "Tibet"):
    OVERLORD_FIXES.setdefault(n, []).insert(0, (lambda y: y == 1363, "Great Khanate"))
OWN_COLOUR = {"Zhu Yuanzhang": lambda y: "zhu"}
IDENTITY_GROUPS.update({"Ming Chinese Empire": ["Ming Chinese Empire", "Zhu Yuanzhang"]})

# --- Found by asking for the owner of some two hundred smaller towns on every snapshot (December 2026)
KAIYUAN = [(123.0, 42.2), (123.6, 42.7), (124.25, 42.75), (124.45, 42.5), (124.3, 42.1), (124.1, 41.8), (123.3, 41.8)]  # the northern end of Ming Liaodong, garrisoned from 1388 to 1619
EAST_OF_THE_WALL = [(125.0, 44.0), (124.9, 41.6), (125.1, 40.75), (131.5, 40.75), (131.5, 44.0)]  # the Jianzhou Jurchens on the upper Yalu and the Tumen
TUMEN = [(127.2, 41.5), (128.1, 41.4), (128.3, 41.6), (128.1, 42.0), (128.9, 42.05), (129.4, 42.4), (129.85, 42.95), (130.3, 42.8), (130.6, 42.45)]
YUNNEI = [(108.6, 41.4), (108.6, 40.62), (109.4, 40.5), (110.0, 40.5), (110.8, 40.3), (111.3, 40.2), (111.3, 41.4)]  # the prefecture of Yunnei and Tiande, taken by the Khitan in 920
SEMIRECHYE = [(72.5, 42.4), (72.8, 43.6), (74.5, 44.6), (77.0, 45.0), (79.8, 44.6), (80.3, 43.0), (79.5, 41.8), (78.0, 40.9), (76.0, 40.5), (74.5, 40.6)]  # Balasagun, the eastern Karakhanids' capital
ASSIGN += [
    ((1400, 1420, 1449, 1500, 1550, 1600), KAIYUAN, "Ming Chinese Empire", AllBut("Jurchens", "Northern Yuan", "Nurgan Commission")),
    ((1400, 1449, 1500, 1550, 1600), EAST_OF_THE_WALL, "Jurchens", AllBut("Ming Chinese Empire", "Jurchens")), ((1420,), EAST_OF_THE_WALL, "Nurgan Commission", AllBut("Ming Chinese Empire", "Nurgan Commission")),
    ((1330,), [*YALU[:6], (125.5, 39.5), (124.5, 39.5)], "Goryeo", AllBut("Great Khanate")),
    ((1400, 1420), [*YALU, (127.0, 41.35), (128.2, 41.3), (128.9, 41.5), (129.4, 41.9), (130.2, 42.0), (130.5, 38.5), (124.0, 38.5)], "Korea", AllBut("Jurchens", "Nurgan Commission", "Ming Chinese Empire")),
    ((1449, 1500, 1550, 1600), [*YALU, *TUMEN, (130.9, 42.2), (130.5, 38.5), (124.0, 38.5)], "Korea", AllBut("Jurchens", "Ming Chinese Empire")),  # the Yalu and the Tumen, reached by the 1440s
    ((1449, 1500, 1550, 1600), [*YALU[5:], *TUMEN, (131.0, 44.0), (125.6, 44.0)], "Jurchens", AllBut("Korea")),
    ((1420, 1449, 1500, 1550), TENGCHONG, "Ming Chinese Empire", ()),  # a Ming post from 1403, a garrison command from 1445
    ((938, 950, 958, 970, 1000, 1044, 1100), YUNNEI, "Liao", AllBut("Xixia", "Dingnan", None)),
    ((1044, 1100), SEMIRECHYE, "Karkhanids", ()),
    ((1100,), [(79.4, 42.9), (79.4, 44.7), (81.0, 45.0), (82.3, 44.3), (82.5, 43.3), (81.0, 42.8)], "Karkhanids", AllBut("Cuman-Kipchak confederation")),  # the Ili valley, with Almaliq
    ((200,), [(109.5, 31.75), (110.45, 31.75), (110.45, 32.4), (109.5, 32.6)], "Zhang Lu", AllBut("Liu Biao")),  # Shangyong
]

# --- 154 BC: the seven kingdoms in revolt, in the spring. The kingdoms after Zhou Zhenhe's historical geography of the Western Han, in
# outline only; what no other line takes was governed from Chang'an. Donghai and Changshan had just been taken from Chu and Zhao. The
# Xiongnu still held the Ordos and the Hexi corridor, and the Yuezhi, driven from it, the Ili valley
LONGXI = [(103.5, 35.45), (103.9, 35.55), (104.6, 35.65), (105.7, 35.7), (105.5, 33.8), (103.7, 33.8)]  # Didao, up to the old wall at Lintao
ASSIGN += [((-260,), LONGXI, "Qin", ()), ((-221,), LONGXI, "Qin Empire", ()), ((-200, -119, -100), LONGXI, "Han", ())]
take_over(-154, -119)
take_over(25, -1)
HAN_NW_154 = [(103.5, 35.4), (103.9, 35.45), (104.6, 35.65), (105.7, 35.7), (106.3, 36.25), (107.3, 36.7), (108.2, 37.0), (109.0, 37.6), (109.8, 38.2), (110.6, 38.9), (111.1, 39.6), (110.7, 40.2)]  # Qin's old wall
XIONGNU_154 = [*HAN_NW_154, (110.7, 44.4), (107.5, 43.6), (104.0, 43.0), (101.0, 42.6), (98.0, 42.7), (94.5, 43.2), (92.2, 43.0), (92.3, 41.0), (92.8, 39.4), (95.5, 39.2), (98.0, 38.7), (100.2, 37.9), (101.8, 37.2), (102.6, 36.4),
               (103.0, 35.6)]
KINGDOMS_154 = [
    ("Wu (Han kingdom)", [(118.35, 32.95), (119.0, 33.4), (119.6, 33.65), (120.5, 34.0), (123.0, 33.5), (123.5, 29.2), (121.6, 29.2), (120.0, 29.3), (119.0, 28.6), (118.5, 28.9), (118.3, 29.5), (117.7, 29.7), (117.3, 30.1), (117.5, 30.75),
                          (118.0, 31.2), (118.4, 31.6), (118.4, 32.0), (118.0, 32.4)]),
    ("Chu (Han kingdom)", [(116.95, 34.0), (117.0, 34.6), (116.8, 35.0), (116.5, 35.4), (116.6, 35.8), (117.2, 36.0), (117.7, 35.7), (117.8, 35.2), (118.0, 34.6), (118.05, 34.1), (117.6, 33.7)]),
    ("Zhao (Han kingdom)", [(113.7, 36.2), (113.8, 36.9), (114.1, 37.5), (114.7, 37.6), (115.1, 37.2), (115.0, 36.5), (114.6, 36.15)]),
    ("Jinan (Han kingdom)", [(116.85, 36.5), (116.85, 36.9), (117.4, 37.15), (117.9, 37.05), (117.95, 36.7), (117.6, 36.4)]),
    ("Zichuan", [(118.55, 36.6), (118.6, 37.2), (119.1, 37.25), (119.15, 36.8), (119.0, 36.4), (118.7, 36.3)]),
    ("Jiaoxi", [(119.0, 36.4), (119.15, 36.8), (119.7, 36.95), (120.0, 36.7), (119.95, 36.2), (119.5, 36.12), (119.1, 36.15)]),
    ("Jiaodong", [(119.1, 37.25), (119.4, 38.0), (121.0, 38.4), (123.5, 38.0), (123.5, 36.5), (120.4, 35.6), (119.95, 36.2), (120.0, 36.7), (119.7, 36.95), (119.15, 36.8)]),
    ("Liang (Han kingdom)", [(114.4, 34.4), (114.5, 34.9), (115.3, 35.2), (115.9, 35.6), (116.5, 35.6), (116.5, 35.4), (116.8, 35.0), (116.8, 34.5), (116.4, 34.0), (115.8, 33.8), (115.2, 33.9), (114.8, 34.1)]),
    *[("Other Han kingdoms", a) for a in (
        [(117.95, 36.7), (117.9, 37.05), (117.6, 37.5), (118.3, 38.0), (119.4, 38.0), (119.1, 37.25), (118.6, 37.2), (118.55, 36.6), (118.2, 36.3)],  # Qi, which held out at Linzi
        [(118.0, 32.4), (118.4, 32.0), (118.4, 31.6), (118.0, 31.2), (117.5, 30.75), (117.0, 30.4), (116.2, 29.9), (115.3, 29.9), (114.5, 30.5), (114.2, 30.9), (114.5, 31.5), (115.2, 32.2), (115.9, 32.55), (116.5, 32.6),
         (117.2, 32.95), (117.8, 33.1), (118.35, 32.95)],  # Huainan, Hengshan, Lujiang
        [(112.0, 27.0), (111.9, 28.6), (112.6, 29.3), (113.4, 29.6), (114.0, 29.0), (114.0, 27.6), (113.7, 26.5), (112.6, 26.3)],  # Changsha
        [(111.4, 37.0), (111.5, 38.0), (112.0, 38.7), (113.2, 38.8), (113.7, 38.2), (113.6, 37.3), (112.9, 36.9), (112.0, 36.7)],  # Dai
        [(115.7, 39.2), (115.6, 39.9), (116.4, 40.2), (116.9, 40.0), (116.9, 39.4), (116.4, 39.0)],  # Yan
        [(115.1, 37.2), (115.0, 37.8), (115.6, 38.4), (116.3, 38.6), (116.6, 38.2), (116.2, 37.5), (115.7, 37.1)],  # Hejian and Guangchuan
        [(118.3, 35.9), (118.6, 36.2), (119.1, 35.9), (119.1, 35.4), (118.7, 35.2), (118.3, 35.4)],  # Chengyang
        [(116.2, 36.2), (116.3, 36.7), (116.85, 36.9), (116.85, 36.5), (117.0, 36.2), (116.6, 36.0)],  # Jibei
        [(110.2, 30.3), (110.2, 31.2), (111.5, 31.6), (112.6, 31.5), (113.0, 30.6), (112.8, 29.9), (111.4, 29.9)],  # Linjiang
        [(113.7, 32.6), (113.8, 33.3), (114.3, 33.6), (114.4, 34.0), (114.8, 34.05), (115.2, 33.85), (115.4, 33.5), (115.5, 32.8), (114.9, 32.4), (114.2, 32.3)])],  # Runan and Huaiyang
]
ASSIGN += [
    ((-154,), WORLD, "Bactria", AllBut("Yuezhi")), ((-154,), WORLD, "Yuezhi", AllBut("Wusun")),
    ((-154,), SOUTH_OF_GOBI, "Xiongnu", AllBut(None)), ((-154,), XIONGNU_154, "Xiongnu", {"Western Regions oasis states", "Yuezhi"}),
    ((-154,), [(119.2, 27.3), (119.0, 28.6), (120.0, 29.3), (121.6, 29.2), (121.5, 28.0), (120.6, 27.1)], "Dong'ou", ()),
    ((-154,), [(99.8, 38.2), (101.6, 37.7), (102.7, 36.8), (103.5, 35.7), (103.5, 35.3), (102.0, 34.8), (100.5, 35.0)], "Qiang", AllBut("Han")),
    ((-154,), LONGXI, "Han", ()),
]
ASSIGN += [((-154,), a, n, AllBut("Han")) for n, a in KINGDOMS_154]
in_year(-154, OVERLORD_FIXES, {"Liang (Han kingdom)": "Han", "Other Han kingdoms": "Han", "Wuhuan": "Xiongnu"})

# --- 25: the end of the year in which four men called themselves emperor. Liu Xiu had entered Luoyang in the tenth month, the Red Eyebrows
# Chang'an in the ninth; after the annals and biographies of the Book of the Later Han (1, 11-13, 21, 23). Where nobody of note
# ruled, the governors and great families of the commanderies kept to themselves
WEI_XIAO_25 = [(103.5, 33.9), (102.9, 34.6), (103.0, 35.6), (104.0, 36.2), (104.9, 36.7), (105.9, 36.7), (106.9, 36.3), (107.4, 35.7), (107.4, 35.2), (106.8, 34.9), (106.9, 34.2), (106.3, 33.9), (105.0, 33.8)]
RED_EYEBROWS_25 = [(106.9, 34.2), (106.8, 34.9), (107.4, 35.2), (108.3, 35.25), (109.2, 35.6), (110.1, 35.7), (110.5, 35.4), (110.3, 34.65), (110.4, 34.3), (109.7, 33.85), (108.5, 33.8), (107.4, 33.9)]
LIU_YONG_25 = [(114.2, 34.3), (114.4, 34.8), (115.0, 35.2), (115.5, 35.6), (116.3, 35.75), (116.9, 35.4), (117.3, 34.9), (117.9, 34.6), (118.0, 33.8), (117.6, 33.2), (116.8, 32.9), (116.0, 32.7), (115.2, 32.8), (114.5, 33.1), (114.3, 33.7)]
ZHANG_BU_25 = [(116.9, 36.9), (117.5, 37.4), (118.2, 38.1), (119.5, 38.1), (121.0, 38.5), (123.5, 38.5), (123.5, 35.0), (119.8, 34.9), (119.3, 35.0), (118.5, 35.2), (117.8, 35.3), (117.3, 34.9), (116.9, 35.4), (116.3, 35.75), (116.6, 36.4)]
LIU_XIU_25 = [(110.4, 34.3), (111.5, 33.9), (112.5, 33.85), (113.4, 34.0), (114.2, 34.3), (114.4, 34.8), (115.0, 35.2), (115.5, 35.6), (116.3, 35.75), (116.6, 36.4), (116.9, 36.9), (117.5, 37.4), (118.2, 38.1), (119.5, 38.9), (120.8, 38.3),
              (124.4, 39.5), (126.5, 42.0), (126.0, 44.0), (113.9, 43.0), (113.7, 40.6), (113.3, 39.7), (112.4, 39.1), (111.2, 39.0), (110.6, 38.7), (109.6, 38.2), (108.6, 37.4), (107.5, 36.6), (107.0, 36.2), (107.4, 35.7), (107.4, 35.2),
              (108.3, 35.25), (109.2, 35.6), (110.1, 35.7), (110.5, 35.4), (110.3, 34.65)]
CONTENDERS_25 = [
    ("Wei Xiao", WEI_XIAO_25), ("Red Eyebrows", RED_EYEBROWS_25), ("Liu Yong", LIU_YONG_25), ("Zhang Bu", ZHANG_BU_25),
    ("Lu Fang", [(104.9, 36.7), (105.1, 37.6), (105.9, 38.6), (106.8, 38.3), (107.1, 37.2), (107.0, 36.25), (105.9, 36.7)]),
    ("Dou Rong", [(90.0, 36.0), (90.0, 44.0), (103.5, 44.0), (104.6, 40.0), (105.1, 38.4), (105.1, 37.6), (104.9, 36.7), (104.0, 36.2), (103.0, 35.6), (102.9, 34.9), (101.0, 34.9)]),
    ("Chengjia", [(101.0, 29.2), (101.5, 32.0), (103.0, 33.0), (104.6, 32.9), (105.6, 32.6), (106.5, 32.4), (107.3, 32.2), (108.3, 32.0), (109.2, 31.6), (109.6, 31.0), (109.0, 30.2), (108.4, 29.3), (107.5, 28.6), (106.0, 28.2), (104.5, 28.0),
                  (103.2, 28.0), (103.0, 26.6), (102.2, 26.1), (101.2, 26.3), (100.6, 27.6)]),  # with Yuexi, whose chief had submitted
    ("Qin Feng", [(111.2, 31.3), (111.3, 32.1), (112.2, 32.2), (112.8, 31.8), (112.7, 31.0), (111.9, 30.9)]), ("Tian Rong", [(110.6, 30.4), (110.7, 31.1), (111.2, 31.3), (111.9, 30.9), (111.9, 30.2), (111.2, 30.1)]),
    ("Dong Xian", [(117.3, 34.9), (117.8, 35.3), (118.5, 35.2), (119.3, 35.0), (119.8, 34.9), (123.0, 34.9), (123.0, 33.9), (120.6, 33.9), (119.5, 33.6), (118.5, 33.6), (118.0, 33.8), (117.9, 34.6)]),
    ("Li Xian", [(116.0, 30.2), (115.7, 31.0), (115.9, 31.8), (116.6, 32.1), (117.4, 31.8), (117.8, 31.5), (117.5, 30.9), (116.9, 30.5)]),
    ("Wang Diao", [(124.2, 37.6), (124.3, 39.0), (124.8, 40.3), (126.0, 40.5), (127.5, 40.0), (127.6, 38.6), (126.9, 37.8), (126.0, 37.6)]),
    ("Han (Liu Xiu)", LIU_XIU_25), ("Local commanders", WORLD),
]
ASSIGN += [((25,), TARIM, "Western Regions oasis states", {"Wusun"})]
ASSIGN += [((25,), a, n, AllBut("Han")) for n, a in CONTENDERS_25] + [((25,), WORLD, "Han", AllBut("Han (Liu Xiu)"))]
in_year(25, OVERLORD_FIXES, {"Western Regions oasis states": "Xiongnu"})
