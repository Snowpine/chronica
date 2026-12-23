"""Europe's polity tables for scripts/build.py: which historical-basemaps snapshots to use and how to read them.

Names are keyed by the source NAME. Display names for every language live in locales/<lang>.json under "names";
a few names change with the year (Germany 1914 vs 1938) and get a variant key such as "Germany|weimar".
Lineage ids must match the "lineages" in region.json, which gives each one its colour and timeline lane.
"""

# the historical-basemaps snapshots used; negative years are BC (-500 = 500 BC, file world_bc500.geojson)
YEARS = [-700, -500, -400, -323, -300, -200, -100, -1, 100, 200, 300, 400, 500, 600, 700, 800, 900,
         1000, 1100, 1200, 1279, 1300, 1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815,
         1878, 1880, 1900, 1914, 1920, 1930, 1938, 1945, 1960, 1994, 2000]


# Lineage = a colour family that persists across renamings (and drives the timeline lanes). Dependencies whose overlord
# belongs to a lineage are drawn in a paler shade of its colour.
LINEAGE_NAMES = {
    "greek": ["Greek city-states", "Greek colonies", "Macedon and Hellenic League", "Empire of Alexander",
              "Kingdom of Antigonus", "Kingdom of Kassander", "Kingdom of Lysimachus", "Seleucid Kingdom",
              "Ptolemaic Kingdom"],  # the Greek world and Alexander's successor kingdoms
    "rome": ["Roman Republic", "Roman Empire", "Western Roman Empire", "Eastern Roman Empire", "Byzantine Empire"],
    "persia": ["Achaemenid Empire", "Parthia", "Parthian Empire", "Sasanian Empire", "Safavid Empire", "Persia", "Iran"],
    "franks": ["Franks", "Frankish Kingdom", "Carolingian Empire", "Middle Francia"],
    "russia": ["Principality of Vladimir-Suzdal", "Grand Duchy of Moscow", "Tsardom of Muscovy", "Russian Empire",
               "USSR", "Russia"],
    "ottoman": ["Ottoman Empire", "Ottoman Sultanate", "Republic of Turkey", "Turkey"],
    "mongol": ["Mongol Empire", "Khanate of the Golden Horde", "Golden Horde", "Blue Horde", "White Horde",
               "Ilkhanate", "Chagatai Khanate"],
    "hre": ["East Francia", "Holy Roman Empire"],
    "germany": ["Brandenburg", "Prussia", "German Empire", "Germany", "East Prussia", "West Germany", "East Germany"],
    "austria": ["Austrian Empire", "Austria Hungary", "Austro-Hungarian Empire", "Austria", "Habsburg Austria"],
    "france": ["West Francia", "Kingdom of France", "France"],
    "britain": ["Wessex", "England", "English territory", "Angevin Empire", "England and Ireland", "United Kingdom",
                "United Kingdom of Great Britain and Ireland"],
    "spain": ["Castilla", "Castile", "Castille", "Spain", "Spanish Habsburg", "Habsburg Netherlands"],
    "italy": ["Savoy", "Sardinia-Piedmont", "Kingdom of Sardinia", "Kingdom of Italy", "Italy", "Savoy-Piedmont"],
    "poland": ["Poland", "Poland-Lithuania", "Polish–Lithuanian Commonwealth"],
    "sweden": ["Swedes", "Swedes and Goths", "Sweden", "Sweden–Norway"],
    "denmark": ["Danes", "Denmark", "Denmark-Norway", "Kalmar Union"],
}
# overlord strings that appear in SUBJECTO but differ from a polity name
OVERLORD_LINEAGES = {"UK": "britain", "Austria": "austria", "Russia": "russia", "Habsburg Austria": "austria"}


# Identity = what counts as "the same state" when diffing snapshots (renamings are not territorial change).
IDENTITY_GROUPS = {
    "greeks": ["Greek city-states", "Greek colonies"],
    "macedon": ["Empire of Alexander", "Kingdom of Kassander", "Macedon and Hellenic League"],
    "rome": ["Roman Republic", "Roman Empire", "Western Roman Empire"],
    "byzantine": ["Eastern Roman Empire", "Byzantine Empire"],
    "persia": ["Parthia", "Parthian Empire", "Sasanian Empire", "Safavid Empire", "Persia", "Iran"],
    "franks": ["Franks", "Frankish Kingdom", "Carolingian Empire", "Middle Francia"],  # Middle Francia kept the imperial title
    "carthage": ["Carthaginian Empire", "Carthage"],
    "numidia": ["Kingdom of Syphax", "Numidia"],
    "dacia": ["Dacians", "Dacia"],
    "bosporus": ["Bosporan Kingdom", "Bosporian Kingdom"],
    "visigoths": ["Visigoths", "Visigothic Kingdom"],
    "lombards": ["Lombard principalities", "Lombard duchies"],
    "dumnonia": ["Dumonii", "Dumnonia"],
    "kent": ["Cantia", "Kent"],
    "brittany": ["Armorica", "Broërec", "Britany"],
    "norse": ["Norsemen", "Northmen"],
    "moravia": ["Moravians", "Great Moravia"],
    "bulgaria": ["Danube Bulgars", "Bulgar Khanate"],  # the First Bulgarian Empire
    "leon": ["Asturias", "León"],
    "cordoba": ["Emirate of Córdoba", "Caliphate of Córdoba"],
    "croatia": ["Croatian kingdom", "Croatia"],
    "norway": ["Kingdom of Norway", "Norway"],
    "pechenegs": ["Pechenegs", "Peshemegs"],
    "france": LINEAGE_NAMES["france"],
    "britain": LINEAGE_NAMES["britain"],
    "spain": ["Castilla", "Castile", "Castille", "Spain"],
    "hre": LINEAGE_NAMES["hre"],
    "prussia": ["Brandenburg", "Prussia"],
    "germany": ["German Empire", "Germany", "West Germany"],
    "austria": LINEAGE_NAMES["austria"],
    "italy": LINEAGE_NAMES["italy"],
    "ottoman": LINEAGE_NAMES["ottoman"],
    "russia": ["Grand Duchy of Moscow", "Tsardom of Muscovy", "Russian Empire", "USSR", "Russia"],
    "poland": LINEAGE_NAMES["poland"],
    "sweden": LINEAGE_NAMES["sweden"],
    "denmark": LINEAGE_NAMES["denmark"],
    "hungary": ["Magyars", "Hungary", "Kingdom of Hungary", "Imperial Hungary", "Royal Hungary"],
    "golden_horde": ["Khanate of the Golden Horde", "Golden Horde"],
    "kyivan_rus": ["Rus' Khaganate", "Kyivan Rus", "Kievan Rus"],
    "sami": ["Saami", "Sami", "Samis", "Sámi"],
    "uk_ireland": [],
    "algeria": ["Algeria", "Algeria (FR)", "Algeria (France)"],
    "morocco": ["Morocco", "Morocco (France)", "Wattasid Caliphate", "Watassid Morocco"],
    "libya": ["Libya", "Libya (IT)"],
    "novgorod": ["Novgorod", "Principality of Novgorod"],
    "belarus": ["White Russia", "Byelarus"],
    "tuareg": ["Touareg", "Tuareg Nomadic Tribes"],
    "zayyanid": ["Zayyanid Caliphate", "Abdelouadides"],
    "netherlands": ["Dutch Republic", "Batavian Republic", "Netherlands", "United Kingdom of Netherlands"],
    "switzerland": ["Swiss Confederation", "Helvetic Republic", "Switzerland"],
    "two_sicilies": ["Naples", "Kingdom of the Two Sicilies"],
    "tuscany": ["Florence", "Tuscany"],  # the Grand Duchy of Tuscany grew out of the Florentine state
    "milan": ["Milan", "Milano (Austria)"],
    "georgia": ["Kingdom of Iberia", "Georgian Kingdom", "Kingdom of Georgia", "Georgia"],
    "rus": ["Other Rus Principalities", "Rus Principalities"],
    "western_sahara": ["Spanish Sahara", "Western Sahara"],
    "sicily": ["County of Sicily", "Sicily"],
    "transylvania": ["Eastern Hungary", "Transylvania"],  # John Zápolya's kingdom became the principality
    "finland": ["Grand Duchy of Finland", "Finland"],
}

# Source labels that are wrong for a snapshot: NAME -> [(test(year), corrected NAME)], first match wins.
RENAMES = {
    "Rome": [(lambda y: y < -27, "Roman Republic"), (lambda y: True, "Roman Empire")],
    # the 300 layer splits the empire among the four tetrarchs; drawn here as one empire
    **{f"Rome ({t})": [(lambda y: True, "Roman Empire")] for t in ("Maximian", "Diocletianus", "Constantinus", "Galerius")},
    "Parthian Empire": [(lambda y: y > 224, "Sasanian Empire")],  # the Sasanians replaced the Parthians in 224
    "Persia": [(lambda y: y < 700, "Sasanian Empire")],
    "Sasanian Empire": [(lambda y: y > 651, "Umayyad Caliphate")],  # the 700 layer still shows Iran as Sasanian
    "Bulgars": [(lambda y: y in (800, 900), "Danube Bulgars")],  # the First Bulgarian Empire; earlier "Bulgars" are on the steppe
    "Western Roman Empire": [(lambda y: y > 476, "Brittonic kingdoms")],  # the 500 layer's name for post-Roman western Britain
    "Carolingian Empire": [(lambda y: y > 843, "Middle Francia")],  # what was left after the Treaty of Verdun
    "Hittites": [(lambda y: y == -700, "Neo-Hittite states")],
    "Kingdom of David and Solomon": [(lambda y: y == -700, "Kingdom of Judah")],  # Israel fell to Assyria in 722 BC
    "White Russia": [(lambda y: y == 1930, "USSR")],  # the 1930 layer labels the whole Soviet Union "White Russia"
    "Luxembourg": [(lambda y: y in (1650, 1700), "Habsburg Netherlands"),  # the polygon is the whole Spanish Netherlands
                   (lambda y: y in (1715, 1783), "Austrian Netherlands"), (lambda y: y == 1800, "France")],
    "Buwayhid Emirates": [(lambda y: y == 1200, "Khwarazmian Empire")],  # the Buyids fell in 1062
    "Ryazan": [(lambda y: y in (1279, 1300), "Rus Principalities")],  # one polygon for most of Rus under the Horde
    "Venetia": [(lambda y: y < 1797, "Venice")],  # still the Republic of Venice
    "Western Sahara": [(lambda y: y < 1976, "Spanish Sahara")],
    "Raška": [(lambda y: True, "Serbia")],  # the 1300 layer's name for the Serbian kingdom
    "state societies and Aramaean kingdoms": [(lambda y: y == -700, "Medes")],  # the polygon is the Zagros and Media
    "Hallstatt culture": [(lambda y: y == -400, "La Tène culture")],  # La Tène from about 450 BC
    "Italy": [(lambda y: y == -300, "Carthaginian Empire")],  # western Sicily
    "Dumonii": [(lambda y: 100 <= y <= 300, "Roman Empire"), (lambda y: y == 400, "Western Roman Empire")],  # Exeter was a Roman town
    "Cyprus": [(lambda y: y in (1000, 1100), "Byzantine Empire"), (lambda y: 1489 <= y < 1571, "Venice")],
    "Pomerania": [(lambda y: y == 1000, "Slavic tribes")],  # the Obotrites and Lutici between Elbe and Oder
    "Bulgar Khanate": [(lambda y: y == 1100, "Byzantine Empire")],  # annexed in 1018, free again from 1185
    "Armenia": [(lambda y: y == 1100, "Seljuk Empire"), (lambda y: y == 1200, "Shah-Armens"),  # Ani fell in 1064
                (lambda y: y == 1914, "Russian Empire"), (lambda y: y in (1930, 1938), "USSR")],
    "Duchy of Benevento": [(lambda y: y == 1100, "Duchy of Apulia"), (lambda y: y == 1200, "Sicily")],  # the Normans
    "Suren Kingdom": [(lambda y: y in (300, 400), "Sasanian Empire")],  # conquered in the 3rd century
    "Ghaznavid Emirate": [(lambda y: y == 1100, "Seljuk Empire"), (lambda y: y == 1200, "Khwarazmian Empire")],  # Khorasan, lost in 1040
    "Guanches": [(lambda y: y == 1500, "Castille"), (lambda y: y > 1500, "Spain")],  # Tenerife fell in 1496
    "Watassid Morocco": [(lambda y: y == 1600, "Morocco")],  # the Saadis from 1554
    "Hail": [(lambda y: y == 1930, "Saudi Arabia")],  # Ibn Saud took Hail in 1921 and the Hejaz in 1925
    "Hejaz": [(lambda y: y == 1930, "Saudi Arabia")],
    "Emirate of Bin Shal'an": [(lambda y: y == 1930, "Saudi Arabia")],
    "Fatimid Caliphate": [(lambda y: y == 1200, "Ayyubid Sultanate")],  # Saladin ended the Fatimids in 1171
    "Seljuk Caliphate": [(lambda y: y == 1400, "Ottoman Empire")],  # Rum ended in 1308; Bayezid I held Anatolia by 1398
    "Beylik of Aydin": [(lambda y: y == 1400, "Ottoman Empire")],  # annexed in 1390
    "Blue Horde": [(lambda y: y == 1400, "Khanate of the Golden Horde")],  # the two wings were one khanate again from 1380
    "White Horde": [(lambda y: y == 1400, "Khanate of the Golden Horde")],
    "Corsica": [(lambda y: 1284 <= y < 1768, "Genoa")],
    "Franche-Comté": [(lambda y: y > 1678, "France")],  # Peace of Nijmegen
    "Lübeck": [(lambda y: y == 1715, "Holy Roman Empire")],  # the polygon is Holstein and Mecklenburg
    "Austrian Netherlands": [(lambda y: y == 1800, "France")],  # annexed in 1795
    "Mecklenburg-Strelitz": [(lambda y: y in (1783, 1800), "Hanover")],
    "Swabia": [(lambda y: y == 1800, "Holy Roman Empire")],  # the many small states of the south-west
    "Lombardy": [(lambda y: y == 1800, "Cisalpine Republic")],
    "Modena": [(lambda y: y == 1800, "Cisalpine Republic")],
    "Azerbaijan": [(lambda y: y == 1914, "Russian Empire"), (lambda y: y in (1920, 1930), "USSR")],  # Soviet from April 1920
    "Georgia": [(lambda y: y == 1914, "Russian Empire"), (lambda y: y == 1930, "USSR")],
    "East Prussia": [(lambda y: True, "Germany")],
    "Republic of Turkey": [(lambda y: True, "Turkey")],
    "Mesopotamia (GB)": [(lambda y: y == 1938, "Iraq")],  # independent in 1932
}
# polygons named after the group they belong to (PARTOF) rather than their own label
GROUP_RENAMES = {"Baltic archeological cultures": "Baltic tribes"}
# source polygons that are not polities at all; they are dropped
NOT_POLITIES = {"Lake Segozerskoye", "Lake Vygozero"}  # the 700 layer draws two Karelian lakes as polities
# misspelt overlords (SUBJECTO): source spelling -> NAME
OVERLORD_RENAMES = {"Persi": "Persia"}  # the 400 layer makes Persia a dependency of "Persi"
# overlords the source gets wrong, by NAME: [(year test, overlord NAME, or "" for none)]
UK_IRELAND = "United Kingdom of Great Britain and Ireland"
OVERLORD_FIXES = {
    "Septinsular Republic": [(lambda y: True, "Ottoman Empire")],
    "Ionian Islands": [(lambda y: True, UK_IRELAND)],
    # the source makes these subject to themselves under another name
    **{n: [(lambda y: True, "")] for n in ("Kingdom of France", "English territory", "Kingdom of Hungary", "Suomi", "Spain",
                                           "Russian Empire", "Kingdom of Italy", "United Kingdom", "Hanover", "Czechs",
                                           "France", "Greek colonies", "Khanate of the Golden Horde", "Ilkhanate", "Chagatai Khanate",
                                           "Seljuk Empire")},
    "Slavs": [(lambda y: True, "")],
    **{n: [(lambda y: y == 700, "")] for n in ("Mauri", "Warsenis", "Aures", "Barghawata")},  # not yet conquered
    "Tulunids": [(lambda y: True, "Abbasid Caliphate")],
    "Burgandy": [(lambda y: y in (1100, 1200), "Holy Roman Empire")],  # from 1033
    "Croatia": [(lambda y: y == 1200, "Hungary")],  # from 1102
    "Comté de Toulouse": [(lambda y: True, "Kingdom of France")],
    "County of Flanders": [(lambda y: True, "France")],
    "Seljuk Caliphate": [(lambda y: y in (1279, 1300), "Ilkhanate")],
    "Rus Principalities": [(lambda y: y < 1400, "Khanate of the Golden Horde"), (lambda y: True, "")],
    "Novgorod": [(lambda y: y < 1400, "Khanate of the Golden Horde"), (lambda y: True, "")],
    "Serbia": [(lambda y: y == 1400, "Ottoman Empire")],
    "Sardinia": [(lambda y: y == 1400, "Aragón"), (lambda y: y == 1530, "Spain"), (lambda y: 1600 <= y <= 1700, "Spanish Habsburg")],
    "Sicily": [(lambda y: y == 1530, "Spain"), (lambda y: 1600 <= y <= 1700, "Spanish Habsburg")],
    "Naples": [(lambda y: y == 1530, "Spain"), (lambda y: 1600 <= y <= 1700, "Spanish Habsburg")],
    "Milan": [(lambda y: 1600 <= y <= 1700, "Spanish Habsburg")],
    "Portugal": [(lambda y: y == 1600, "Spanish Habsburg")],  # one king, 1580-1640
    "Habsburg Netherlands": [(lambda y: 1600 <= y <= 1700, "Spanish Habsburg")],
    "Astrakhan Khanate": [(lambda y: True, "")],
    "Crimean Khanate": [(lambda y: 1475 <= y < 1774, "Ottoman Empire")],
    "Principality of Wallachia": [(lambda y: 1492 <= y <= 1815, "Ottoman Empire")],
    "Moldova": [(lambda y: 1530 <= y <= 1815, "Ottoman Empire")],
    "Royal Hungary": [(lambda y: True, "Habsburg Austria")],
    "Eastern Hungary": [(lambda y: True, "Ottoman Empire")],
    "Transylvania": [(lambda y: True, "Ottoman Empire")],
    "Imereti": [(lambda y: y < 1774, "Ottoman Empire")],
    "Georgia": [(lambda y: y == 1783, "Russian Empire"), (lambda y: y == 1920, "")],  # Treaty of Georgievsk
    "Kingdom of Ireland": [(lambda y: True, "United Kingdom")],
    **{n: [(lambda y: 1715 <= y <= 1815, "Ottoman Empire")] for n in ("Algiers", "Tunis", "Tripolitania", "Cyrenaica")},
    "Egypt": [(lambda y: y in (1715, 1815), "Ottoman Empire"), (lambda y: y == 1900, UK_IRELAND),
              (lambda y: y in (1930, 1945), "")],  # occupied by Britain from 1882, a kingdom from 1922
    "Cisalpine Republic": [(lambda y: True, "France")],
    "Venetia": [(lambda y: y == 1800, "Austrian Empire")],  # Campo Formio, 1797
    "Bulgaria": [(lambda y: 1878 <= y < 1908, "Ottoman Empire")],
    "Eastern Rumelia": [(lambda y: True, "Ottoman Empire")],
    "Bosnia-Herzegovina": [(lambda y: 1878 <= y < 1908, "Austria Hungary")],  # occupied by Austria-Hungary
    "Cyprus": [(lambda y: 1878 <= y < 1914, UK_IRELAND)],
    "Grand Duchy of Finland": [(lambda y: True, "Russian Empire")],
    "Algeria": [(lambda y: 1830 <= y < 1962, "France")],
    "Tunisia": [(lambda y: 1881 <= y < 1956, "France")],
    "Morocco": [(lambda y: 1912 <= y < 1956, "France")],
    "Libya": [(lambda y: y == 1938, "Italy")],
    "Armenia": [(lambda y: y == 1920, "")],  # the first republic, until December
    "Iraq": [(lambda y: y == 1938, "")],
    "Israel": [(lambda y: y < 1948, "United Kingdom")],
    "Jordan": [(lambda y: y in (1920, 1930), UK_IRELAND), (lambda y: y in (1938, 1945), "United Kingdom")],
}

# Peoples, tribes and archaeological cultures rather than states: drawn pale, and their spread between snapshots
# (often just the source mapping them in one year and not the next) is not counted as a territorial change.
PEOPLES = {
    "Urnfield cultures", "N. European Bronze Age cultures", "Lusatian culture", "Chernoles culture", "Milograd culture",
    "La Tène culture", "Hallstatt culture", "Karasuk culture", "Proto-Scythian culture",
    "Finno-Ugric taiga hunter-gatherers", "Paleo-Siberian hunter-gatherers", "Saharan pastoral nomads",
    "Saharan Nomadic Tribes", "Arabian pastoral nomads", "Iranian pastoralists", "Tuaregs", "Tuareg Nomadic Tribes",
    "Touareg", "Bedouins", "Arabs", "Berbers", "Berber Tribes", "Saami", "Sami", "Samis", "Sámi", "Guanches",
    "Celts", "Germanic tribes", "Scythians", "Sarmates", "Cimerians", "Illyrians", "Norsemen", "Northmen",
    "Proto-Slavs", "Slavs", "Slavic tribes", "Slavonic tribes", "Baltic tribes", "Balts", "Finns", "Karelians", "Veps",
    "Medes", "Thrace", "Iberian peoples", "Permians", "Mari", "Mordvinians", "Bashkirs", "Chuds", "Ests", "Kryvichs", "Severians", "Polanes", "Polyanians",
}

# year-dependent display names: NAME -> [(test(year), tag)], first match wins
VARIANTS = {
    "Tsardom of Muscovy": [(lambda y: y < 1547, "early")],
    "Austrian Empire": [(lambda y: y < 1804, "habsburg")],
    "United Kingdom": [(lambda y: y < 1801, "great-britain")],
    "Germany": [(lambda y: y <= 1914, "empire"), (lambda y: y <= 1930, "weimar"), (lambda y: y == 1938, "nazi")],
    "Moldova": [(lambda y: y < 1900, "moldavia")],
    "Israel": [(lambda y: y < 1948, "mandate")],
    "Jordan": [(lambda y: y < 1946, "mandate")],
    "Kingdom of the Two Sicilies": [(lambda y: y < 1816, "naples")],
}


# geometry fixes, applied by scripts/build.py:
# unnamed source polygons that are really a known state: (years, a point inside it, NAME)
UNNAMED = [((1994, 2000), (7.45, 46.95), "Switzerland")]  # the source draws Switzerland as a sliver in these years
# polygons that swallow a neighbour: (year, NAME, neighbour NAME, a year whose outline of the neighbour is used);
# the part inside that outline goes back to the neighbour
REASSIGN = [
    (1530, "Astrakhan Khanate", "Georgia", 1500),  # the 1530 layer stretches Astrakhan over Georgia
    # early England, Scotland and Ireland are blank or one "Cantia" in these layers: the kingdoms of the 800 layer
    *[(y, old, new, 800) for y in (600, 700) for old in ("Cantia", None)
      for new in ("Mercia", "Northumbria", "Wessex", "Essex", "Welsh", "Celtic kingdoms", "Picts", "Scots", "Irlanda")],
    *[(500, None, new, 800) for new in ("Picts", "Scots", "Irlanda")],
    # northern Italy inside the Empire: the states of the 1530 layer
    *[(y, "Holy Roman Empire", new, 1530) for y in (1400, 1492, 1500) for new in ("Florence", "Milan", "Genoa", "Savoy")],
    # the Caucasus and Azerbaijan were Persian again by the peace of 1639; the 1715 layer has the line
    *[(y, "Ottoman Empire", "Safavid Empire", 1715) for y in (1530, 1650, 1700)],
    *[(y, "Ottoman Empire", "Crimean Khanate", 1600) for y in (1650, 1700, 1715)],  # left out of these layers
    # the Berlin borders of 1878, not those of San Stefano: what was still Ottoman in 1900
    *[(y, old, "Ottoman Empire", 1900) for y in (1878, 1880) for old in ("Bulgaria", "Greece")],
    (1920, "USSR", "Georgia", 1994), (1920, "USSR", "Armenia", 1994),
    *[(y, "Poland", "Germany", 1930) for y in (1920, 1938)],  # East Prussia
    *[(y, old, "Danzig", 1930) for y in (1920, 1938) for old in ("Poland", "Germany")],
    (1930, "USSR", "Finland", 1938),
    (1930, "United Kingdom of Great Britain and Ireland", "Ireland", 1938),
    *[(y, old, "Turkey", 1960) for y in (1930, 1938) for old in ("USSR", "Syria (France)", "Greece", "Mesopotamia (GB)", "Iraq")],
    *[(y, old, "Jordan", 1960) for y in (1920, 1930, 1938) for old in ("Mesopotamia (GB)", "Iraq")],
]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# Areas for CUT and ASSIGN, as rings of (longitude, latitude). They run out over the sea, and past the polity they cut where
# a neighbour already holds the land. The lines follow rivers and ranges where the border did; elsewhere they are
# approximate, at the scale of the map.
AEGEAN = rect(22.8, 35.9, 28.6, 40.6)
CRETE = rect(23.2, 34.7, 26.6, 35.8)
CYPRUS = rect(32.0, 34.4, 34.8, 35.8)
EUBOEA = [(23.05, 39.15), (23.25, 38.9), (23.45, 38.6), (23.6, 38.45), (23.8, 38.33), (24.1, 38.15), (24.3, 37.85), (24.8, 37.85), (24.8, 38.3),
          (23.6, 39.2)]
CORSICA = rect(8.3, 41.33, 9.8, 43.2)
SICILY_ISLAND = [(11.8, 36.4), (15.5, 36.4), (15.62, 38.0), (15.66, 38.26), (15.4, 38.7), (11.8, 38.7)]
SOUTH_ITALY = [(12.0, 38.9), (15.4, 38.7), (15.66, 38.26), (15.62, 38.0), (15.7, 36.4), (19.0, 36.4), (19.0, 41.2), (15.0, 43.0),
               (12.0, 43.0)]
# north of the lower Danube, from the Iron Gates to the delta
NORTH_OF_DANUBE = [(22.4, 44.55), (22.7, 44.2), (22.9, 43.85), (24.4, 43.72), (25.6, 43.63), (26.8, 44.08), (27.9, 44.15),
                   (28.05, 45.3), (29.7, 45.2), (31.5, 46.0), (31.5, 49.0), (22.4, 49.0)]
BOHEMIA = [(12.0, 50.4), (12.9, 50.5), (14.3, 51.05), (15.0, 51.0), (15.6, 50.75), (16.3, 50.6), (16.7, 50.1), (17.4, 50.3),
           (17.9, 49.95), (18.6, 49.9), (18.9, 49.5), (18.9, 48.0), (12.0, 48.0)]
SLAVONIA = [(15.3, 45.35), (15.7, 45.85), (15.7, 46.25), (16.3, 46.5), (17.2, 46.3), (17.2, 45.2), (16.0, 45.0)]
# east of the Rhône and Saône: the kingdom of Burgundy, then lands of the Empire
BEYOND_RHONE = [(4.8, 43.2), (4.65, 44.0), (4.8, 45.0), (4.85, 45.8), (5.0, 46.5), (5.4, 47.2), (5.9, 47.9), (7.5, 47.6), (7.3, 46.0),
                (7.7, 44.5), (7.7, 43.5), (6.0, 42.8)]
PROVENCE = [(4.8, 43.2), (4.65, 43.95), (5.0, 44.25), (5.8, 44.2), (6.9, 44.45), (7.7, 44.4), (7.7, 43.5), (6.0, 42.8)]
FLANDERS = [(1.4, 50.35), (2.0, 50.0), (2.9, 50.2), (3.3, 50.5), (3.7, 50.8), (4.1, 51.05), (4.2, 51.4), (3.3, 51.7), (1.4, 51.2)]
DALMATIA = [(14.6, 44.6), (15.5, 44.25), (16.3, 43.95), (16.6, 43.65), (17.2, 43.35), (17.4, 43.05), (17.1, 42.9), (16.0, 42.5),
            (14.3, 43.9)]
CILICIA = [(32.6, 36.4), (33.3, 36.8), (34.4, 37.4), (35.6, 37.8), (36.9, 37.5), (36.9, 36.95), (36.1, 36.4), (35.6, 36.2),
           (33.5, 35.9), (32.6, 36.0)]
ESTONIA = [(21.0, 57.75), (24.3, 57.9), (26.0, 57.75), (27.4, 57.5), (28.6, 58.0), (28.6, 59.8), (21.0, 59.8)]
SOUTH_FINLAND = [(19.0, 59.4), (19.0, 63.2), (24.0, 63.6), (29.5, 62.6), (31.0, 61.2), (28.5, 59.9)]
KARTLI = [(43.4, 40.9), (43.6, 42.7), (45.2, 42.6), (46.2, 41.9), (46.6, 41.2), (45.5, 41.0)]
ABKHAZIA = [(39.6, 43.7), (41.5, 43.4), (43.6, 42.8), (43.4, 41.7), (41.4, 41.4), (39.0, 41.9)]
IMERETI = [(40.4, 43.3), (42.0, 43.2), (43.4, 42.8), (43.4, 41.95), (42.4, 41.75), (41.4, 41.9), (40.0, 42.4)]
# the principalities on the lower Danube, from the Carpathians to the river
WALLACHIA = [(22.45, 44.5), (22.5, 45.0), (23.0, 45.4), (24.5, 45.55), (25.8, 45.45), (26.7, 45.65), (28.15, 45.42), (28.0, 44.7),
             (27.9, 44.15), (26.8, 44.08), (25.6, 43.63), (24.4, 43.72), (22.9, 43.85), (22.7, 44.2)]
MOLDAVIA_WEST = [(28.15, 45.42), (26.7, 45.65), (26.3, 46.3), (25.7, 47.2)]  # the Carpathians
MOLDAVIA = [*MOLDAVIA_WEST, (25.2, 47.9), (26.6, 48.5), (27.8, 48.35), (28.9, 47.7), (29.6, 46.9), (30.2, 46.4), (30.2, 45.2), (28.3, 45.2)]
MOLDAVIA_1538 = [*MOLDAVIA_WEST, (25.2, 47.9), (26.6, 48.5), (27.8, 48.35), (28.9, 47.7), (29.6, 46.9), (28.6, 46.4)]
MOLDAVIA_1775 = [*MOLDAVIA_WEST, (25.9, 47.55), (26.4, 48.15), (27.8, 48.35), (28.9, 47.7), (29.6, 46.9), (28.6, 46.4)]
PRUT = [(26.6, 48.2), (27.1, 47.95), (27.6, 47.3), (28.1, 46.7), (28.15, 45.42)]
MOLDAVIA_1812 = [(26.7, 45.65), (26.3, 46.3), (25.7, 47.2), (25.9, 47.55), (26.4, 48.15), *PRUT]
BESSARABIA = [*PRUT, (29.7, 45.15), (30.8, 46.0), (29.6, 46.9), (28.9, 47.8), (27.8, 48.5), (26.6, 48.5)]
# Habsburg Hungary: the west and north, with what was left of Croatia
ROYAL_HUNGARY_1530 = [(14.0, 45.2), (14.8, 44.7), (16.2, 44.9), (17.2, 45.3), (17.6, 45.9), (17.7, 46.8), (18.2, 47.6), (19.0, 48.1),
                      (20.2, 48.3), (20.9, 48.6), (21.2, 50.0), (17.0, 50.0), (14.0, 47.0)]
ROYAL_HUNGARY_1600 = [(14.0, 45.2), (14.9, 44.7), (15.9, 45.1), (16.6, 45.6), (16.6, 46.3), (17.0, 46.7), (17.7, 47.3), (18.0, 47.75),
                      (18.9, 48.0), (19.6, 48.25), (20.6, 48.3), (21.5, 48.2), (23.0, 48.05), (24.9, 47.8), (25.0, 50.0), (17.0, 50.0),
                      (14.0, 47.0)]
EASTERN_HUNGARY = [(17.6, 45.9), (18.8, 45.7), (19.3, 45.35), (20.5, 45.05), (21.3, 44.9), (22.45, 44.5), (27.5, 45.3), (27.0, 47.0),
                   (25.0, 50.0), (17.6, 50.0)]
TRANSYLVANIA = [(21.5, 48.2), (21.3, 47.5), (21.5, 46.6), (22.2, 46.0), (22.8, 45.5), (22.9, 45.2), (27.5, 45.3), (27.0, 47.0),
                (25.0, 50.0)]
PSKOV = [(27.6, 59.4), (27.5, 57.5), (28.0, 56.2), (30.8, 56.0), (31.5, 57.2), (30.8, 59.4)]
SYRIAN_DESERT = [(40.2, 35.2), (39.0, 34.3), (37.5, 33.2), (36.7, 32.5), (36.6, 31.0), (36.6, 26.0), (50.0, 26.0), (48.5, 29.9),
                 (46.0, 30.6), (43.0, 33.3), (41.0, 34.4)]
# Alsace and the Moselle, taken by Germany in 1871
ALSACE_LORRAINE = [(6.36, 49.5), (6.0, 49.46), (5.9, 49.1), (6.2, 48.95), (6.6, 48.75), (7.1, 48.5), (7.1, 48.3), (7.0, 47.95),
                   (6.95, 47.8), (7.1, 47.5), (7.35, 47.43), (7.8, 47.5), (8.4, 48.9), (8.3, 49.3)]
# north of the Greek border of 1832, from the gulf of Arta to that of Volos
NORTH_OF_GREECE = [(20.0, 39.75), (20.25, 39.4), (20.6, 38.98), (21.0, 38.95), (21.8, 39.05), (22.5, 39.05), (23.0, 38.97), (23.35, 39.15), (23.4, 39.4), (25.0, 39.7),
                   (25.0, 43.0), (20.0, 43.0)]
EASTERN_RUMELIA = [(23.7, 42.65), (23.7, 42.1), (24.5, 41.7), (25.3, 41.65), (25.9, 41.85), (26.6, 42.0), (27.1, 42.05), (27.9, 42.0),
                   (28.3, 42.0), (28.3, 42.78), (26.5, 42.85), (25.0, 42.78)]
# Russian Transcaucasia as the treaties of 1828 and 1878 left it: the Aras, with Kars and Batum
RUSSIAN_CAUCASUS = [(41.2, 41.45), (42.0, 41.2), (42.4, 40.6), (42.6, 40.1), (43.6, 40.0), (44.6, 39.75), (45.0, 39.5), (45.5, 39.0),
                    (46.0, 38.85), (46.5, 38.9), (47.0, 39.2), (47.8, 39.65), (48.3, 39.4), (48.0, 39.0), (48.3, 38.6), (48.9, 38.42),
                    (51.0, 38.4), (51.0, 41.5), (49.5, 44.5), (41.0, 44.5)]
# the same after 1813: Yerevan and Nakhchivan still Persian
RUSSIAN_CAUCASUS_1813 = [(41.6, 42.0), (43.4, 41.4), (44.6, 41.1), (45.6, 40.5), (45.9, 39.9), (46.2, 39.3), (46.5, 38.9),
                         *RUSSIAN_CAUCASUS[10:]]
# west bank of the Rhine from the Dutch border to Alsace
LEFT_BANK = [(5.7, 49.2), (5.7, 51.0), (6.0, 51.9), (6.35, 51.75), (6.65, 51.55), (6.72, 51.2), (6.97, 50.95), (7.1, 50.7), (7.6, 50.38),
             (7.9, 49.98), (8.27, 50.0), (8.45, 49.55), (8.47, 49.3), (8.25, 48.97), (7.5, 48.8), (6.0, 48.9)]

RYAZAN = [(37.0, 55.6), (37.0, 53.6), (38.4, 52.7), (40.6, 52.9), (41.9, 53.8), (42.4, 55.0), (42.6, 55.8), (41.0, 55.9)]

# CUT: (years, NAME or None for unrecorded land, area, new NAME or None): the part of NAME inside the area goes to the new
# NAME. Applied in order, so a later area may run over an earlier one's.
CUT = [
    # --- antiquity
    ((-700,), "Kingdom of Judah", [(30.0, 26.0), (38.0, 26.0), (38.0, 30.85), (34.9, 30.85), (34.4, 31.25), (30.0, 31.6)], None),
    ((-700,), "Medes", rect(32.0, 26.0, 36.0, 32.0), None),
    ((-400,), "Achaemenid Empire", rect(18.0, 26.0, 24.9, 34.0), "Greek colonies"),  # Cyrene
    ((-400,), "Achaemenid Empire", [(24.9, 20.0), (24.9, 33.0), (32.4, 33.0), (32.4, 30.0), (33.4, 28.2), (36.5, 24.0), (37.5, 20.0)],
     "Egypt"),  # independent from 404 to 343 BC
    ((-400,), "Achaemenid Empire", [(22.0, 39.9), (26.05, 39.95), (26.75, 40.42), (27.4, 40.55), (28.9, 40.9), (29.08, 41.05), (29.2, 43.0),
                                    (22.0, 43.0)], "Odrysian Kingdom"),
    ((-400,), "La Tène culture", [(-10.0, 35.9), (3.5, 35.9), (3.3, 42.45), (1.5, 42.6), (-0.5, 42.8), (-1.8, 43.3), (-1.8, 44.2), (-10.0, 44.2)],
     "Iberian peoples"),
    ((-400,), "La Tène culture", [(3.0, 53.3), (8.0, 52.3), (11.0, 51.8), (14.5, 52.0), (16.5, 54.8), (12.0, 58.2), (3.0, 58.0)],
     "Germanic tribes"),
    ((-400,), "La Tène culture", [(23.2, 41.0), (23.2, 43.75), (24.4, 43.72), (25.6, 43.63), (26.8, 44.08), (27.9, 44.15), (28.05, 45.3),
                                  (30.0, 45.2), (30.0, 41.0)], "Odrysian Kingdom"),  # Aegean to Danube
    ((-400,), "La Tène culture", [(13.0, 45.55), (15.5, 45.4), (18.0, 45.1), (20.3, 44.75), (21.4, 43.5), (21.4, 40.5), (18.0, 40.5),
                                  (13.0, 44.5)], "Illyrians"),
    ((-400,), "La Tène culture", [(21.0, 40.5), (21.0, 47.2), (24.0, 47.9), (28.0, 47.0), (31.0, 45.0), (28.0, 40.5)], "Thrace"),
    ((-400, -300), "Greek colonies", CORSICA, "Carthaginian Empire"),
    ((-300,), "Greek city-states", CORSICA, "Carthaginian Empire"),
    ((-300,), "Greek city-states", rect(7.0, 42.25, 13.0, 46.0), "Etrurians"),
    # Antigonus died at Ipsus in 301 BC; his son Demetrius kept the fleet, Cyprus and the islands
    ((-300,), "Kingdom of Antigonus", [(25.8, 41.0), (25.8, 38.0), (27.0, 36.2), (30.0, 35.9), (32.4, 35.9), (33.4, 36.9), (34.6, 37.5),
                                       (36.8, 37.9), (38.2, 38.3), (39.0, 41.0)], "Kingdom of Lysimachus"),
    ((-300,), "Kingdom of Antigonus", [(32.4, 35.9), (35.2, 35.85), (35.2, 34.7), (37.0, 34.3), (46.0, 32.0), (46.0, 41.0), (33.0, 41.0)],
     "Seleucid Kingdom"),
    ((-300,), "Kingdom of Antigonus", [(33.9, 28.0), (46.0, 28.0), (46.0, 34.9), (34.9, 34.9), (34.9, 33.5), (33.9, 32.5)], "Ptolemaic Kingdom"),
    ((-300,), "Kingdom of Antigonus", [(21.0, 36.2), (23.4, 36.2), (23.7, 37.4), (24.2, 37.55), (24.8, 38.0), (23.4, 39.2), (21.0, 38.6)],
     "Greek city-states"),
    ((-100,), "Seleucid Kingdom", [(38.0, 39.0), (37.9, 37.1), (38.2, 36.4), (38.9, 35.9), (40.1, 35.2), (40.8, 34.4), (41.0, 33.0),
                                   (44.0, 28.0), (63.0, 22.0), (66.0, 40.0), (50.0, 42.0)], "Parthia"),
    ((-100,), "Ptolemaic Kingdom", [(34.1, 31.2), (34.1, 32.8), (35.0, 32.85), (35.4, 33.15), (36.5, 33.0), (36.5, 31.4), (35.4, 31.0),
                                    (34.6, 31.0)], "Judea"),
    ((-100,), "Seleucid Kingdom", [(35.0, 32.85), (35.4, 33.15), (36.0, 33.0), (36.0, 31.4), (35.0, 31.4)], "Judea"),
    ((-100,), "Ptolemaic Kingdom", [(34.8, 32.8), (37.5, 32.8), (37.5, 35.6), (34.8, 35.6)], "Seleucid Kingdom"),
    ((-100,), "Ptolemaic Kingdom", CRETE, "Crete"),
    ((-100,), "Dacians", [(22.0, 40.0), (22.0, 44.2), (22.7, 44.2), (22.9, 43.85), (24.4, 43.72), (25.6, 43.63), (26.8, 44.08),
                          (27.9, 44.15), (30.0, 44.5), (30.0, 40.0)], "Odrysian Kingdom"),
    ((-100,), "minor states", [(34.6, 42.5), (34.4, 41.0), (35.4, 40.0), (37.0, 39.6), (39.0, 39.9), (40.5, 40.6), (41.6, 41.4),
                               (43.6, 41.8), (43.6, 43.5)], "Kingdom of Pontus"),
    ((-200, -100), "minor states", [(38.7, 38.3), (39.0, 39.9), (40.5, 40.6), (41.6, 41.4), (43.6, 41.2), (46.3, 40.9), (46.9, 39.4), (45.8, 38.4),
                               (44.0, 37.3), (39.5, 37.5)], "Armenia"),
    ((-200, -100), "minor states", [(43.0, 37.0), (44.0, 37.3), (45.8, 38.4), (46.9, 39.4), (48.6, 39.4), (52.0, 39.0), (52.0, 34.0), (43.0, 34.0)],
     "Atropatene"),
    ((-200, -100), "minor states", [(43.6, 41.2), (46.3, 40.9), (46.3, 44.0), (43.6, 44.0)], "Kingdom of Iberia"),
    ((-200, -100), "minor states", rect(45.5, 38.0, 52.0, 44.0), "Caucasian Albania"),
    # the Danube below Vienna, Rome's border
    ((-1, 100, 200), "Boihaenum", [(14.0, 45.0), (14.0, 48.35), (16.0, 48.35), (16.6, 48.15), (17.1, 48.05), (17.8, 47.78), (18.8, 47.8),
                                   (20.0, 47.7), (20.0, 45.0)], "Roman Empire"),
    ((-1, 100, 200, 300), "Armenia", [(41.0, 41.45), (43.3, 41.15), (45.5, 41.1), (46.3, 41.0), (46.3, 43.5), (41.0, 43.5)], "Kingdom of Iberia"),
    ((-1, 100, 200, 300), "Armenia", [(46.3, 43.5), (46.3, 40.6), (46.9, 39.6), (48.4, 39.0), (48.4, 37.5), (51.0, 37.5), (51.0, 43.5)],
     "Caucasian Albania"),
    # the 100 and 200 layers run Rome's border out to the Persian Gulf
    ((-1, 100, 200), "Roman Empire", SYRIAN_DESERT, None),
    ((100,), "Roman Empire", [(39.5, 40.6), (39.0, 39.7), (38.6, 39.0), (38.7, 38.4), (38.3, 38.0), (40.5, 37.9), (42.5, 37.9), (42.5, 41.4),
                              (41.6, 41.35), (40.4, 40.7)], "Armenia"),
    ((-1, 100), "Roman Empire", [(38.3, 38.0), (37.9, 37.2), (38.1, 36.5), (38.9, 35.95), (40.1, 35.25), (41.0, 34.4), (43.0, 33.3), (46.0, 30.6),
                                 (48.5, 29.9), (50.0, 28.0), (50.0, 38.0), (42.5, 37.9), (40.5, 37.9)], "Parthian Empire"),
    ((200,), "Roman Empire", [(41.0, 34.4), (41.5, 35.5), (42.2, 36.3), (42.7, 37.3), (44.0, 38.2), (50.0, 38.0), (50.0, 28.0), (48.5, 29.9),
                              (46.0, 30.6), (43.0, 33.3)], "Parthian Empire"),
    # Mesopotamia: Roman to Nisibis by the peace of 299, to the Khabur after 363
    ((300,), "Sasanian Empire", [(37.0, 39.5), (40.2, 38.4), (42.5, 38.0), (43.2, 37.3), (42.3, 36.3), (41.2, 35.2), (40.7, 34.6), (39.5, 33.9),
                                 (37.0, 33.0)], "Roman Empire"),
    ((400,), "Sasanian Empire", [(37.0, 39.5), (39.5, 38.9), (41.3, 38.4), (41.3, 37.2), (40.9, 36.6), (40.7, 35.2), (40.1, 34.6), (39.0, 33.6),
                                 (37.0, 33.0)], "Eastern Roman Empire"),
    # --- early Middle Ages
    ((500,), "Vandals", rect(11.8, 36.4, 15.8, 38.9), "Ostrogoths"),  # Sicily, bought from the Vandals in 476
    ((500,), "Ostrogoths", rect(4.0, 42.8, 7.5, 44.7), "Visigoths"),  # Provence, until 508
    ((500,), None, AEGEAN, "Eastern Roman Empire"),
    ((600,), "Eastern Roman Empire", [(-10.0, 36.2), (-6.7, 36.6), (-5.9, 36.55), (-5.2, 37.0), (-3.5, 37.25), (-2.2, 37.7), (-1.2, 38.3),
                                      (-0.3, 38.8), (1.0, 39.6), (1.0, 41.0), (-10.0, 41.0)], "Visigothic Kingdom"),
    ((600, 700), "Lombard principalities", [(13.4, 41.3), (14.3, 41.2), (14.6, 40.9), (14.95, 40.65), (14.6, 40.2), (13.4, 40.4)],
     "Eastern Roman Empire"),  # Naples
    ((600, 700), "Lombard principalities", CORSICA, "Eastern Roman Empire"),
    ((700,), "Umayyad Caliphate", rect(-10.5, 35.97, 5.0, 44.5), "Visigothic Kingdom"),  # conquered from 711
    ((700,), "Eastern Roman Empire", [(22.4, 45.5), (22.7, 44.2), (23.0, 43.2), (25.5, 42.78), (27.9, 42.75), (30.5, 43.5), (30.5, 46.0)],
     "Danube Bulgars"),  # from 681
    ((700,), "Eastern Roman Empire", [(13.7, 45.75), (14.8, 45.2), (15.8, 44.3), (17.6, 43.3), (19.6, 42.1), (20.0, 40.3), (20.8, 39.5),
                                      (22.0, 39.7), (22.6, 40.9), (23.8, 41.2), (25.2, 41.6), (26.5, 42.2), (27.4, 42.75), (27.0, 46.5),
                                      (13.7, 46.5)], "Slavs"),  # the inland Balkans
    ((800,), "Avars", rect(22.3, 41.5, 24.0, 43.4), "Byzantine Empire"),  # Serdica, until 809
    ((800,), "Avars", rect(12.0, 43.0, 19.0, 48.0), "Slavonic tribes"),
    ((800,), "Avars", rect(19.0, 46.0, 34.0, 50.0), "Slavonic tribes"),
    ((800,), "Avars", rect(19.0, 41.5, 31.0, 46.0), "Danube Bulgars"),
    ((800,), "Slavonic tribes", [(23.0, 45.2), (22.7, 44.2), (23.0, 43.2), (24.0, 42.6), (26.0, 42.2), (29.5, 42.5), (30.5, 45.5), (28.2, 46.0),
                                 (26.0, 45.7)], "Danube Bulgars"),
    ((800,), "Slavonic tribes", [(13.0, 45.5), (16.5, 45.6), (18.9, 45.5), (19.0, 46.2), (18.95, 47.8), (17.1, 48.1), (15.0, 48.4), (13.0, 48.4)],
     "Carolingian Empire"),  # the march of Pannonia
    ((800,), "Slavonic tribes", [(18.9, 45.4), (20.5, 45.0), (21.8, 46.0), (22.6, 47.4), (21.5, 48.1), (18.8, 47.9)], "Avars"),
    ((800, 900), "Khazars", ABKHAZIA, "Abkhazia"),
    ((800, 900), "Khazars", KARTLI, "Emirate of Tiflis"),
    ((800, 900), "Khazars", [(43.0, 38.0), (43.0, 41.0), (45.5, 41.0), (46.6, 41.2), (46.2, 41.9), (48.7, 42.2), (51.5, 42.2), (51.5, 38.0)],
     "Abbasid Caliphate"),
    ((900,), "Abbasid Caliphate", [(42.3, 39.8), (42.6, 41.2), (44.5, 41.1), (46.0, 40.4), (46.5, 39.4), (45.2, 39.0), (43.2, 39.1)], "Armenia"),
    ((900,), "Abbasid Caliphate", [(18.0, 20.0), (18.0, 38.0), (36.2, 37.2), (38.2, 36.5), (39.2, 35.6), (38.0, 34.0), (36.6, 32.0), (35.3, 29.0),
                                   (38.5, 20.0)], "Tulunids"),  # Egypt and Syria, 868-905
    ((900,), "Magyars", rect(24.0, 44.0, 36.0, 50.0), "Pechenegs"),  # the Magyars had just left for the Carpathian basin
    ((900,), "Avars", rect(18.0, 45.6, 29.0, 50.0), "Magyars"),
    ((900,), "Avars", rect(18.0, 42.0, 29.0, 45.6), "Danube Bulgars"),
    ((900,), "Byzantine Empire", CRETE, "Emirate of Crete"),  # 824-961
    ((900,), "Lombard duchies", [(15.4, 42.3), (15.9, 41.3), (16.2, 40.6), (16.3, 40.0), (19.0, 39.5), (19.0, 42.3)], "Byzantine Empire"),
    ((900,), "Middle Francia", [(15.4, 42.3), (15.9, 41.3), (16.2, 40.6), (16.3, 40.0), (19.0, 39.5), (19.0, 42.3)], "Byzantine Empire"),
    # --- 1000 to 1200
    ((1000,), "Holy Roman Empire", [(14.2, 45.35), *SLAVONIA[1:4], (17.6, 45.9), (18.0, 45.0), (15.0, 44.6)], "Croatia"),
    ((1000,), "Bulgar Khanate", NORTH_OF_DANUBE, "Peshemegs"),
    ((1000,), "Alans", rect(25.0, 46.0, 31.0, 49.0), "Peshemegs"),
    ((1000,), "Khazars", rect(34.0, 45.0, 50.0, 52.0), "Peshemegs"),  # Khazaria fell in 965-969
    ((1000,), "Khazars", rect(34.0, 39.0, 50.0, 45.0), "Alans"),
    ((1000,), "Baltic tribes", ESTONIA, "Ests"),
    ((1000, 1100, 1200), "Kingdom of France", BEYOND_RHONE, "Burgandy"),
    ((1200,), "Comté de Toulouse", BEYOND_RHONE, "Burgandy"),
    ((1000, 1100), "Kingdom of France", [(0.6, 42.8), (1.5, 42.55), (2.0, 42.4), (3.6, 42.45), (3.6, 40.5), (0.4, 40.5), (0.4, 41.8)],
     "County of Barcelona"),
    ((1000, 1100, 1200), None, AEGEAN, "Byzantine Empire"),
    ((1000, 1100, 1200), None, [(-5.7, 56.2), (-5.4, 57.6), (-5.4, 58.72), (-1.5, 58.72), (-1.5, 56.2)], "Scotland"),
    ((1100, 1200), None, rect(-8.5, 55.2, -0.5, 61.0), "Norway"),  # the Isles, ceded in 1098
    # the Turks in Anatolia, and the principalities of the First Crusade
    ((1100,), "Byzantine Empire", [(30.4, 40.0), (29.7, 39.2), (29.6, 38.2), (30.1, 37.6), (31.0, 37.15), (32.3, 36.8), (33.5, 36.95), (34.6, 37.4),
                                   (35.7, 37.9), (36.6, 38.3), (35.4, 39.0), (35.0, 40.0), (34.2, 41.2), (33.2, 41.0), (31.7, 40.5)],
     "Seljuk Caliphate"),
    ((1100,), "Byzantine Empire", [(34.2, 41.2), (35.0, 40.0), (35.4, 39.0), (36.6, 38.3), (38.5, 38.2), (39.2, 38.9), (38.9, 39.8), (38.4, 40.35),
                                   (36.8, 40.8), (35.5, 41.2)], "Danishmends"),
    ((1100,), "Byzantine Empire", [(38.9, 39.8), (39.2, 38.9), (38.5, 38.2), (37.4, 37.9), (39.5, 37.0), (44.0, 38.0), (44.0, 41.3), (41.8, 41.0),
                                   (40.0, 40.3), (38.4, 40.35)], "Seljuk Empire"),
    ((1100,), "Seljuk Empire", [(37.3, 37.9), (39.7, 37.7), (39.8, 36.9), (38.2, 36.5), (37.6, 36.5), (36.7, 36.9), (36.9, 37.5)], "County of Edessa"),
    ((1100,), "Byzantine Empire", [(37.3, 37.9), (39.7, 37.7), (39.8, 36.9), (38.2, 36.5), (37.6, 36.5), (36.7, 36.9), (36.9, 37.5)], "County of Edessa"),
    ((1100,), "Byzantine Empire", [(35.4, 36.45), (36.2, 36.75), (36.7, 36.9), (36.9, 36.2), (36.6, 35.6), (36.2, 35.35), (35.4, 35.45)],
     "Principality of Antioch"),
    ((1100,), "Fatimid Caliphate", [(34.6, 31.8), (34.9, 32.85), (35.4, 33.15), (35.75, 32.9), (35.6, 32.0), (35.55, 31.1), (34.8, 31.35)],
     "Kingdom of Jerusalem"),
    ((1100,), "Fatimid Caliphate", [(36.1, 37.5), (36.1, 34.5), (35.8, 33.5), (35.75, 32.6), (36.4, 32.0), (40.0, 32.0), (40.0, 37.5)],
     "Seljuk Empire"),  # Aleppo and Damascus
    ((1100,), "Byzantine Empire", [(36.7, 36.9), (36.9, 36.2), (36.6, 35.6), (36.2, 35.35), (36.1, 34.3), (40.0, 34.3), (40.0, 36.9)], "Seljuk Empire"),
    ((1100,), "Duchy of Apulia", SICILY_ISLAND, "County of Sicily"),
    ((1100,), "Byzantine Empire", SICILY_ISLAND, "County of Sicily"),
    ((1100,), "Byzantine Empire", SOUTH_ITALY, "Duchy of Apulia"),
    ((1100,), "Poland", BOHEMIA, "Holy Roman Empire"),
    ((1200,), "Poland", BOHEMIA, "Holy Roman Empire"),
    ((1100,), "Prussians", rect(9.0, 51.5, 14.5, 55.5), "Slavic tribes"),
    ((1100,), "Prussians", rect(14.5, 51.5, 18.9, 55.5), "Pomerania"),
    ((1200,), None, rect(9.0, 51.5, 14.2, 55.3), "Holy Roman Empire"),
    ((1200,), None, rect(14.2, 51.5, 18.9, 55.3), "Pomerania"),
    ((1200,), None, rect(18.9, 52.0, 22.0, 55.2), "Prussians"),
    ((1100, 1200), None, ESTONIA, "Ests"),
    ((1100, 1200), None, rect(18.9, 53.0, 29.5, 58.2), "Baltic tribes"),
    ((1100,), "Sámi", SOUTH_FINLAND, "Finns"),
    ((1100, 1200), "Holy Roman Empire", SLAVONIA, "Hungary"),
    ((1100,), "Alans", rect(20.0, 43.0, 35.0, 50.0), "Cuman-Kipchak confederation"),
    ((1100,), "Kievan Rus", [(26.0, 47.6), (28.5, 48.3), (31.0, 48.9), (33.5, 49.3), (36.5, 50.0), (45.0, 50.0), (45.0, 43.0), (26.0, 43.0)],
     "Cuman-Kipchak confederation"),
    ((1200,), None, rect(22.0, 43.4, 31.0, 47.5), "Cuman Khanates"),
    # Ryazan and Murom were principalities of Rus; Moscow and Tver belonged to Vladimir-Suzdal
    ((1100,), "Karakalpaks", rect(36.0, 50.0, 50.0, 58.0), "Kievan Rus"),
    ((1200,), "Other Rus Principalities", [(36.6, 59.2), (36.4, 57.9), (35.5, 57.3), (35.5, 56.6), (36.4, 56.2), (36.5, 55.5), (37.3, 55.2), (38.6, 55.3),
                                               (42.0, 55.3), (43.0, 59.2)],
     "Principality of Vladimir-Suzdal"),
    ((1200,), "Cuman Khanates", RYAZAN, "Other Rus Principalities"),
    ((1279, 1300), "Novgorod", [(35.4, 57.2), (35.2, 56.4), (36.2, 55.8), (39.0, 55.8), (39.0, 57.6), (37.2, 57.5)], "Rus Principalities"),
    # Iberia: the Christian kingdoms held the land down to the Tagus from 1085, the middle Ebro from 1118
    ((1100,), "Almoravid dynasty", [(-10.0, 40.1), (-7.0, 40.2), (-5.4, 39.95), (-5.2, 40.3), (-5.2, 43.0), (-10.0, 43.0)], "León"),
    ((1100,), "Almoravid dynasty", [(-5.4, 39.95), (-4.0, 39.7), (-2.9, 39.95), (-2.3, 40.6), (-2.2, 41.4), (-1.8, 42.5), (-6.0, 42.5)], "Castilla"),
    ((1100,), "Almoravid dynasty", [(-2.3, 41.4), (-1.6, 40.2), (-0.4, 40.35), (1.0, 40.6), (2.2, 41.0), (2.2, 42.6), (-2.3, 42.6)], "Taifa of Zaragoza"),
    ((1200,), "Almohad Caliphate", [(-7.0, 40.0), (-5.5, 39.85), (-5.5, 42.0), (-7.0, 42.0)], "León"),
    ((1200,), "Almohad Caliphate", [(-5.5, 39.85), (-4.0, 39.55), (-2.9, 39.65), (-1.9, 39.5), (-1.3, 40.05), (-1.7, 41.0), (-1.9, 42.5), (-5.5, 42.5)],
     "Castilla"),
    ((1200,), "Almohad Caliphate", [(-1.3, 40.05), (0.0, 40.45), (1.0, 40.6), (2.2, 41.0), (2.2, 42.6), (-1.9, 42.6), (-1.9, 41.0)], "Aragón"),
    ((1100,), "Fatimid Caliphate", rect(-3.0, 24.0, 7.6, 38.0), "Hammadids"),
    ((1100,), "Fatimid Caliphate", rect(7.6, 24.0, 18.6, 38.0), "Zirids"),
    ((1200,), "Ayyubid Sultanate", rect(-3.0, 24.0, 15.3, 38.0), "Almohad Caliphate"),
    ((1200,), "Celtic kingdoms", [(-6.2, 55.4), (-7.0, 54.6), (-7.4, 53.6), (-8.2, 53.0), (-9.0, 52.3), (-8.7, 51.3), (-7.0, 51.5), (-5.3, 52.0),
                                  (-5.3, 55.0)], "Angevin Empire"),
    # the Balkans about 1200: Bulgaria free again north of the mountains, Serbia under the Nemanjići
    ((1200,), "Bulgar Khanate", [(18.2, 42.2), (19.4, 41.8), (20.5, 42.0), (21.6, 42.3), (22.2, 43.3), (21.4, 43.9), (20.0, 43.9), (19.2, 43.6),
                                 (18.0, 43.2), (17.2, 43.1), (17.2, 42.2)], "Serbia"),
    ((1200,), "Bulgar Khanate", [(15.5, 45.4), (16.6, 44.0), (17.3, 43.4), (18.0, 43.2), (19.2, 43.6), (19.4, 44.3), (19.0, 45.4)], "Bosnia"),
    ((1200,), "Bulgar Khanate", [(18.5, 42.2), (19.4, 41.8), (20.5, 42.0), (21.6, 42.3), (22.6, 42.0), (23.6, 41.6), (25.0, 41.9), (25.0, 39.0),
                                 (18.5, 39.0)], "Byzantine Empire"),
    ((1200,), "Byzantine Empire", SICILY_ISLAND, "Sicily"),
    ((1200,), "Byzantine Empire", SOUTH_ITALY, "Sicily"),
    # the Levant after Saladin: the crusaders keep the coast
    ((1200,), "Ayyubid Sultanate", [(34.5, 31.95), (34.95, 32.0), (35.15, 32.8), (35.35, 33.2), (35.6, 33.9), (35.75, 34.12), (35.0, 34.2)],
     "Kingdom of Jerusalem"),
    ((1200,), "Ayyubid Sultanate", [(35.0, 34.2), (35.75, 34.12), (36.2, 34.5), (36.2, 34.9), (35.0, 35.0)], "County of Tripoli"),
    ((1200,), "Byzantine Empire", [(35.0, 34.2), (35.75, 34.12), (36.2, 34.5), (36.2, 34.9), (35.0, 35.0)], "County of Tripoli"),
    ((1200,), "Byzantine Empire", [(35.4, 36.35), (36.2, 36.65), (36.6, 36.4), (36.4, 35.9), (35.9, 35.75), (35.4, 35.75)], "Principality of Antioch"),
    ((1200,), "Byzantine Empire", CILICIA, "Armenian Kingdom of Cilicia"),
    ((1200,), "Byzantine Empire", [(35.0, 34.0), (35.0, 35.8), (36.4, 35.9), (36.6, 36.4), (36.2, 36.65), (36.9, 37.0), (36.9, 37.5), (39.0, 37.5), (39.0, 34.0)],
     "Ayyubid Sultanate"),
    ((1200,), "Byzantine Empire", [(29.8, 40.0), (29.2, 39.0), (29.2, 37.9), (30.3, 37.2), (32.0, 36.75), (33.3, 36.8), (34.4, 37.2), (36.0, 37.0),
                                   (45.0, 37.0), (45.0, 41.0), (41.5, 40.7), (39.0, 40.35), (37.3, 40.6), (35.9, 41.1), (34.0, 41.2), (32.0, 40.7),
                                   (30.8, 40.3)], "Seljuk Caliphate"),
    ((1200,), "Khwarazmian Empire", [(36.0, 35.0), (36.0, 38.6), (41.5, 38.4), (42.4, 37.5), (40.4, 37.1), (40.4, 36.4), (39.6, 35.3), (38.5, 34.0)],
     "Ayyubid Sultanate"),
    ((1200,), "Khwarazmian Empire", [(38.0, 34.8), (40.4, 34.5), (43.3, 34.6), (45.0, 35.5), (45.0, 36.5), (44.3, 37.3), (42.4, 37.5), (38.0, 37.5)], "Zengids"),
    ((1200,), "Khwarazmian Empire", [(38.0, 36.0), (40.4, 34.5), (43.3, 34.6), (45.3, 34.4), (46.4, 33.0), (48.4, 31.2), (48.9, 29.6), (46.5, 29.0),
                                     (38.0, 31.0)], "Abbasid Caliphate"),
    # --- 1279 to 1500
    ((1279,), "Mamluke Sultanate", [(34.5, 32.4), (35.05, 32.45), (35.25, 33.0), (35.35, 33.35), (35.6, 33.95), (35.0, 34.05)], "Kingdom of Jerusalem"),
    ((1279,), "Mamluke Sultanate", [(35.0, 34.1), (35.75, 34.1), (36.2, 34.5), (36.2, 34.95), (35.0, 35.05)], "County of Tripoli"),
    ((1279, 1300), "Seljuk Caliphate", CILICIA, "Armenian Kingdom of Cilicia"),
    ((1279, 1300), "Ilkhanate", [(35.0, 35.0), (35.0, 37.0), (38.0, 37.1), (38.2, 36.5), (38.9, 35.9), (40.0, 35.2), (39.5, 34.0), (36.0, 33.5)],
     "Mamluke Sultanate"),
    ((1400,), "Timurid Empire", [(35.0, 35.0), (35.0, 37.0), (38.0, 37.1), (38.2, 36.5), (38.9, 35.9), (40.0, 35.2), (39.5, 34.0), (36.0, 33.5)],
     "Mamluke Sultanate"),
    ((1400,), "Ottoman Empire", CILICIA, "Mamluke Sultanate"),
    ((1279, 1300), "France", BEYOND_RHONE, "Holy Roman Empire"),
    ((1400,), "France", PROVENCE, "Holy Roman Empire"),
    ((1279, 1300, 1400), "Holy Roman Empire", FLANDERS, "County of Flanders"),
    ((1279, 1300), "Holy Roman Empire", SLAVONIA, "Hungary"),
    ((1400,), "Holy Roman Empire", SLAVONIA, "Kingdom of Hungary"),
    ((1492, 1500), "Holy Roman Empire", SLAVONIA, "Imperial Hungary"),
    ((1279, 1300), "Hungary", [*MOLDAVIA_WEST, (25.2, 47.9), (26.0, 50.0), (31.0, 50.0), (31.0, 45.0)], "Khanate of the Golden Horde"),
    ((1300, 1400), "Sicily", SOUTH_ITALY, "Naples"),  # the Vespers of 1282 divided the kingdom
    ((1492, 1500), "Aragón", SOUTH_ITALY, "Naples"),
    ((1279, 1300, 1400), "Byzantine Empire", EUBOEA, "Venice"),
    ((1279, 1300, 1400), "Byzantine Empire", [(22.3, 38.35), (22.5, 38.75), (23.3, 38.75), (24.3, 38.2), (24.3, 37.5), (23.4, 37.8), (23.0, 38.05)],
     "Duchy of Athens"),
    ((1279, 1300), "Byzantine Empire", [(20.8, 38.25), (21.7, 38.34), (22.2, 38.33), (22.95, 38.05), (23.2, 37.9), (23.6, 37.2), (22.7, 37.4), (22.1, 37.3), (21.9, 36.6), (20.8, 36.6)],
     "Principality of Achaea"),
    ((1279, 1300, 1400), "Byzantine Empire", [(18.8, 40.2), (20.9, 40.0), (21.3, 39.2), (21.8, 38.4), (20.0, 38.35), (18.8, 39.0)], "Despotate of Epirus"),
    ((1300,), "Byzantine Empire", [(20.3, 42.4), (20.8, 41.5), (22.2, 41.45), (22.8, 42.4)], "Serbia"),
    ((1300, 1400), "Byzantine Empire", CRETE, "Venice"),
    ((1279, 1300), None, AEGEAN, "Byzantine Empire"),
    ((1400,), "Byzantine Empire", [(20.9, 42.3), (21.1, 41.0), (20.9, 40.0), (21.3, 39.2), (22.3, 38.8), (23.2, 38.8), (23.6, 39.4), (25.5, 39.9),
                                   (25.5, 42.3)], "Ottoman Empire"),
    ((1400,), "Byzantine Empire", rect(18.8, 40.0, 21.2, 42.1), "Albania"),
    ((1400,), "Byzantine Empire", rect(18.8, 42.1, 22.0, 44.0), "Serbia"),
    ((1400,), "Bosnia", [(19.2, 45.2), (19.1, 44.2), (19.4, 43.5), (19.6, 42.8), (20.0, 42.0), (23.0, 42.0), (23.0, 45.2)], "Serbia"),
    ((1400,), "Ottoman Empire", [(28.6, 40.9), (29.05, 40.97), (29.15, 41.3), (28.6, 41.35)], "Byzantine Empire"),  # Constantinople under siege
    ((1400,), "Khanate of the Golden Horde", [(28.0, 57.0), (30.0, 54.0), (36.5, 53.0), (39.0, 52.6), (42.5, 53.0), (46.0, 55.4), (47.0, 58.0), (47.5, 63.0),
                                              (28.0, 63.0)], "Rus Principalities"),
    ((1400,), "Rus Principalities", [(34.5, 55.2), (35.3, 56.3), (37.2, 57.1), (37.5, 58.3), (36.5, 59.5), (35.0, 63.0), (47.5, 63.0), (47.0, 58.0),
                                     (46.0, 55.4), (43.0, 55.1), (40.5, 55.2), (38.8, 54.8), (36.5, 54.6)], "Grand Duchy of Moscow"),
    ((1492, 1500), None, CRETE, "Venice"),
    ((1530, 1600), "Ottoman Empire", CRETE, "Venice"),
    ((1530,), "Ottoman Empire", CYPRUS, "Venice"),
    # --- 1530 to 1715
    ((1530,), "Ottoman Empire", ROYAL_HUNGARY_1530, "Royal Hungary"),
    ((1530,), "Ottoman Empire", EASTERN_HUNGARY, "Eastern Hungary"),  # John Zápolya, with Buda and Transylvania
    ((1600, 1650), "Ottoman Empire", ROYAL_HUNGARY_1600, "Royal Hungary"),
    ((1600, 1650), "Ottoman Empire", TRANSYLVANIA, "Transylvania"),
    ((1530,), "Ottoman Empire", [(42.3, 35.2), (44.0, 35.3), (45.6, 35.4), (47.5, 36.0), (50.0, 32.0), (49.5, 29.0), (44.0, 29.0), (40.0, 34.0)],
     "Safavid Empire"),  # Baghdad, until 1534
    ((1530,), "Ottoman Empire", [(7.8, 28.0), (7.8, 38.0), (12.0, 38.0), (12.0, 28.0)], "Hafsid Caliphate"),
    ((1530,), "Ottoman Empire", rect(-2.6, 28.0, 1.0, 36.6), "Zayyanid Caliphate"),
    ((1530,), "Poland-Lithuania", [(20.0, 56.35), (22.0, 56.35), (24.5, 56.25), (26.5, 55.75), (28.0, 56.2), (27.6, 57.4), (28.3, 59.8), (20.0, 59.8)],
     "Livonian Order"),
    ((1530,), "Denmark-Norway", rect(20.5, 55.9, 23.6, 58.0), "Livonian Order"),  # Denmark bought Courland's bishopric in 1559
    ((1600,), "Denmark-Norway", rect(20.5, 55.9, 23.6, 57.85), "Poland-Lithuania"),
    ((1530,), "Poland-Lithuania", PSKOV, "Tsardom of Muscovy"),
    ((1600,), "Poland-Lithuania", PSKOV, "Tsardom of Muscovy"),
    ((1650, 1700, 1715), "Sweden", [(27.6, 59.0), (27.5, 57.5), (27.3, 56.4), (31.0, 56.4), (31.0, 59.0)], "Tsardom of Muscovy"),
    # the 1530 layer gives the Nogais the land from Smolensk to the Volga
    ((1530,), "Nogai Horde", [(26.0, 59.0), (30.0, 53.5), (31.0, 50.2), (33.5, 50.5), (35.5, 50.9), (37.5, 51.9), (41.0, 53.2), (43.5, 54.0),
                              (46.0, 55.0), (46.5, 59.0)], "Tsardom of Muscovy"),
    ((1530,), "Nogai Horde", [(30.0, 47.0), (30.0, 52.0), (40.0, 52.6), (40.5, 48.5), (39.0, 46.5)], "Crimean Khanate"),
    ((1530,), "Astrakhan Khanate", rect(36.0, 41.0, 44.5, 48.0), None),  # Circassia
    ((1492, 1500), "Golden Horde", [(45.3, 45.0), (45.3, 47.6), (46.2, 48.7), (49.2, 47.9), (49.8, 45.8), (48.0, 44.5)], "Astrakhan Khanate"),
    ((1530,), "Nogai Horde", [(45.0, 44.5), (44.8, 47.6), (46.2, 48.7), (49.2, 47.9), (49.8, 45.8), (48.0, 44.5)], "Astrakhan Khanate"),
    ((1492, 1500), "Grand Duchy of Moscow", [(46.0, 54.0), (46.3, 57.2), (49.0, 58.3), (53.5, 57.9), (54.2, 55.5), (51.5, 54.0)], "Kazan Khanate"),
    ((1492, 1500), "Golden Horde", [(46.0, 54.0), (46.3, 57.2), (49.0, 58.3), (53.5, 57.9), (54.2, 55.5), (51.5, 54.0)], "Kazan Khanate"),
    ((1650,), "Tsardom of Muscovy", [(29.5, 56.4), (32.6, 56.2), (33.9, 55.6), (34.4, 54.6), (34.3, 53.3), (34.4, 52.2), (34.7, 51.3), (31.0, 50.5),
                                     (29.5, 53.0)], "Polish–Lithuanian Commonwealth"),  # Smolensk, 1618-1667
    ((1650, 1700, 1715), "Austrian Empire", rect(19.0, 53.4, 22.0, 54.7), "Polish–Lithuanian Commonwealth"),  # Warmia
    ((1700,), "Ottoman Empire", [(20.8, 38.25), (21.7, 38.34), (22.2, 38.33), (22.95, 38.05), (23.1, 37.9), (23.7, 37.2), (23.4, 36.0), (20.8, 36.0)], "Venice"),  # the Morea
    ((1600, 1650, 1700, 1715), None, IMERETI, "Imereti"),
    ((1600, 1650, 1700, 1715), "Ottoman Empire", IMERETI, "Imereti"),
    ((1600, 1650, 1700, 1715), None, rect(41.0, 41.0, 43.6, 42.0), "Ottoman Empire"),
    ((1715, 1783, 1800, 1815), None, rect(22.8, 34.7, 28.6, 40.7), "Ottoman Empire"),
    # --- 1783 to 1815
    ((1783,), "Poland", [(23.3, 57.0), (24.3, 56.88), (25.5, 56.5), (26.5, 56.0), (29.0, 55.8), (29.0, 59.8), (23.3, 59.8)], "Russian Empire"),
    ((1783,), None, [(14.4, 52.3), (14.7, 50.7), (16.5, 49.7), (19.6, 49.4), (19.6, 51.4), (17.5, 52.3)], "Prussia"),  # Silesia
    ((1783,), "Austrian Empire", [(14.0, 44.55), (15.6, 44.35), (16.4, 44.2), (17.2, 43.6), (18.0, 43.0), (18.8, 42.6), (18.6, 42.0), (14.0, 43.4)],
     "Venice"),
    ((1783,), "Russian Empire", [(28.3, 45.5), (28.3, 47.95), (30.9, 48.0), (31.9, 46.8), (31.6, 46.2), (30.2, 45.5)], "Ottoman Empire"),  # Ochakov, until 1792
    ((1783, 1800), "Russian Empire", IMERETI, "Imereti"),
    ((1783, 1800), "Ottoman Empire", IMERETI, "Imereti"),
    ((1783, 1800), "central Asian khanates", KARTLI, "Georgia"),
    ((1783, 1800), "central Asian khanates", [(42.0, 37.5), (50.8, 37.5), (50.8, 41.5), (49.5, 44.5), (42.0, 44.5)], "Caucasian khanates"),
    ((1800,), "Papal States", [(10.8, 44.2), (10.8, 45.1), (12.8, 45.1), (12.8, 43.95), (12.3, 43.9), (11.7, 44.1)], "Cisalpine Republic"),
    ((1815,), "Austrian Empire", rect(2.0, 49.3, 6.6, 51.7), "United Kingdom of Netherlands"),
    # --- 1878 to 1938
    ((1878, 1880), "Greece", NORTH_OF_GREECE, "Ottoman Empire"),  # Thessaly was Greek from 1881
    ((1878, 1880, 1900), None, rect(19.3, 35.9, 26.0, 39.6), "Greece"),
    ((1878, 1880, 1900), None, rect(24.3, 34.7, 28.6, 40.7), "Ottoman Empire"),
    ((1878, 1880, 1900), "Ottoman Empire", CYPRUS, "Cyprus"),
    ((1878, 1880, 1900), "France", ALSACE_LORRAINE, "Germany"),
    ((1914,), "France", ALSACE_LORRAINE, "German Empire"),
    ((1914,), "Bulgaria", [(26.0, 39.9), (26.35, 41.2), (26.6, 41.35), (26.35, 41.75), (26.6, 41.97), (27.2, 42.07), (28.1, 41.98), (29.5, 41.9),
                           (29.5, 40.5)], "Ottoman Empire"),
    ((1914,), "Kingdom of Italy", CORSICA, "France"),
    ((1914,), None, rect(19.3, 34.7, 27.2, 40.6), "Greece"),
    ((1920,), "Italy", rect(26.5, 35.8, 37.5, 40.6), "Ottoman Sultanate"),  # zones of occupation, never ceded
    ((1920,), None, rect(25.5, 39.0, 32.0, 41.8), "Ottoman Sultanate"),  # the occupied Straits
    ((1920,), "Armenia", [(37.0, 37.0), (37.0, 42.0), (41.5, 41.55), (42.4, 40.9), (42.5, 40.2), (43.5, 40.0), (44.6, 39.75), (45.0, 39.5), (46.0, 37.0)],
     "Ottoman Sultanate"),
    ((1920, 1930), "Mesopotamia (GB)", rect(35.0, 28.0, 37.5, 33.2), "Jordan"),
    ((1938,), "Iraq", rect(35.0, 28.0, 37.5, 33.2), "Jordan"),
]
# Islands and stretches of coast that the source leaves blank in some years: (area, [(first year, last year, holder)])
BRITISH = [(1715, 1800, "United Kingdom"), (1815, 1930, UK_IRELAND), (1938, 2000, "United Kingdom")]
BLANK_COASTS = [
    (rect(-5.35, 54.55, -3.4, 56.2), [(1000, 1200, "Scotland")]),  # Galloway
    (rect(-8.8, 55.4, -5.0, 58.6), [(1279, 1700, "Scotland"), *BRITISH]),  # the Hebrides, ceded by Norway in 1266
    (rect(-3.7, 58.7, -0.5, 61.0), [(1279, 1300, "Norway"), (1492, 1700, "Scotland"), *BRITISH]),  # Orkney and Shetland
    (rect(-4.9, 53.55, -4.2, 54.5), [(1100, 1200, "Norway")]),  # Man
    (rect(-4.9, 53.0, -3.9, 53.5), [(1000, 1200, "Celtic kingdoms")]),  # Anglesey
    (rect(-4.9, 53.0, -3.9, 54.5), [(1279, 1400, "English territory"), (1492, 1500, "England"), (1530, 1700, "England and Ireland"), *BRITISH]),
    (rect(-1.7, 50.5, -1.0, 50.8), [(1492, 1492, "England")]),  # Wight
    (rect(-7.8, 61.3, -6.2, 62.5), [(1100, 1300, "Norway"), (1492, 1800, "Denmark-Norway"), (1815, 2000, "Denmark")]),  # the Faroes
    (rect(12.0, 67.5, 26.0, 71.5), [(1783, 1783, "Denmark-Norway"), (1878, 1880, "Sweden–Norway")]),
    (rect(16.2, 56.0, 17.4, 57.5), [(1279, 1279, "Sweden")]),  # Öland
    (rect(17.9, 56.8, 19.5, 58.1), [(1492, 1492, "Denmark-Norway"), (1815, 1815, "Sweden–Norway"), (1920, 2000, "Sweden")]),  # Gotland
    (rect(21.6, 57.85, 23.5, 59.15), [(1000, 1200, "Ests"), (1279, 1279, "Teutonic Knights"), (1530, 1530, "Livonian Order"),
                                      (1783, 1880, "Russian Empire"), (1938, 1938, "Estonia")]),  # Ösel and Dagö
    (rect(19.3, 59.7, 23.2, 60.6), [(1783, 1783, "Sweden"), (1878, 1880, "Russian Empire")]),  # Åland
    (rect(13.0, 54.1, 13.8, 54.8), [(1400, 1530, "Holy Roman Empire"), (1815, 1815, "Prussia"), (1938, 1938, "Germany")]),  # Rügen
    (rect(14.6, 54.9, 15.3, 55.4), [(1815, 1815, "Denmark")]),  # Bornholm
    (rect(14.0, 44.5, 15.0, 45.4), [(1783, 1783, "Venice"), (1800, 1800, "Austrian Empire"), (1878, 1900, "Austria Hungary"),
                                    (1920, 1930, "Yugoslavia")]),  # Veglia
    (rect(7.0, 43.6, 8.2, 44.3), [(1650, 1715, "Sardinia-Piedmont")]),
    (rect(47.0, 68.4, 61.0, 70.7), [(1715, 1715, "Tsardom of Muscovy"), (1783, 1880, "Russian Empire")]),
    (rect(27.5, 35.8, 28.4, 36.5), [(1914, 1914, "Kingdom of Italy"), (1994, 2000, "Greece")]),  # Rhodes
    (rect(22.8, 35.9, 26.2, 39.4), [(1945, 1945, "Greece")]),
]
# Land that the source leaves out altogether in some years (islands mostly; in 1783 Corsica and Sardinia, in 1300
# Finland): (area, the snapshot that has it, [(first year, last year, holder or None)])
ROMAN = [(-100, -100, "Roman Republic"), (-1, 300, "Roman Empire"), (400, 700, "Eastern Roman Empire")]
DANISH = [(-700, 500, None), (1100, 1200, "Denmark"), (1492, 1492, "Denmark-Norway"), (1800, 1800, "Denmark-Norway"), (1945, 2000, "Denmark")]
IONIAN = [(1800, 1800, "Septinsular Republic"), (1815, 1815, "Ionian Islands"), (1878, 2000, "Greece")]
AEGEAN_ISLES = [(-700, -700, "Greek city-states"), (-500, -500, "Achaemenid Empire"), (-400, -400, "Greek city-states"),
                (-323, -323, "Empire of Alexander"), (-300, -300, "Kingdom of Lysimachus"), *ROMAN, (800, 1300, "Byzantine Empire"),
                (1400, 1400, "Genoa")]
MISSING_LAND = [
    ([(9.72, 55.0), (10.0, 55.6), (10.9, 55.65), (10.95, 55.1), (12.3, 55.0), (12.3, 54.5), (10.6, 54.6)], 1815, DANISH),  # Funen, Lolland
    (rect(14.6, 54.9, 15.3, 55.4), 1815, DANISH),  # Bornholm
    (rect(21.6, 57.85, 23.5, 59.15), 1938, [(-700, 700, None), (1100, 1200, "Ests"), (1300, 1500, "Teutonic Knights"), (1800, 1914, "Russian Empire"),
                                            (1920, 1930, "Estonia"), (1945, 1960, "USSR"), (1994, 2000, "Estonia")]),  # Ösel and Dagö
    (rect(17.9, 56.8, 19.5, 58.1), 1994, [(-1, -1, None), (1300, 1300, "Sweden"), (1960, 1960, "Sweden")]),  # Gotland
    (rect(19.0, 59.3, 33.0, 66.0), 1279, [(1300, 1300, "Sweden")]),  # Finland
    (rect(27.0, 61.0, 29.5, 63.0), 1600, [(1530, 1530, "Sweden")]),
    (rect(50.0, 70.0, 61.9, 72.0), 1783, [(700, 700, None), (1600, 1600, None), (1815, 1815, "Russian Empire"), (1938, 1938, "USSR")]),  # Novaya Zemlya
    ([(25.7, 38.75), (26.25, 38.75), (26.65, 38.95), (26.65, 39.45), (25.7, 39.45)], 1914,
     [*AEGEAN_ISLES, (1492, 1900, "Ottoman Empire"), (1920, 2000, "Greece")]),  # Lesbos
    ([(25.7, 38.1), (26.2, 38.1), (26.25, 38.75), (25.7, 38.75)], 1914,
     [*AEGEAN_ISLES, (1492, 1530, "Genoa"), (1600, 1900, "Ottoman Empire"), (1920, 2000, "Greece")]),  # Chios
    (rect(27.5, 35.8, 28.4, 36.5), 1994, [(-700, -700, "Greek city-states"), (-500, -500, "Achaemenid Empire"), (-400, -400, "Greek city-states"),
                                          (-323, -323, "Empire of Alexander"), (-300, -100, "Greek city-states"), *ROMAN[1:], (800, 1300, "Byzantine Empire"),
                                          (1945, 1945, "United Kingdom"), (1960, 1960, "Greece")]),  # Rhodes
    (rect(19.5, 39.3, 20.15, 39.85), 1914, [(-700, -300, "Greek city-states"), *ROMAN, (800, 1200, "Byzantine Empire"), (1279, 1279, "Sicily"),
                                            (1300, 1300, "Naples"), (1400, 1783, "Venice"), *IONIAN]),  # Corfu
    (rect(20.3, 37.6, 20.95, 38.5), 1914, [(-700, -300, "Greek city-states"), *ROMAN, (800, 1100, "Byzantine Empire"), (1200, 1279, "Sicily"),
                                           (1300, 1400, "Naples"), (1492, 1492, "Ottoman Empire"), (1500, 1783, "Venice"), *IONIAN]),  # Cephalonia, Zante
    (rect(3.7, 39.7, 4.5, 40.2), 1938, [(1715, 1715, "United Kingdom"), (1800, 1800, "United Kingdom")]),  # Minorca
    (rect(1.0, 38.5, 4.5, 40.2), 1938, [(-700, -200, None), *ROMAN[:1], (-1, 300, "Roman Empire"), (400, 400, "Western Roman Empire"),
                                        (700, 700, "Eastern Roman Empire"), (800, 900, None), (1279, 1500, "Aragón"), (1530, 1930, "Spain")]),  # the Balearics
    (rect(8.4, 41.32, 9.7, 43.1), 1800, [(1783, 1783, "France")]),  # Corsica
    (rect(8.0, 38.8, 9.9, 41.32), 1800, [(1783, 1783, "Kingdom of Sardinia")]),
    (rect(32.0, 34.4, 34.7, 35.8), -400, [(-500, -500, "Achaemenid Empire")]),  # Cyprus
    (rect(24.0, 40.3, 29.4, 42.7), -400, [(-500, -500, "Achaemenid Empire")]),  # Thrace, Persian from about 513 BC
    (rect(13.3, 44.7, 14.4, 45.7), 1783, [(1530, 1700, "Venice")]),  # Istria
    (rect(14.9, 42.9, 17.5, 44.4), 1783, [(1530, 1700, "Venice")]),  # Dalmatia
    (rect(-18.5, 27.3, -13.2, 29.5), 1994, [(500, 700, None)]),  # the Canaries
]

CUT += [
    ((1600, 1650, 1700, 1715), None, rect(-25.0, 63.0, -13.0, 67.0), "Denmark-Norway"),  # Iceland
    ((1400,), "Byzantine Empire", [(20.8, 38.36), (21.8, 38.38), (22.35, 38.42), (22.9, 38.75), (22.95, 39.6), (20.5, 39.6)], "Ottoman Empire"),  # Thessaly
    ((1200,), "Norway", rect(-25.0, 63.0, -13.0, 67.0), "Icelandic Commonwealth"),  # Norwegian from 1262
    ((1920,), "Ottoman Sultanate", rect(27.5, 35.8, 28.3, 36.5), "Italy"),  # Rhodes
    ((1530, 1600, 1650), "Holy Roman Empire", [(17.0, 47.6), (16.95, 48.3), (17.1, 48.8), (17.6, 48.95), (18.5, 49.4), (19.5, 49.4), (19.5, 47.6)],
     "Royal Hungary"),  # Pressburg
    ((1700,), "Holy Roman Empire", [(17.0, 47.6), (16.95, 48.3), (17.1, 48.8), (17.6, 48.95), (18.5, 49.4), (19.5, 49.4), (19.5, 47.6)], "Austrian Empire"),
    ((1530, 1600, 1650), "Holy Roman Empire", [(15.2, 44.8), (15.3, 45.45), (15.7, 45.85), (15.7, 46.2), (16.3, 46.5), (17.5, 46.6), (17.5, 44.8)],
     "Royal Hungary"),  # Croatia
    ((1700,), "Holy Roman Empire", [(15.2, 44.8), (15.3, 45.45), (15.7, 45.85), (15.7, 46.2), (16.3, 46.5), (17.5, 46.6), (17.5, 44.8)], "Austrian Empire"),
    ((1530,), "Nogai Horde", rect(46.5, 54.4, 52.0, 58.0), "Kazan Khanate"),
    ((1700, 1715), "Polish–Lithuanian Commonwealth", [(29.9, 50.1), (29.7, 50.5), (30.1, 50.8), (31.5, 50.8), (31.5, 50.1)], "Tsardom of Muscovy"),  # Kyiv
    ((1783,), "Poland", [(29.9, 50.1), (29.7, 50.5), (30.1, 50.8), (31.5, 50.8), (31.5, 50.1)], "Russian Empire"),
    ((1783,), "Austrian Empire", [(19.2, 50.0), (20.4, 50.05), (20.4, 50.5), (19.2, 50.5)], "Poland"),  # Kraków, Austrian from 1795
]
CUT += [((y,), None, area, name) for area, spans in BLANK_COASTS for a, b, name in spans for y in YEARS if a <= y <= b]
SPLIT = []
# scraps under this size (km2) that the redrawing leaves between two borders go to the neighbour they touch most
MERGE_SCRAPS = 150
# ASSIGN: (years, area, NAME or None, keep): all land inside the area goes to NAME, or becomes unrecorded land for None, whoever
# held it, except the polities named in keep. Applied after CUT, in order.
ASSIGN = [
    ((1400, 1492, 1500), rect(27.5, 35.8, 28.3, 36.5), "Knights Hospitaller", []),  # Rhodes, 1310-1522
    ((-700,), [(33.9, 31.1), (33.0, 34.0), (35.0, 36.3), (36.2, 37.3), (37.2, 37.7), (38.6, 37.8), (40.5, 38.1), (42.3, 38.0), (43.5, 37.5), (44.5, 36.8),
               (45.6, 35.7), (45.6, 34.6), (44.6, 33.9), (44.0, 33.4), (42.5, 33.9), (41.0, 34.3), (39.5, 34.8), (38.3, 34.2), (37.3, 33.2),
               (36.5, 32.3), (36.1, 31.6), (35.6, 30.8), (34.4, 30.8)], "Assyria", ["Egypt"]),
    ((-700,), [(34.7, 31.6), (35.0, 31.95), (35.55, 31.95), (35.5, 30.95), (34.9, 30.85), (34.6, 31.2)], "Kingdom of Judah", []),
    # Narbonensis, Roman since 121 BC
    ((-100,), [(0.5, 42.3), (0.8, 43.6), (1.6, 44.1), (3.5, 44.3), (4.6, 45.6), (5.9, 46.2), (7.0, 45.9), (8.0, 44.5), (7.8, 43.2), (6.0, 42.3)],
     "Roman Republic", []),
    # Britain up to Hadrian's Wall
    ((400,), [(-3.4, 54.95), (-1.2, 55.1), (0.8, 54.2), (2.6, 53.0), (2.0, 50.8), (-2.0, 50.2), (-6.5, 49.5), (-5.6, 51.6), (-5.6, 53.6), (-4.0, 53.9), (-3.6, 54.7)],
     "Western Roman Empire", []),
    # Azerbaijan and eastern Anatolia about 1200, and Georgia under Queen Tamar
    ((1200,), [(41.3, 41.4), (42.0, 41.1), (43.0, 40.4), (44.4, 40.3), (45.6, 40.9), (46.8, 41.2), (46.4, 42.0), (45.0, 42.8), (43.0, 43.3), (40.5, 43.6),
               (39.5, 43.5)], "Georgia", []),
    ((1200,), [(41.6, 39.9), (43.0, 40.4), (44.0, 40.3), (44.0, 38.5), (44.3, 37.3), (42.4, 37.5), (41.5, 38.2)], "Shah-Armens", []),
    ((1200,), [(46.6, 40.8), (46.8, 41.2), (46.4, 42.0), (47.5, 42.6), (51.0, 42.4), (51.0, 39.3), (48.6, 39.7)], "Shirvan", []),
    ((1200,), [(44.0, 40.3), (44.4, 40.3), (45.6, 40.9), (46.8, 41.2), (46.6, 40.8), (48.6, 39.7), (51.0, 39.3), (49.5, 37.6), (48.0, 36.6), (45.0, 36.5), (44.3, 37.3),
               (44.0, 38.5)], "Eldiguzids", []),
    ((1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815), WALLACHIA, "Principality of Wallachia", []),
    ((1400, 1492), MOLDAVIA, "Moldova", []),
    ((1500, 1530, 1600, 1650, 1700, 1715), MOLDAVIA_1538, "Moldova", []),
    ((1783, 1800), MOLDAVIA_1775, "Moldova", []),
    ((1815,), MOLDAVIA_1812, "Moldova", []),
    ((1815,), BESSARABIA, "Russian Empire", ["Austrian Empire"]),
    ((1492, 1500, 1530, 1600, 1650, 1700), DALMATIA, "Venice", []),
    ((1492, 1500, 1530, 1600, 1650, 1700, 1715), CORSICA, "Genoa", []),
    ((1800,), LEFT_BANK, "France", ["Batavian Republic"]),
    ((1815,), RUSSIAN_CAUCASUS_1813, "Russian Empire", ["Ottoman Empire"]),
    ((1878, 1880, 1900), RUSSIAN_CAUCASUS, "Russian Empire", []),
    ((1878, 1880), EASTERN_RUMELIA, "Eastern Rumelia", []),
    ((1900,), EASTERN_RUMELIA, "Bulgaria", []),  # united in 1885
]
# snapshots built from another year's historical-basemaps file: year -> source year
BASE = {}
# the year of the "today's borders" layer when the timeline ends before today; None uses the last snapshot
MODERN = None
