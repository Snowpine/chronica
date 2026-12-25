"""Europe's polity tables for scripts/build.py: which historical-basemaps snapshots to use and how to read them.

Names are keyed by the source NAME. Display names for every language live in locales/<lang>.json under "names";
a few names change with the year (Germany 1914 vs 1938) and get a variant key such as "Germany|weimar".
Lineage ids must match the "lineages" in region.json, which gives each one its colour and timeline lane.
"""

# the historical-basemaps snapshots used; negative years are BC (-500 = 500 BC, file world_bc500.geojson)
YEARS = [-700, -600, -500, -431, -400, -336, -323, -300, -218, -200, -146, -100, -50, -1, 70, 100, 117, 200, 271, 300, 378, 400, 451, 476, 500, 540, 555, 600, 641, 700, 751, 800,
         843, 900, 962, 1000, 1095, 1100, 1187, 1200, 1212, 1279, 1300, 1347, 1400, 1453, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1756, 1783, 1800, 1812, 1815,
         1861, 1871, 1878, 1880, 1900, 1914, 1920, 1930, 1938, 1942, 1945, 1960, 1991, 1994, 2000]


# Lineage = a colour family that persists across renamings (and drives the timeline lanes). Dependencies whose overlord
# belongs to a lineage are drawn in a paler shade of its colour.
LINEAGE_NAMES = {
    "greek": ["Greek city-states", "Greek colonies", "Athens and allies", "Sparta and allies", "Sparta", "Epirus",
              "Macedon", "Macedon and Hellenic League", "Empire of Alexander",
              "Kingdom of Antigonus", "Kingdom of Kassander", "Kingdom of Lysimachus", "Seleucid Kingdom",
              "Ptolemaic Kingdom"],  # the Greek world and Alexander's successor kingdoms
    "rome": ["Roman Republic", "Roman Empire", "Western Roman Empire", "Eastern Roman Empire", "Byzantine Empire",
             "Empire of Nicaea", "Despotate of the Morea"],
    "persia": ["Achaemenid Empire", "Parthia", "Parthian Empire", "Sasanian Empire", "Safavid Empire", "Persia", "Iran"],
    "franks": ["Franks", "Frankish Kingdom", "Carolingian Empire", "Middle Francia"],
    "russia": ["Principality of Vladimir-Suzdal", "Grand Duchy of Moscow", "Tsardom of Muscovy", "Russian Empire",
               "USSR", "Russia"],
    "ottoman": ["Ottoman Beylik", "Ottoman Empire", "Ottoman Sultanate", "Republic of Turkey", "Turkey"],
    "mongol": ["Mongol Empire", "Khanate of the Golden Horde", "Golden Horde", "Blue Horde", "White Horde",
               "Ilkhanate", "Chagatai Khanate"],
    "hre": ["East Francia", "Holy Roman Empire"],
    "germany": ["Brandenburg", "Prussia", "German Empire", "Germany", "East Prussia", "West Germany", "East Germany"],
    "austria": ["Austrian Empire", "Austria Hungary", "Austro-Hungarian Empire", "Austria", "Habsburg Austria"],
    "france": ["West Francia", "Kingdom of France", "France", "Vichy France"],
    "britain": ["Wessex", "England", "English territory", "Angevin Empire", "England and Ireland", "United Kingdom",
                "United Kingdom of Great Britain and Ireland"],
    "spain": ["León and Castile", "Castilla", "Castile", "Castille", "Spain", "Spanish Habsburg", "Habsburg Netherlands"],
    "italy": ["Savoy", "Sardinia-Piedmont", "Kingdom of Sardinia", "Kingdom of Italy", "Italy", "Savoy-Piedmont"],
    "poland": ["Poland", "Poland-Lithuania", "Polish–Lithuanian Commonwealth"],
    "sweden": ["Swedes", "Swedes and Goths", "Sweden", "Sweden–Norway"],
    "denmark": ["Danes", "Denmark", "Denmark-Norway", "Kalmar Union"],
}
# members of a lineage that are drawn in a colour of their own all the same, where two of them stand side by side as rivals:
# NAME -> function of the year giving a colour of region.json's "colours", True for one of the neutral tones, or False
OWN_COLOUR = {"Middle Francia": lambda y: "lothar", "Athens and allies": lambda y: "athens", "Sparta and allies": lambda y: "sparta", "Sparta": lambda y: "sparta",
              "Epirus": lambda y: True, "Macedon": lambda y: y in (-431, -400),
              "Western Roman Empire": lambda y: y == 476 and "nepos"}  # Dalmatia, beside the Eastern Empire
# overlord strings that appear in SUBJECTO but differ from a polity name
OVERLORD_LINEAGES = {"UK": "britain", "Austria": "austria", "Russia": "russia", "Habsburg Austria": "austria"}


# Identity = what counts as "the same state" when diffing snapshots (renamings are not territorial change).
IDENTITY_GROUPS = {
    "greeks": ["Greek city-states", "Greek colonies"],
    "macedon": ["Kingdom of Macedon", "Macedon", "Empire of Alexander", "Kingdom of Kassander", "Macedon and Hellenic League"],
    "sparta": ["Sparta and allies", "Sparta"],
    "rome": ["Roman Republic", "Roman Empire", "Western Roman Empire"],
    "byzantine": ["Eastern Roman Empire", "Byzantine Empire", "Empire of Nicaea",
             "Despotate of the Morea"],
    "persia": ["Parthia", "Parthian Empire", "Sasanian Empire", "Safavid Empire", "Persia", "Iran"],
    "franks": ["Franks", "Frankish Kingdom", "Carolingian Empire"],
    "carthage": ["Carthaginian Empire", "Carthage"],
    "numidia": ["Kingdom of Syphax", "Numidia"],
    "dacia": ["Dacians", "Dacia"],
    "babylonia": ["Babylonia", "Neo-Babylonian Empire"],
    "medes": ["Medes", "Median Kingdom"],
    "bosporus": ["Bosporan Kingdom", "Bosporian Kingdom"],
    "visigoths": ["Visigoths", "Visigothic Kingdom"],
    "lombards": ["Lombards", "Lombard principalities", "Lombard duchies"],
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
    "spain": ["León and Castile", "Castilla", "Castile", "Castille", "Spain"],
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
    "Tunis": ["Tunis", "Tunisia"],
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
    "Serbia": ["Serbian Empire", "Serbia"],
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
    "Carolingian Empire": [(lambda y: y > 843, "Kingdom of Italy (medieval)")],  # most of the polygon is shared out below, under 900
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
    "La Tène culture": [(lambda y: y == -700, "Hallstatt culture")],
    "Urnfield cultures": [(lambda y: y == -700, "Hallstatt culture")],  # followed the Urnfield people around 750 BC
    "Italy": [(lambda y: y == -300, "Carthaginian Empire")],  # western Sicily
    "Dumonii": [(lambda y: 100 <= y <= 300, "Roman Empire"), (lambda y: y == 400, "Western Roman Empire")],  # Exeter was a Roman town
    "Cyprus": [(lambda y: y in (1000, 1100), "Byzantine Empire"), (lambda y: 1489 <= y < 1571, "Venice")],
    "Pomerania": [(lambda y: y == 1000, "Slavic tribes")],  # the Obotrites and Lutici between Elbe and Oder
    "Bulgar Khanate": [(lambda y: y == 1100, "Byzantine Empire")],  # annexed in 1018, free again from 1185
    "Armenia": [(lambda y: y == 1100, "Seljuk Empire"), (lambda y: y == 1200, "Shah-Armens"),  # Ani fell in 1064
                (lambda y: y == 1914, "Russian Empire"), (lambda y: y in (1930, 1938, 1942), "USSR")],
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
    "Mesopotamia (GB)": [(lambda y: y in (1938, 1942), "Iraq")],  # independent in 1932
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
    **{n: [(lambda y: 1715 <= y <= 1815, "Ottoman Empire")] for n in ("Algiers", "Tripolitania", "Cyrenaica")},
    "Tunis": [(lambda y: 1715 <= y < 1881, "Ottoman Empire")],
    "Egypt": [(lambda y: y in (1715, 1812, 1815), "Ottoman Empire"), (lambda y: y == 1900, UK_IRELAND),
              (lambda y: 1922 <= y < 1950, "")],  # occupied by Britain from 1882, a kingdom from 1922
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
    "Libya": [(lambda y: y in (1938, 1942), "Italy")],
    "Malta": [(lambda y: y == 1800 or 1938 <= y < 1964, "United Kingdom"), (lambda y: 1812 <= y <= 1930, UK_IRELAND)],
    "Greenland": [(lambda y: y == 1942, ""), (lambda y: 1871 <= y <= 1945, "Denmark")],  # guarded by the United States from 1941
    "Armenia": [(lambda y: y == 1920, "")],  # the first republic, until December
    "Iraq": [(lambda y: y in (1938, 1942), "")],
    "Israel": [(lambda y: y < 1948, "United Kingdom")],
    "Jordan": [(lambda y: y in (1920, 1930), UK_IRELAND), (lambda y: 1938 <= y < 1946, "United Kingdom")],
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
    "USSR": [(lambda y: y < 1922, "soviet-russia")],  # the Union was formed at the end of 1922
    "Austrian Empire": [(lambda y: y < 1804, "habsburg")],
    "United Kingdom": [(lambda y: y < 1801, "great-britain")],
    "Germany": [(lambda y: y <= 1914, "empire"), (lambda y: y <= 1930, "weimar"), (lambda y: y in (1938, 1942), "nazi")],
    "Moldova": [(lambda y: y < 1900, "moldavia")],
    "Israel": [(lambda y: y < 1948, "mandate")],
    "Jordan": [(lambda y: y < 1946, "mandate")],
    "Kingdom of the Two Sicilies": [(lambda y: y < 1816, "naples")],
    "Danzig": [(lambda y: y < 1815, "napoleonic")],
    "Croatia": [(lambda y: y == 1942, "axis")],
    "Western Roman Empire": [(lambda y: y == 476, "nepos")],
    "Armenian Kingdom of Cilicia": [(lambda y: y < 1198, "barony")],
}


# geometry fixes, applied by scripts/build.py:
# unnamed source polygons that are really a known state: (years, a point inside it, NAME)
UNNAMED = [((1991, 1994, 2000), (7.45, 46.95), "Switzerland")]  # the source draws Switzerland as a sliver in these years
# polygons that swallow a neighbour: (year, NAME, neighbour NAME, a year whose outline of the neighbour is used);
# the part inside that outline goes back to the neighbour
REASSIGN = [
    (1530, "Astrakhan Khanate", "Georgia", 1500),  # the 1530 layer stretches Astrakhan over Georgia
    # early England, Scotland and Ireland are blank or one "Cantia" in these layers: the kingdoms of the 800 layer
    *[(y, old, new, 800) for y in (600, 700) for old in ("Cantia", None)
      for new in ("Mercia", "Northumbria", "Wessex", "Essex", "Welsh", "Celtic kingdoms", "Picts", "Scots", "Irlanda")],
    *[(y, None, new, 800) for y in (500, 555) for new in ("Picts", "Scots", "Irlanda")],
    # northern Italy inside the Empire: the states of the 1530 layer
    *[(y, "Holy Roman Empire", new, 1530) for y in (1400, 1492, 1500) for new in ("Florence", "Milan", "Genoa", "Savoy")],
    # the Caucasus and Azerbaijan were Persian again by the peace of 1639; the 1715 layer has the line
    *[(y, "Ottoman Empire", "Safavid Empire", 1715) for y in (1530, 1650, 1700)],
    *[(y, "Ottoman Empire", "Crimean Khanate", 1600) for y in (1650, 1700, 1715)],  # left out of these layers
    # the Berlin borders of 1878, not those of San Stefano: what was still Ottoman in 1900
    *[(y, old, "Ottoman Empire", 1900) for y in (1871, 1878, 1880) for old in ("Bulgaria", "Greece")],
    (1920, "USSR", "Georgia", 1994), (1920, "USSR", "Armenia", 1994),
    *[(y, "Poland", "Germany", 1930) for y in (1920, 1938, 1942)],  # East Prussia
    *[(y, old, "Danzig", 1930) for y in (1920, 1938) for old in ("Poland", "Germany")],
    (1930, "USSR", "Finland", 1938),
    (1930, "United Kingdom of Great Britain and Ireland", "Ireland", 1938),
    *[(y, old, "Turkey", 1960) for y in (1930, 1938, 1942) for old in ("USSR", "Syria (France)", "Syria", "Greece", "Mesopotamia (GB)", "Iraq")],
    *[(y, old, "Jordan", 1960) for y in (1920, 1930, 1938, 1942) for old in ("Mesopotamia (GB)", "Iraq")],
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
             (27.9, 44.15), (26.8, 44.08), (25.6, 43.63), (24.4, 43.72), (23.15, 43.83), (22.98, 44.06), (22.7, 44.2)]
MOLDAVIA_WEST = [(28.15, 45.42), (26.7, 45.65), (26.3, 46.3), (25.7, 47.2)]  # the Carpathians
MOLDAVIA = [*MOLDAVIA_WEST, (25.2, 47.9), (26.6, 48.5), (27.8, 48.35), (28.9, 47.7), (29.6, 46.9), (30.2, 46.4), (30.2, 45.2), (28.3, 45.2)]
MOLDAVIA_1538 = [*MOLDAVIA_WEST, (25.1, 47.9), (25.6, 48.3), (26.2, 48.5), (26.6, 48.55), (27.8, 48.4), (28.9, 47.7), (29.6, 46.9), (28.6, 46.4)]
MOLDAVIA_1775 = [*MOLDAVIA_WEST, (25.9, 47.55), (26.2, 48.0), (26.35, 48.4), (26.6, 48.55), (27.8, 48.4), (28.9, 47.7), (29.6, 46.9), (28.6, 46.4)]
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
# the pashalik of Akhaltsikhe and Batum: Ottoman until 1829 and 1878
AKHALTSIKHE = [(41.0, 41.9), (41.75, 41.97), (42.6, 41.85), (43.3, 41.75), (43.65, 41.5), (43.7, 41.1), (43.72, 40.5), (43.0, 39.7), (41.0, 40.2)]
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
    ((-323, -300), "Greek city-states", CORSICA, "Carthaginian Empire"),
    ((-323, -300), "Greek city-states", rect(7.0, 42.25, 13.0, 46.0), "Etrurians"),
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
    ((500, 555), None, AEGEAN, "Eastern Roman Empire"),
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
    ((900,), "Kingdom of Italy (medieval)", [(15.4, 42.3), (15.9, 41.3), (16.2, 40.6), (16.3, 40.0), (19.0, 39.5), (19.0, 42.3)], "Byzantine Empire"),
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
    # north of the Dniester and of Moldavia, where the layer of 1700 runs Austria on to the east
    ((1700,), "Austrian Empire", [(25.0, 48.0), (25.1, 47.9), (25.7, 47.2), (26.3, 46.3), (26.7, 45.65), (31.0, 45.65), (31.0, 49.4), (25.0, 49.4)], "Polish–Lithuanian Commonwealth"),
    ((1700,), "Ottoman Empire", [(20.8, 38.25), (21.7, 38.34), (22.2, 38.33), (22.95, 38.05), (23.1, 37.9), (23.7, 37.2), (23.4, 36.0), (20.8, 36.0)], "Venice"),  # the Morea
    ((1600, 1650, 1700, 1715), None, IMERETI, "Imereti"),
    ((1600, 1650, 1700, 1715), "Ottoman Empire", IMERETI, "Imereti"),
    ((1600, 1650, 1700, 1715), None, rect(41.0, 41.0, 43.6, 42.0), "Ottoman Empire"),
    ((1715, 1783, 1800, 1812, 1815), None, rect(22.8, 34.7, 28.6, 40.7), "Ottoman Empire"),
    # --- 1783 to 1815
    *[((1700, 1715, 1783, 1800, 1812, 1815), old, AKHALTSIKHE, "Ottoman Empire") for old in ("Safavid Empire", "Russian Empire", "Persia", "central Asian khanates")],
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
    ((1812,), "Austrian Empire", rect(2.0, 49.3, 6.6, 51.7), "France"),
    ((1815,), "Austrian Empire", rect(2.0, 49.3, 6.6, 51.7), "United Kingdom of Netherlands"),
    # --- 1878 to 1938
    ((1871, 1878, 1880), "Greece", NORTH_OF_GREECE, "Ottoman Empire"),  # Thessaly was Greek from 1881
    ((1871, 1878, 1880, 1900), None, rect(19.3, 35.9, 26.0, 39.6), "Greece"),
    ((1871, 1878, 1880, 1900), None, rect(24.3, 34.7, 28.6, 40.7), "Ottoman Empire"),
    ((1878, 1880, 1900), "Ottoman Empire", CYPRUS, "Cyprus"),
    ((1871, 1878, 1880, 1900), "France", ALSACE_LORRAINE, "Germany"),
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
    ((1938, 1942), "Iraq", rect(35.0, 28.0, 37.5, 33.2), "Jordan"),
]
# Islands and stretches of coast that the source leaves blank in some years: (area, [(first year, last year, holder)])
BRITISH = [(1715, 1800, "United Kingdom"), (1812, 1930, UK_IRELAND), (1938, 2000, "United Kingdom")]
BLANK_COASTS = [
    (rect(-5.35, 54.55, -3.4, 56.2), [(1000, 1200, "Scotland")]),  # Galloway
    (rect(-8.8, 55.4, -5.0, 58.6), [(1279, 1700, "Scotland"), *BRITISH]),  # the Hebrides, ceded by Norway in 1266
    (rect(-3.7, 58.7, -0.5, 61.0), [(1279, 1300, "Norway"), (1492, 1700, "Scotland"), *BRITISH]),  # Orkney and Shetland
    (rect(-4.9, 53.55, -4.2, 54.5), [(1100, 1200, "Norway")]),  # Man
    (rect(-4.9, 53.0, -3.9, 53.5), [(1000, 1200, "Celtic kingdoms")]),  # Anglesey
    (rect(-4.9, 53.0, -3.9, 54.5), [(1279, 1400, "English territory"), (1492, 1500, "England"), (1530, 1700, "England and Ireland"), *BRITISH]),
    (rect(-1.7, 50.5, -1.0, 50.8), [(1492, 1492, "England")]),  # Wight
    (rect(-7.8, 61.3, -6.2, 62.5), [(1100, 1300, "Norway"), (1492, 1812, "Denmark-Norway"), (1815, 1938, "Denmark"), (1942, 1942, "United Kingdom"), (1945, 2000, "Denmark")]),  # the Faroes
    (rect(12.0, 67.5, 26.0, 71.5), [(1783, 1783, "Denmark-Norway"), (1871, 1880, "Sweden–Norway")]),
    (rect(16.2, 56.0, 17.4, 57.5), [(1279, 1279, "Sweden")]),  # Öland
    (rect(17.9, 56.8, 19.5, 58.1), [(1492, 1492, "Denmark-Norway"), (1812, 1812, "Sweden"), (1815, 1815, "Sweden–Norway"), (1920, 2000, "Sweden")]),  # Gotland
    (rect(21.6, 57.85, 23.5, 59.15), [(1000, 1200, "Ests"), (1279, 1279, "Teutonic Knights"), (1530, 1530, "Livonian Order"),
                                      (1783, 1880, "Russian Empire"), (1938, 1938, "Estonia"),
                                      (1942, 1942, "Reichskommissariat Ostland")]),  # Ösel and Dagö
    (rect(19.3, 59.7, 23.2, 60.6), [(1783, 1783, "Sweden"), (1812, 1880, "Russian Empire")]),  # Åland
    (rect(13.0, 54.1, 13.8, 54.8), [(1400, 1530, "Holy Roman Empire"), (1812, 1812, "Sweden"), (1815, 1815, "Prussia"), (1938, 1942, "Germany")]),  # Rügen
    (rect(14.6, 54.9, 15.3, 55.4), [(1812, 1812, "Denmark-Norway"), (1815, 1815, "Denmark")]),  # Bornholm
    (rect(14.0, 44.5, 15.0, 45.4), [(1783, 1783, "Venice"), (1800, 1800, "Austrian Empire"), (1871, 1900, "Austria Hungary"),
                                    (1920, 1930, "Yugoslavia")]),  # Veglia
    (rect(7.0, 43.6, 8.2, 44.3), [(1650, 1715, "Sardinia-Piedmont")]),
    (rect(47.0, 68.4, 61.0, 70.7), [(1715, 1715, "Tsardom of Muscovy"), (1783, 1880, "Russian Empire")]),
    (rect(27.5, 35.8, 28.4, 36.5), [(1914, 1914, "Kingdom of Italy"), (1994, 2000, "Greece")]),  # Rhodes
    (rect(22.8, 35.9, 26.2, 39.4), [(1945, 1945, "Greece")]),
]
# Land that the source leaves out altogether in some years (islands mostly; in 1783 Corsica and Sardinia, in 1300
# Finland): (area, the snapshot that has it, [(first year, last year, holder or None)])
ROMAN = [(-100, -100, "Roman Republic"), (-1, 300, "Roman Empire"), (400, 700, "Eastern Roman Empire")]
DANISH = [(-700, 555, None), (1100, 1200, "Denmark"), (1492, 1492, "Denmark-Norway"), (1800, 1800, "Denmark-Norway"), (1945, 2000, "Denmark")]
IONIAN = [(1800, 1800, "Septinsular Republic"), (1815, 1861, "Ionian Islands"), (1871, 2000, "Greece")]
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
    (rect(50.0, 70.0, 61.9, 72.0), 1783, [(700, 700, None), (1600, 1600, None), (1812, 1815, "Russian Empire"), (1938, 1942, "USSR")]),  # Novaya Zemlya
    ([(25.7, 38.75), (26.25, 38.75), (26.65, 38.95), (26.65, 39.45), (25.7, 39.45)], 1914,
     [*AEGEAN_ISLES, (1492, 1900, "Ottoman Empire"), (1920, 2000, "Greece")]),  # Lesbos
    ([(25.7, 38.1), (26.2, 38.1), (26.25, 38.75), (25.7, 38.75)], 1914,
     [*AEGEAN_ISLES, (1492, 1530, "Genoa"), (1600, 1900, "Ottoman Empire"), (1920, 2000, "Greece")]),  # Chios
    (rect(27.5, 35.8, 28.4, 36.5), 1994, [(-700, -700, "Greek city-states"), (-500, -500, "Achaemenid Empire"), (-400, -400, "Greek city-states"),
                                          (-323, -323, "Empire of Alexander"), (-300, -100, "Greek city-states"), *ROMAN[1:], (800, 1300, "Byzantine Empire"),
                                          (1945, 1945, "United Kingdom"), (1960, 1960, "Greece")]),  # Rhodes
    (rect(19.5, 39.3, 20.15, 39.85), 1914, [(-700, -300, "Greek city-states"), *ROMAN, (800, 1200, "Byzantine Empire"), (1279, 1279, "Sicily"),
                                            (1300, 1300, "Naples"), (1400, 1783, "Venice"), (1812, 1812, "France"), *IONIAN]),  # Corfu
    (rect(20.3, 37.6, 20.95, 38.5), 1914, [(-700, -300, "Greek city-states"), *ROMAN, (800, 1100, "Byzantine Empire"), (1200, 1279, "Sicily"),
                                           (1300, 1400, "Naples"), (1492, 1492, "Ottoman Empire"), (1500, 1783, "Venice"), (1812, 1812, UK_IRELAND), *IONIAN]),  # Cephalonia, Zante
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
    (rect(14.0, 35.6, 14.8, 36.2), 1994, [(1800, 1815, "Malta"), (1920, 1960, "Malta")]),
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
    ((1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1812, 1815), WALLACHIA, "Principality of Wallachia", []),
    ((1400, 1492), MOLDAVIA, "Moldova", []),
    ((1500, 1530, 1600, 1650, 1700, 1715), MOLDAVIA_1538, "Moldova", []),
    ((1783, 1800), MOLDAVIA_1775, "Moldova", []),
    ((1812, 1815), MOLDAVIA_1812, "Moldova", []),
    ((1812, 1815), BESSARABIA, "Russian Empire", ["Austrian Empire"]),
    ((1492, 1500, 1530, 1600, 1650, 1700), DALMATIA, "Venice", []),
    ((1492, 1500, 1530, 1600, 1650, 1700, 1715), CORSICA, "Genoa", []),
    ((1800,), LEFT_BANK, "France", ["Batavian Republic"]),
    ((1812, 1815), RUSSIAN_CAUCASUS_1813, "Russian Empire", ["Ottoman Empire"]),
    ((1878, 1880, 1900, 1914), RUSSIAN_CAUCASUS, "Russian Empire", []),
    ((1878, 1880), EASTERN_RUMELIA, "Eastern Rumelia", []),
    ((1900,), EASTERN_RUMELIA, "Bulgaria", []),  # united in 1885
]
# snapshots built from another year's historical-basemaps file: year -> source year
BASE = {-50: -100, 962: 1000, 1756: 1783, 540: 500, 641: 700, 1861: 1878, 1991: 1994, -600: -700, -146: -100, 70: 100, 271: 300, 451: 500, 843: 800, 1212: 1200, -431: -400, -336: -400, -218: -200, 117: 100, 378: 300, 476: 500, 555: 500, 751: 700, 1095: 1100, 1187: 1200, 1347: 1400, 1453: 1492, 1812: 1815, 1871: 1878, 1942: 1938}


# ---------------------------------------------------------------------------------------------------------------------------
# 555, 1812, 1871 and 1942: years at which a story needs its own map and for which the source has no layer. Each starts from
# the layer in BASE; the lines are hand-placed at the scale of the map, along rivers, ranges and well-known towns.
def rename(year, names):
    """In the snapshot of that year only, read the source's names as the ones given: {source NAME: NAME}."""
    for old, new in names.items():
        RENAMES.setdefault(old, []).insert(0, (lambda y, year=year: y == year, new))


def subject(year, lord, names):
    for n in names:
        OVERLORD_FIXES.setdefault(n, []).insert(0, (lambda y, year=year: y == year, lord))


EVERYWHERE = rect(-26.0, 26.0, 62.0, 72.0)

# --- 555: Justinian's reconquest at its widest, from the layer of 500
rename(600, {"Ostrogoths": "Eastern Roman Empire"})  # Istria; the kingdom had been gone for forty years
rename(555, {"Vandals": "Eastern Roman Empire",  # 533-534
             "Franks": "Frankish Kingdom", "Turingians": "Frankish Kingdom", "Burgundians": "Frankish Kingdom",  # 531, 534
             "Visigoths": "Visigothic Kingdom"})
subject(555, "Eastern Roman Empire", ["Lazica"])
# Gaul north of the Pyrenees less Septimania: Frankish after Vouillé (507), with Provence from 536-537
FRANKISH_GAUL = [(-1.9, 43.35), (-1.4, 43.05), (-0.7, 42.85), (0.7, 42.7), (1.6, 42.6), (2.1, 42.85), (2.2, 43.35), (2.9, 43.7), (3.7, 44.05),
                 (4.35, 44.0), (4.6, 43.6), (4.6, 42.8), (8.0, 42.8), (8.0, 47.0), (-3.0, 47.0), (-3.0, 43.6)]
SEPTIMANIA = [(1.9, 42.2), (2.1, 42.85), (2.2, 43.35), (2.9, 43.7), (3.7, 44.05), (4.35, 44.0), (4.6, 43.6), (4.6, 42.8), (3.4, 42.2)]
SPANIA = [(-10.0, 36.2), (-6.6, 36.6), (-5.9, 36.75), (-5.2, 37.05), (-3.6, 37.35), (-2.7, 37.75), (-1.9, 38.0), (-1.1, 38.45), (-0.4, 38.85),
          (0.6, 38.95), (0.6, 35.97), (-10.0, 35.97)]
RAETIA = [(7.0, 46.0), (8.4, 46.45), (9.4, 46.5), (10.0, 46.55), (11.0, 46.85), (12.2, 47.0), (13.3, 46.75), (13.5, 46.6), (13.6, 47.4),
          (13.3, 50.0), (7.0, 50.0)]
PANNONIA = [(13.5, 46.6), (14.6, 46.5), (15.6, 46.45), (16.6, 46.3), (17.2, 45.95), (18.2, 45.8), (18.9, 45.55), (19.2, 45.3), (19.6, 50.0),
            (13.3, 50.0), (13.6, 47.4)]
GEPIDIA = [(18.95, 47.9), (20.3, 48.3), (22.5, 48.1), (24.6, 47.7), (25.9, 46.7), (25.9, 45.65), (24.5, 45.45), (22.8, 45.2), (22.45, 44.65),
           (21.0, 44.8), (20.4, 44.75), (18.9, 44.85), (18.9, 45.5)]
LAZICA = [(39.9, 43.6), (41.2, 43.4), (42.4, 43.15), (43.4, 42.75), (43.4, 41.95), (42.6, 41.7), (41.7, 41.5), (41.0, 41.8), (40.0, 43.0)]
# west of the line of 387, with Theodosiopolis (Erzurum), Martyropolis, Dara and Circesium
ROMAN_ARMENIA = [(41.5, 41.5), (41.9, 40.6), (41.8, 39.8), (41.6, 39.0), (41.5, 38.2), (41.3, 37.6), (41.1, 37.15), (40.95, 36.5), (40.9, 35.5), (40.6, 34.9),
                 (40.0, 34.6), (37.5, 34.6), (37.5, 41.5)]
# the Lombard duchies of Friuli and Spoleto, from the 570s
FRIULI = [(12.4, 45.95), (12.3, 46.7), (13.7, 46.6), (13.6, 46.0), (13.2, 45.8)]
SPOLETO = [(12.55, 42.95), (13.0, 43.2), (13.9, 43.05), (14.3, 42.4), (14.3, 41.8), (13.4, 41.85), (12.9, 42.2), (12.55, 42.5)]
CUT += [
    ((400, 500, 555), "Sasanian Empire", ROMAN_ARMENIA, "Eastern Roman Empire"),
    *[((600, 700), "Eastern Roman Empire", ring, "Lombard principalities") for ring in (FRIULI, SPOLETO)],
    ((555,), "Visigothic Kingdom", FRANKISH_GAUL, "Frankish Kingdom"),
    ((600, 700), "Frankish Kingdom", SEPTIMANIA, "Visigothic Kingdom"),  # Visigothic until the Arab conquest of 719-725
    ((555,), None, [(-6.2, 35.5), (-6.1, 35.97), (-5.0, 35.97), (-5.1, 35.5)], "Eastern Roman Empire"),  # Ceuta
    ((555,), "Ostrogoths", rect(4.0, 42.8, 7.6, 44.7), "Frankish Kingdom"),
    ((555,), "Ostrogoths", RAETIA, "Frankish Kingdom"),
    ((555,), "Ostrogoths", PANNONIA, "Lombards"),  # with the towns of Noricum that Justinian granted them
    ((555,), "Ostrogoths", EVERYWHERE, "Eastern Roman Empire"),  # Italy and Dalmatia
    ((555,), "Visigothic Kingdom", SPANIA, "Eastern Roman Empire"),  # from 552
    ((555,), "Eastern Roman Empire", [(-3.0, 30.0), (-3.0, 35.4), (-1.5, 35.8), (0.0, 36.4), (2.5, 37.1), (4.4, 37.3), (4.4, 35.6), (5.2, 35.1), (5.4, 30.0)], None),
    *[((555,), old, GEPIDIA, "Gepids") for old in (None, "Eastern Roman Empire")],
    ((555,), None, rect(20.3, 44.4, 22.0, 45.0), "Eastern Roman Empire"),
    ((555,), None, [(10.0, 51.6), (11.4, 51.6), (11.9, 51.2), (11.9, 50.7), (11.5, 50.3), (10.0, 50.1)], "Frankish Kingdom"),  # Thuringia, from 531
    *[((555,), old, LAZICA, "Lazica") for old in (None, "Sasanian Empire", "Eastern Roman Empire")],
    ((555,), None, [(33.2, 44.2), (33.2, 44.85), (34.5, 45.05), (35.4, 45.35), (36.7, 45.6), (36.8, 44.9), (35.0, 44.4), (34.0, 44.1)],
     "Eastern Roman Empire"),  # Cherson and the Bosporus
]

# --- 1812: Napoleon's Europe, from the layer of 1815
NAPOLEONIC_ITALY = "Kingdom of Italy (Napoleon)"
rename(1812, {**{n: "France" for n in ("Luxembourg", "Palatinate", "United Kingdom of Netherlands", "Bremen", "Hamburg", "Cuxhaven", "Lübeck",
                                       "Oldenburg", "Parma", "Pontremoli", "Fivizzano", "Lucca", "Massa", "Tuscany")},
              **{n: NAPOLEONIC_ITALY for n in ("Lombardy", "Venetia", "Modena", "Papal States", "San Marino")},
              **{n: "Kingdom of Westphalia" for n in ("Brunswick", "Electoral Hesse", "Hanover")},
              **{n: "Denmark-Norway" for n in ("Denmark", "Schleswig", "Holstein")},
              "Sweden–Norway": "Sweden", "Kingdom of the Two Sicilies": "Naples", "Republic of Kraków": "Duchy of Warsaw",
              "Wetzlar": "Grand Duchy of Frankfurt"})
subject(1812, "France", [NAPOLEONIC_ITALY, "Naples", "Illyrian Provinces", "Kingdom of Westphalia", "Grand Duchy of Berg", "Grand Duchy of Frankfurt",
                         "Grand Duchy of Würzburg", "Duchy of Warsaw", "Danzig", "Bavaria", "Württemberg", "Baden", "Saxony", "Grand Duchy of Hesse",
                         "Nassau", "Thuringia", "Anhalt", "Mecklenburg-Schwerin", "Mecklenburg-Strelitz", "Waldeck", "Lippe-Detmold",
                         "Schaumburg-Lippe", "Hohenzollern"])
subject(1812, "", ["Sicily"])
REASSIGN += [(1812, "Sweden", "Denmark-Norway", 1800)]  # Norway, until 1814
LATIUM_UMBRIA = [(11.0, 43.0), (11.5, 43.35), (12.35, 43.35), (12.8, 43.1), (13.1, 42.8), (13.4, 42.7), (14.2, 42.4), (14.2, 41.0), (11.0, 41.0)]
BAVARIAN_ALPS = [(9.4, 47.6), (9.4, 46.9), (10.1, 46.75), (10.45, 46.55), (11.15, 46.6), (11.5, 46.55), (11.8, 46.6), (12.15, 46.75), (12.4, 46.95),
                 (12.75, 47.05), (13.3, 47.0), (13.8, 47.05), (13.75, 47.3), (13.45, 47.6), (13.65, 47.95), (13.9, 48.2), (13.85, 48.5),
                 (13.4, 48.8), (12.5, 48.5), (9.4, 48.4)]  # Vorarlberg, Tyrol, Salzburg and the Inn quarter, until 1814-1816
RAGUSA = [(17.4, 43.05), (17.75, 42.98), (18.05, 42.82), (18.35, 42.68), (18.6, 42.58), (18.8, 42.42), (19.0, 42.22), (18.95, 42.0), (17.3, 42.6)]  # with Cattaro
ILLYRIA = [(12.15, 46.75), (12.4, 46.95), (12.75, 47.05), (13.3, 47.0), (13.9, 46.95), (14.1, 46.75), (14.25, 46.5), (14.6, 46.4), (15.0, 46.12),
           (15.6, 45.93), (15.8, 45.83), (16.05, 45.77), (16.6, 45.42), (16.95, 45.25), (17.0, 44.9), (17.5, 43.5), (18.6, 42.9), (19.4, 41.8),
           (18.0, 41.8), (13.3, 44.4), (13.35, 45.6), (13.5, 45.95), (13.4, 46.2), (13.35, 46.5), (12.7, 46.62)]
NORTH_SAXONY = [(10.8, 51.2), (10.8, 51.4), (11.3, 51.5), (11.65, 51.45), (11.9, 51.35), (12.1, 51.5), (12.15, 51.65), (12.45, 51.65), (12.3, 51.85), (12.35, 52.1),
                (12.65, 52.2), (13.0, 52.05), (13.4, 52.0), (13.9, 52.05), (14.6, 52.1), (14.75, 51.95), (15.3, 51.65), (15.3, 51.3), (15.45, 51.05),
                (15.2, 50.9), (14.0, 50.7), (11.4, 50.9)]
CUT += [
    # Italy: Piedmont, Liguria, Parma, Tuscany and Rome were French departments
    ((1812,), NAPOLEONIC_ITALY, LATIUM_UMBRIA, "France"),
    ((1812,), "Kingdom of Sardinia", [(8.35, 46.5), (8.2, 46.0), (8.3, 45.7), (8.4, 45.3), (8.6, 45.1), (8.9, 45.05), (9.25, 45.05), (9.1, 46.4)],
     NAPOLEONIC_ITALY),  # Novara
    ((1812,), "Kingdom of Sardinia", rect(5.0, 43.0, 11.0, 47.0), "France"),
    ((1812,), "Naples", SICILY_ISLAND, "Sicily"),
    ((1812,), "Switzerland", [(6.75, 46.45), (7.0, 46.35), (7.9, 46.55), (8.45, 46.65), (8.45, 46.4), (8.2, 46.0), (7.0, 45.7), (6.7, 46.0)], "France"),
    # Austria after the peace of Schönbrunn (1809)
    ((1812,), "Austrian Empire", BAVARIAN_ALPS, "Bavaria"),
    ((1812,), "Austrian Empire", ILLYRIA, "Illyrian Provinces"),
    ((1812,), NAPOLEONIC_ITALY, ILLYRIA, "Illyrian Provinces"),
    ((1812,), "Austrian Empire", [(10.2, 46.7), (11.8, 46.7), (12.4, 46.7), (12.6, 45.6), (10.2, 45.6)], NAPOLEONIC_ITALY),  # Trent and Bolzano
    ((1812,), "Austrian Empire", [(25.1, 50.3), (25.1, 49.95), (25.2, 49.2), (25.4, 48.75), (26.3, 48.45), (26.8, 48.6), (26.8, 50.3)], "Russian Empire"),
    # Prussia after Tilsit (1807)
    ((1812,), "Prussia", NORTH_SAXONY, "Saxony"),
    ((1812,), "Prussia", [(18.4, 54.55), (18.45, 54.2), (18.9, 54.05), (19.1, 54.25), (19.45, 54.4), (19.0, 54.6)], "Danzig"),
    ((1812,), "Prussia", [(12.35, 54.5), (12.5, 54.1), (12.8, 53.95), (13.3, 53.85), (13.85, 53.85), (13.85, 54.15), (13.9, 54.8), (12.9, 54.9)],
     "Sweden"),  # Swedish Pomerania
    ((1812,), "Prussia", rect(10.0, 50.4, 11.5, 51.3), "France"),  # Erfurt, Napoleon's own domain
    ((1812,), "Prussia", rect(5.5, 49.0, 9.6, 52.6), "Grand Duchy of Berg"),
    ((1812,), "Kingdom of Westphalia", rect(8.0, 49.8, 10.3, 50.72), "Grand Duchy of Frankfurt"),  # Hanau and Fulda
    ((1812,), "Bavaria", [(8.9, 50.15), (9.5, 50.2), (9.65, 49.85), (9.1, 49.7)], "Grand Duchy of Frankfurt"),  # Aschaffenburg
    ((1812,), "Bavaria", [(9.55, 50.0), (9.8, 50.35), (10.4, 50.4), (10.95, 50.25), (10.6, 49.85), (10.2, 49.6), (9.85, 49.5), (9.6, 49.8)],
     "Grand Duchy of Würzburg"),
]
# the departments of the north-west, annexed in December 1810: from Wesel to the Weser at Stolzenau, the Elbe and Lübeck
FRENCH_NORTH_SEA = [(5.0, 51.66), (6.6, 51.66), (7.2, 51.75), (7.8, 52.0), (8.75, 52.2), (9.07, 52.5), (9.6, 52.72), (10.1, 53.0), (10.55, 53.37),
                    (10.75, 53.7), (10.95, 53.97), (10.9, 54.1), (8.0, 54.3), (5.0, 54.0)]
WESTPHALIA = [(8.75, 52.2), (9.07, 52.5), (9.6, 52.72), (10.1, 53.0), (10.55, 53.37), (11.1, 53.15), (11.6, 53.0), (11.95, 52.85), (12.0, 52.5),
              (11.85, 52.25), (11.65, 52.1), (11.9, 51.9), (11.75, 51.65), (11.95, 51.5), (11.85, 51.35), (11.4, 51.35), (10.9, 51.4), (10.6, 51.2),
              (10.2, 51.0), (9.95, 50.9), (9.9, 50.72), (8.9, 50.72), (8.65, 50.75), (8.6, 51.0), (8.9, 51.25), (8.75, 51.4), (8.6, 51.62),
              (8.15, 51.72), (8.4, 51.95)]
BERG = [(6.6, 51.66), (7.2, 51.75), (7.8, 52.0), (8.15, 51.72), (7.95, 51.5), (7.75, 51.3), (7.95, 51.1), (8.25, 51.0), (8.3, 50.65), (7.9, 50.7),
        (7.05, 50.72), (6.95, 50.95), (6.72, 51.2)]
DUCHY_OF_WARSAW = [(15.6, 52.35), (15.9, 52.75), (16.4, 52.95), (16.9, 53.1), (17.5, 53.3), (18.2, 53.4), (19.3, 53.4), (19.7, 53.15), (20.4, 53.2),
                   (21.4, 53.45), (22.1, 53.6), (22.6, 54.1), (22.75, 54.4), (22.6, 54.75), (22.6, 55.05), (23.4, 55.05), (23.9, 54.9), (24.0, 54.4),
                   (23.75, 53.95), (23.75, 53.65), (23.0, 53.7), (22.6, 53.55), (22.3, 53.2), (22.5, 52.9), (22.45, 52.65), (23.2, 52.3), (23.65, 52.1),
                   (23.6, 51.5), (24.1, 50.85), (23.9, 50.45), (23.3, 50.3), (22.5, 50.5), (21.85, 50.7), (21.2, 50.35), (20.6, 50.15), (20.0, 50.0),
                   (19.3, 50.05), (19.0, 50.2), (18.95, 50.75), (18.3, 51.15), (17.8, 51.55), (17.0, 51.65), (16.3, 51.85), (15.9, 52.05)]
SMALL_GERMAN = ["Thuringia", "Anhalt", "Waldeck", "Lippe-Detmold", "Schaumburg-Lippe", "Mecklenburg-Schwerin", "Mecklenburg-Strelitz"]
ASSIGN += [
    ((1812,), WESTPHALIA, "Kingdom of Westphalia", SMALL_GERMAN),
    ((1812,), BERG, "Grand Duchy of Berg", ["Nassau"]),
    ((1812,), [(8.15, 51.72), (8.6, 51.62), (8.75, 51.3), (8.55, 51.1), (8.25, 51.0), (7.95, 51.1), (7.75, 51.3), (7.95, 51.5)], "Grand Duchy of Hesse", ["Waldeck"]),
    ((1812,), LEFT_BANK, "France", []),
    ((1812,), FRENCH_NORTH_SEA, "France", ["Denmark-Norway", *SMALL_GERMAN]),
    ((1812,), DUCHY_OF_WARSAW, "Duchy of Warsaw", []),
    ((1812,), [(17.5, 51.7), (18.3, 51.15), (18.95, 50.75), (19.0, 50.2), (19.3, 50.05), (20.0, 50.0), (20.6, 50.15), (21.2, 50.35), (21.85, 50.7),
               (22.5, 50.5), (23.3, 50.3), (23.9, 50.45), (23.9, 49.8), (17.5, 49.8)], "Duchy of Warsaw", ["Austrian Empire", "Prussia"]),
    # Galicia south of the Vistula and the San stayed Austrian in 1809 and 1815
    ((1812, 1815), [(20.0, 50.03), (20.6, 50.2), (21.2, 50.4), (21.85, 50.73), (22.5, 50.5), (23.3, 50.3), (23.9, 50.45), (24.1, 50.0), (23.9, 49.5), (20.0, 49.5)],
     "Austrian Empire", []),
    ((1812,), RAGUSA, "Illyrian Provinces", []),
]

# --- 1871: Germany and Italy united, the Balkans still as before the war of 1877-1878; from the layer of 1878
rename(1871, {"Bulgaria": "Ottoman Empire", "Bosnia-Herzegovina": "Ottoman Empire"})
subject(1871, "Ottoman Empire", ["Romania", "Serbia"])
KARS_BATUM = [(41.2, 41.9), (41.75, 41.97), (42.5, 41.62), (42.85, 41.48), (43.25, 41.2), (43.65, 41.1), (43.72, 40.5), (43.65, 40.1), (43.0, 39.7),
              (41.0, 40.2)]
# the Turkmens east of the Caspian: Russian from the fall of Geok Tepe (1881) and of Merv (1884)
TURKMEN_LAND = [(52.6, 36.5), (52.6, 41.7), (57.0, 41.7), (57.0, 41.0), (58.5, 40.6), (60.5, 40.3), (62.5, 40.5), (62.5, 35.0), (56.0, 36.0)]
KHIVA = [(57.0, 41.0), (57.0, 43.6), (58.5, 44.2), (62.5, 43.8), (62.5, 40.5), (60.5, 40.3), (58.5, 40.6)]  # a Russian protectorate from 1873
PEOPLES.add("Turkmens")
WITHIN_THE_CARPATHIANS = [(22.3, 44.6), (22.45, 44.5), (22.5, 45.0), (23.0, 45.4), (24.5, 45.55), (25.8, 45.45), (26.7, 45.65), (26.3, 46.3), (25.7, 47.2),
                          (25.9, 47.55), (26.4, 48.15), (26.6, 48.3), (26.3, 49.0), (22.0, 49.0), (22.0, 44.9)]
NOVI_PAZAR = [(19.4, 43.7), (19.8, 43.55), (20.05, 43.45), (20.4, 43.3), (20.65, 43.25), (20.85, 43.22), (21.1, 43.1), (21.25, 42.95), (21.4, 42.85),
              (21.55, 42.7), (21.7, 42.4), (21.7, 42.0), (19.4, 42.0)]
MONTENEGRO_1859 = [(18.5, 42.55), (18.6, 42.72), (18.85, 42.68), (19.0, 42.85), (19.05, 43.1), (19.2, 43.1), (19.4, 42.9), (19.55, 42.7), (19.35, 42.55),
                   (19.15, 42.45), (19.1, 42.25), (18.95, 42.25), (18.72, 42.45)]
MONTENEGRO_1878 = [(18.42, 42.62), (18.55, 42.75), (18.65, 43.05), (18.84, 43.35), (19.1, 43.28), (19.35, 43.12), (19.62, 43.0), (19.75, 42.85),
                   (19.9, 42.75), (19.7, 42.6), (19.45, 42.55), (19.35, 42.4), (19.3, 42.2), (19.38, 41.86), (19.1, 41.8), (18.95, 42.15), (18.7, 42.42)]
NORTH_OF_KHOTYN = [(26.2, 48.2), (27.8, 48.3), (28.6, 47.85), (29.2, 48.0), (29.4, 48.3), (28.8, 49.2), (26.2, 49.2)]
# Savoy up to the crest of the Alps, French from 1860
SAVOY = [(5.6, 45.0), (5.6, 46.6), (6.82, 46.5), (6.83, 46.1), (7.04, 45.92), (6.87, 45.83), (6.85, 45.68), (7.0, 45.62), (7.1, 45.45), (7.13, 45.25),
         (6.95, 45.17), (6.7, 45.13), (6.55, 45.1), (6.5, 45.0)]
# between the Danube and the Sava west of Belgrade: Habsburg from 1718 to 1918
SYRMIA = [(18.9, 45.35), (19.4, 45.25), (20.0, 45.2), (20.35, 45.08), (20.42, 44.83), (19.9, 44.72), (19.35, 44.9), (19.0, 44.87), (18.9, 45.0)]
CUT += [
    ((1871, 1878, 1880, 1900), "Italy", SAVOY, "France"),
    *[((y,), "Ottoman Empire", [(7.4, 33.0), (8.2, 32.0), (9.0, 30.2), (10.3, 30.9), (11.0, 32.4), (11.6, 33.15), (12.0, 34.5), (11.5, 37.6), (8.6, 37.6), (8.3, 36.0)], "Tunis")
      for y in (1871, 1878, 1880)],  # an autonomous beylik until the French protectorate of 1881
    ((1871,), "Persia", rect(43.0, 40.8, 44.0, 41.4), "Russian Empire"),
    ((1900,), "central Asian khanates", EVERYWHERE, "Russian Empire"),  # Geok Tepe (1881) and Merv (1884)
    ((1938,), "Denmark", rect(-25.0, 63.0, -13.0, 67.0), "Iceland"),
    ((1914, 1920, 1930, 1938, 1942, 1945), "Denmark", rect(-27.0, 67.5, -15.0, 73.0), "Greenland"),
    ((1871,), "Serbia", [(20.0, 43.3), (20.9, 43.45), (21.4, 43.55), (21.8, 43.5), (22.2, 43.42), (22.6, 43.4), (23.3, 43.2), (23.0, 42.0), (20.0, 42.0)],
     "Ottoman Empire"),  # Niš and Pirot, gained in 1878
    # the sanjak of Novi Pazar and Kosovo, which the layers give to Serbia and Montenegro
    *[((1871, 1878, 1880, 1900), old, NOVI_PAZAR, "Ottoman Empire") for old in ("Serbia", "Montenegro")],
    ((1878, 1880, 1900), "Montenegro", [(18.0, 42.0), (18.9, 42.1), (18.9, 43.2), (19.4, 43.4), (19.4, 44.0), (18.0, 44.0)], "Bosnia-Herzegovina"),
    ((1871, 1878, 1880, 1900), "Montenegro", EVERYWHERE, "Ottoman Empire"),  # drawn again below, from its own rings
    # north of the Dniester at Khotyn
    ((1871, 1878, 1880, 1900, 1914), "Romania", rect(26.2, 48.3, 28.8, 49.2), "Russian Empire"),
    ((1715,), "Ottoman Empire", NORTH_OF_KHOTYN, "Polish–Lithuanian Commonwealth"),
    ((1783,), "Ottoman Empire", NORTH_OF_KHOTYN, "Poland"),
    ((1800, 1812, 1815), "Ottoman Empire", NORTH_OF_KHOTYN, "Russian Empire"),
    ((1871,), "Russian Empire", KARS_BATUM, "Ottoman Empire"),
    ((1871,), "Russian Empire", KHIVA, "Khiva Khanate"),
    *[((1871, 1878, 1880), old, TURKMEN_LAND, "Turkmens") for old in ("Russian Empire", "Bokhara Khanate")],
]
ASSIGN += [
    # Transylvania reached the crest of the Carpathians; Bessarabia was Russian from 1812 to 1918
    ((1700, 1715, 1783, 1800, 1812, 1815), WITHIN_THE_CARPATHIANS, "Austrian Empire", ["Principality of Wallachia", "Moldova", "Polish–Lithuanian Commonwealth",
                                                                             "Poland", "Russian Empire"]),
    ((1871, 1878, 1880, 1900), WITHIN_THE_CARPATHIANS, "Austria Hungary", ["Russian Empire"]),
    ((1914,), WITHIN_THE_CARPATHIANS, "Austro-Hungarian Empire", ["Russian Empire"]),
    ((1871, 1878, 1880, 1900, 1914), MOLDAVIA_1812, "Romania", []),
    ((1871, 1878, 1880, 1900, 1914), BESSARABIA, "Russian Empire", ["Austria Hungary", "Austro-Hungarian Empire"]),
    ((1871,), [(28.0, 46.4), (28.55, 46.35), (28.9, 46.05), (29.5, 45.95), (30.0, 45.85), (30.4, 45.5), (29.8, 45.15), (29.0, 45.35), (28.2, 45.4),
               (27.9, 45.9)], "Romania", []),  # southern Bessarabia, 1856-1878
    ((1871,), [(27.0, 43.5), (27.27, 44.12), (28.03, 44.34), (27.95, 44.68), (28.1, 45.0), (28.0, 45.25), (28.2, 45.45), (28.8, 45.25), (29.0, 45.42),
               (29.8, 45.4), (30.3, 45.0), (28.8, 43.3)], "Ottoman Empire", []),  # the Dobruja
    ((1914,), [(26.5, 44.25), (27.0, 43.9), (27.3, 43.65), (28.0, 43.4), (28.8, 43.3), (28.8, 43.9), (27.5, 44.1), (27.0, 44.3)], "Romania", []),  # 1913
    ((1871,), rect(28.3, 45.25, 28.95, 45.5), "Romania", ["Ottoman Empire"]),
    ((1783, 1800, 1812, 1815), SYRMIA, "Austrian Empire", []),
    ((1914,), SYRMIA, "Austro-Hungarian Empire", []),
    ((1815,), RAGUSA, "Austrian Empire", []),
    ((1871, 1878, 1880, 1900), RAGUSA, "Austria Hungary", []),
    # between the Maros, the Tisza and the Danube, and Belgrade: Ottoman until 1716-1718
    ((1700, 1715), [(20.2, 46.2), (21.0, 46.15), (22.0, 46.05), (22.5, 45.6), (22.5, 44.3), (20.0, 44.3), (19.0, 44.8), (19.1, 45.05), (20.25, 45.15)],
     "Ottoman Empire", ["Principality of Wallachia"]),
    ((1871,), MONTENEGRO_1859, "Montenegro", ["Austria Hungary"]),
    ((1878, 1880, 1900), MONTENEGRO_1878, "Montenegro", ["Austria Hungary"]),
    ((1871,), [(41.7, 41.97), (42.5, 41.62), (42.85, 41.48), (43.25, 41.2), (43.65, 41.1), (43.72, 40.5), (43.65, 40.1), *RUSSIAN_CAUCASUS[5:]],
            "Russian Empire", []),
]

# --- 1942: the furthest reach of the Axis, at the beginning of November; from the layer of 1938. Land under a German or allied
# administration of its own is drawn apart, in the paler shade of the power that held it. The front runs from Leningrad by
# Rzhev and Voronezh to Stalingrad and the Terek.
OCCUPIED_USSR = "German-occupied Soviet territory"
OSTLAND, UKRAINE_RK = "Reichskommissariat Ostland", "Reichskommissariat Ukraine"
rename(1942, {"Estonia": OSTLAND, "Latvia": OSTLAND, "Lithuania": OSTLAND, "Danzig": "Germany", "Luxembourg": "Germany", "Syria (France)": "Syria"})
REASSIGN += [(1942, "Syria", "Lebanon", 1945)]  # both under British and Free French control from 1941
subject(1942, "Germany", [OSTLAND, UKRAINE_RK, OCCUPIED_USSR, "General Government", "Protectorate of Bohemia and Moravia", "France (occupied zone)",
                          "Belgium", "Netherlands", "Denmark", "Norway", "Serbia", "Slovakia", "Croatia"])
subject(1942, "Italy", ["Albania", "Montenegro", "Greece", "Axis-held Egypt"])
subject(1942, "Romania", ["Transnistria"])
subject(1942, "Finland", ["East Karelia"])
subject(1942, "Vichy France", ["Algeria (France)", "Tunisia", "Morocco (France)", "French West Africa"])
subject(1942, "", ["Syria", "Lebanon"])
GENERAL_GOVERNMENT = [(18.85, 50.8), (18.9, 51.05), (19.4, 51.25), (19.65, 51.6), (19.85, 51.95), (19.9, 52.25), (20.3, 52.35), (21.0, 52.45), (21.7, 52.7),
                      (22.15, 52.85), (22.6, 52.55), (23.6, 52.1), (23.6, 51.5), (24.1, 50.85), (24.6, 50.4), (25.3, 50.05), (26.2, 49.85), (26.3, 48.6),
                      (25.7, 48.4), (25.0, 47.6), (21.0, 48.9), (19.3, 49.45), (19.35, 50.05), (19.4, 50.4)]
BEHIND_THE_FRONT = [(20.0, 59.9), (28.0, 59.9), (29.9, 59.85), (30.3, 59.75), (30.75, 59.75), (30.95, 59.95), (31.3, 59.85), (31.9, 59.6), (32.1, 59.4),
                    (31.8, 59.1), (31.5, 58.7), (31.35, 58.45), (31.4, 58.2), (32.0, 58.0), (32.6, 57.9), (32.9, 57.6), (32.4, 57.4), (31.7, 57.35),
                    (31.1, 57.0), (30.7, 56.6), (30.7, 56.2), (31.3, 55.9), (32.3, 55.75), (32.8, 56.0), (33.6, 56.15), (34.3, 56.35), (34.6, 56.1),
                    (35.1, 55.6), (35.2, 55.1), (34.7, 54.6), (34.2, 54.2), (34.4, 53.9), (35.2, 53.8), (35.9, 53.6), (36.6, 53.35), (36.9, 52.9),
                    (37.2, 52.4), (37.7, 52.1), (38.3, 51.9), (39.0, 51.75), (39.2, 51.5), (39.15, 51.0), (39.6, 50.7), (40.2, 50.2), (40.9, 49.85),
                    (41.8, 49.65), (42.6, 49.6), (43.2, 49.35), (43.9, 49.25), (44.5, 49.0), (44.75, 48.85), (44.55, 48.55), (44.4, 48.2), (44.7, 47.7),
                    (45.2, 47.0), (45.9, 46.4), (45.6, 45.6), (45.2, 44.8), (45.3, 44.0), (45.2, 43.65), (44.7, 43.45), (44.45, 43.1), (43.8, 43.15),
                    (43.0, 43.25), (42.4, 43.3), (41.6, 43.4), (40.7, 43.65), (40.0, 43.95), (39.3, 44.3), (38.6, 44.5), (38.0, 44.65), (37.7, 44.6),
                    (36.0, 44.0), (32.0, 43.5), (20.0, 43.5)]
VICHY = [(8.0, 46.6), (6.3, 46.42), (6.2, 46.22), (5.95, 46.15), (5.85, 46.35), (5.6, 46.9), (5.2, 46.95), (4.85, 46.75), (4.4, 46.6), (4.0, 46.45), (3.35, 46.6), (2.7, 46.9), (2.1, 47.2), (1.6, 47.3),
         (1.0, 47.25), (0.7, 46.9), (0.65, 46.4), (0.4, 45.9), (0.35, 45.4), (0.15, 44.9), (-0.2, 44.55), (-0.4, 44.0), (-0.75, 43.45), (-1.15, 43.2),
         (-1.3, 42.8), (0.0, 42.0), (3.0, 42.0), (8.0, 41.0), (10.0, 41.0), (10.0, 44.0), (8.0, 46.2)]
CUT += [
    ((1942,), "Denmark", rect(-25.0, 63.0, -13.0, 67.0), "Iceland"),
    # the west
    ((1942,), "France", ALSACE_LORRAINE, "Germany"),
    ((1942,), "France", VICHY, "Vichy France"),
    ((1942,), "France", rect(-10.0, 40.0, 12.0, 52.0), "France (occupied zone)"),
    ((1942,), "Belgium", [(5.95, 50.8), (5.98, 50.5), (5.9, 50.25), (6.2, 50.05), (6.6, 50.1), (6.6, 50.8)], "Germany"),  # Eupen and Malmedy
    # Czechoslovakia and Poland
    ((1942,), "Czechoslovakia", [(12.0, 51.2), (19.0, 51.2), (18.8, 49.5), (18.4, 49.35), (18.1, 49.1), (17.6, 48.85), (17.1, 48.8), (16.9, 48.5), (12.0, 48.0)],
     "Protectorate of Bohemia and Moravia"),
    ((1942,), "Czechoslovakia", [(16.0, 47.5), (16.0, 50.0), (22.3, 50.0), (22.55, 49.05), (22.25, 48.75), (22.1, 48.3), (22.0, 47.5)], "Slovakia"),
    ((1942,), "Czechoslovakia", EVERYWHERE, "Hungary"),  # Transcarpathia, taken in March 1939
    ((1942,), OSTLAND, [(20.8, 55.95), (21.2, 55.85), (21.6, 55.6), (21.9, 55.3), (22.6, 55.15), (22.4, 54.95), (20.8, 55.1)], "Germany"),  # Memel
    ((1942,), "Poland", GENERAL_GOVERNMENT, "General Government"),
    ((1942,), "Poland", [(22.0, 52.95), (22.6, 52.55), (23.6, 52.45), (24.2, 52.65), (24.6, 53.0), (24.5, 53.6), (23.9, 54.0), (22.0, 54.6)], "Germany"),  # Białystok
    ((1942,), "Poland", rect(15.0, 48.0, 23.2, 55.0), "Germany"),
    ((1942,), "Poland", rect(22.5, 52.5, 28.5, 56.5), OSTLAND),
    ((1942,), "Poland", EVERYWHERE, UKRAINE_RK),
    # the Soviet Union
    ((1942,), "USSR", BEHIND_THE_FRONT, OCCUPIED_USSR),
    ((1942,), OCCUPIED_USSR, [(20.0, 60.0), (28.0, 59.9), (27.95, 59.3), (27.5, 58.7), (27.7, 57.8), (28.2, 57.0), (28.2, 56.2), (28.6, 55.5), (28.7, 54.6),
                              (28.6, 53.8), (28.3, 53.1), (27.9, 52.5), (20.0, 52.5)], OSTLAND),
    ((1942,), OCCUPIED_USSR, [(27.0, 48.4), (28.1, 49.0), (28.9, 48.85), (29.6, 48.45), (30.5, 48.15), (30.9, 47.9), (31.3, 47.5), (31.9, 47.1), (31.95, 46.6),
                              (31.5, 46.2), (30.0, 45.5), (27.0, 46.0)], "Transnistria"),
    ((1942,), OCCUPIED_USSR, [(20.0, 52.5), (28.6, 52.5), (29.5, 52.4), (30.5, 52.4), (30.6, 51.7), (31.2, 51.2), (32.2, 50.9), (33.0, 50.6), (34.0, 50.35),
                              (34.8, 50.1), (35.4, 49.5), (35.6, 49.1), (36.3, 48.9), (36.9, 48.5), (37.0, 47.1), (36.7, 46.5), (35.3, 46.1), (34.6, 46.1),
                              (33.6, 46.15), (32.5, 45.7), (30.0, 45.5), (20.0, 45.0)], UKRAINE_RK),
    ((1942,), "USSR", [(31.0, 60.9), (32.6, 60.7), (33.2, 60.75), (34.0, 60.95), (35.2, 61.0), (35.4, 61.4), (34.9, 62.1), (34.9, 62.7), (34.6, 62.95), (33.6, 63.1),
                       (32.9, 63.6), (32.0, 64.2), (31.0, 64.8), (30.4, 65.2), (31.0, 65.6), (32.3, 65.8), (31.5, 66.4), (31.0, 67.0), (30.2, 67.6), (28.5, 68.0), (28.0, 64.0), (29.0, 61.5)], "East Karelia"),
    # south-eastern Europe: the Vienna awards of 1938-1940, Craiova (1940), and the partition of Yugoslavia and Greece (1941)
    ((1942,), "Romania", [(21.3, 47.05), (21.9, 46.9), (22.6, 46.85), (23.2, 46.7), (23.7, 46.6), (24.2, 46.55), (24.4, 46.35), (24.9, 46.3), (25.2, 46.0),
                          (25.5, 45.8), (25.9, 45.65), (26.3, 45.9), (26.5, 46.3), (26.1, 46.8), (25.6, 47.3), (25.1, 47.7), (24.6, 48.1), (22.5, 48.4), (21.0, 47.8)],
     "Hungary"),
    ((1942,), "Romania", [(26.4, 43.2), (26.6, 44.25), (27.0, 44.2), (27.6, 43.97), (28.6, 43.77), (29.0, 43.6), (28.8, 43.0)], "Bulgaria"),
    ((1942,), "Yugoslavia", [(16.0, 46.95), (16.15, 46.55), (16.5, 46.45), (16.9, 46.3), (17.0, 46.6), (16.4, 47.0)], "Hungary"),  # Prekmurje and Međimurje
    ((1942,), "Yugoslavia", [(13.5, 46.6), (13.75, 46.4), (14.0, 46.2), (14.5, 46.1), (14.9, 46.05), (15.2, 45.95), (15.65, 45.85), (15.7, 46.2), (16.2, 46.45),
                             (16.3, 47.0), (13.5, 47.0)], "Germany"),  # Upper Carniola and Lower Styria
    ((1942,), "Yugoslavia", [(13.4, 46.5), (14.0, 46.2), (14.5, 46.1), (14.9, 46.05), (15.2, 45.95), (15.4, 45.75), (15.3, 45.5), (14.6, 45.45), (14.4, 45.2),
                             (13.4, 45.3)], "Italy"),  # Ljubljana
    ((1942,), "Yugoslavia", [(14.7, 44.2), (15.5, 44.25), (16.0, 44.0), (16.5, 43.65), (16.6, 43.35), (16.3, 42.6), (14.7, 43.6)], "Italy"),  # Dalmatia
    ((1942,), "Yugoslavia", [(18.4, 42.6), (18.8, 42.6), (18.9, 42.25), (18.4, 42.2)], "Italy"),  # the Bay of Kotor
    ((1942,), "Yugoslavia", [(18.2, 46.2), (18.4, 45.7), (18.95, 45.6), (19.1, 45.4), (19.4, 45.2), (20.0, 45.17), (20.25, 45.15), (20.1, 45.7), (20.05, 46.4),
                             (18.2, 46.4)], "Hungary"),  # Baranja and Bačka
    ((1942,), "Yugoslavia", [(13.4, 45.6), (15.0, 46.9), (16.9, 46.8), (18.9, 46.0), (19.4, 45.2), (20.35, 45.05), (20.38, 44.83), (19.9, 44.72), (19.35, 44.9),
                             (19.1, 44.4), (19.4, 44.0), (19.2, 43.55), (18.7, 43.25), (18.45, 42.95), (18.42, 42.5), (16.0, 42.2), (13.4, 44.6)], "Croatia"),
    ((1942,), "Yugoslavia", [(18.4, 42.7), (18.45, 42.95), (18.7, 43.25), (19.2, 43.55), (19.8, 43.5), (20.3, 43.1), (20.2, 42.85), (20.0, 42.6), (19.6, 42.5),
                             (19.4, 42.1), (19.3, 41.7), (18.4, 42.0)], "Montenegro"),
    ((1942,), "Yugoslavia", [(23.3, 43.6), (22.5, 43.3), (22.2, 43.1), (21.8, 42.65), (21.4, 42.3), (21.1, 41.95), (20.9, 41.6), (20.9, 41.2), (20.7, 40.7),
                             (23.3, 40.7)], "Bulgaria"),  # Vardar Macedonia and Pirot
    ((1942,), "Yugoslavia", [(19.9, 42.6), (20.3, 42.85), (20.9, 42.8), (21.3, 42.6), (21.6, 42.3), (21.1, 41.95), (20.9, 41.6), (20.9, 41.2), (20.8, 40.6), (20.3, 40.8),
                             (19.3, 41.7), (19.4, 42.1)], "Albania"),  # Kosovo and Debar
    ((1942,), "Yugoslavia", EVERYWHERE, "Serbia"),
    ((1942,), "Greece", [(23.2, 41.45), (23.4, 41.15), (23.85, 40.75), (24.3, 40.5), (25.9, 40.7), (26.05, 41.1), (26.1, 41.5), (26.2, 41.8), (23.2, 41.7)],
     "Bulgaria"),  # eastern Macedonia and western Thrace
    # Egypt as far as El Alamein
    ((1942,), "Egypt", [(24.0, 31.9), (29.0, 31.9), (28.95, 30.9), (28.9, 30.3), (28.0, 29.7), (25.4, 28.95), (24.0, 28.95)], "Axis-held Egypt"),
]

# ---------------------------------------------------------------------------------------------------------------------------
# 431 BC, 336 BC, 117, 476 and 1187: five more such years, close enough to their base that they take over its corrections.
def like(year, base, skip=()):
    """Give the snapshot of year every correction made to its base layer, except the CUTs that make the polities in skip."""
    for table in (RENAMES, OVERLORD_FIXES):
        for name, tests in table.items():
            table[name] = [(lambda y, test=test: test(base if y == year else y), to) for test, to in tests]
    REASSIGN.extend([(year, *rest) for y, *rest in REASSIGN if y == base])
    CUT[:] = [((*ys, year) if base in ys and year not in ys and to not in skip else ys, old, area, to) for ys, old, area, to in CUT]
    ASSIGN[:] = [((*ys, year) if base in ys and year not in ys else ys, area, to, keep) for ys, area, to, keep in ASSIGN]
    for _, _, spans in MISSING_LAND:
        held = [name for a, b, name in spans if a <= base <= b]
        if held and not any(a <= year <= b for a, b, _ in spans):
            spans.append((year, year, held[0]))


for year, base, skip in ((-431, -400, ("Egypt",)), (-336, -400, ("Egypt",)), (117, 100, ()), (476, 500, ()), (1187, 1200, ())):
    like(year, base, skip)

# --- Macedon and its northern neighbours, which these layers draw as part of the Greek city-states
MACEDONIA = [(20.8, 40.6), (20.95, 40.1), (21.6, 39.95), (22.3, 39.98), (22.95, 39.95), (22.95, 40.35), (23.1, 40.5), (23.55, 40.6), (23.7, 40.85),
             (23.55, 41.15), (23.1, 41.3), (22.4, 41.25), (21.6, 41.15), (21.0, 41.0)]
SOUTH_ILLYRIA = [(19.0, 40.4), (20.2, 40.5), (20.8, 40.6), (21.0, 41.0), (21.0, 42.3), (19.0, 42.3)]
UPPER_AXIOS = [(21.0, 41.0), (21.6, 41.15), (22.4, 41.25), (23.1, 41.3), (23.2, 41.28), (23.2, 42.3), (21.0, 42.3)]
RHODOPE = [(23.2, 41.28), (23.55, 41.15), (23.7, 40.85), (23.75, 40.95), (24.1, 41.02), (24.6, 41.1), (25.2, 41.1), (25.2, 42.3), (23.2, 42.3)]
rename(-500, {"Boii": "Etrurians"})  # the Etruscan towns of the Po valley; the Boii came about 400 BC
rename(-431, {"Boii": "Etrurians"})
subject(-500, "Achaemenid Empire", ["Kingdom of Macedon"])  # from the 510s to 479 BC
CUT += [
    ((-700,), "Greek city-states", MACEDONIA, None),
    ((-700,), "Greek city-states", [*UPPER_AXIOS[:4], *RHODOPE[:6], (24.6, 42.3), (21.0, 42.3)], None),
    ((-500,), "Greek city-states", MACEDONIA, "Kingdom of Macedon"),
    ((-431, -400), "Greek city-states", MACEDONIA, "Macedon"),
    *[((-500,), "Greek city-states", ring, None) for ring in (SOUTH_ILLYRIA, UPPER_AXIOS)],
    ((-500,), "Greek city-states", RHODOPE, "Achaemenid Empire"),
    ((-431, -400, -336), "Greek city-states", SOUTH_ILLYRIA, "Illyrians"),
    ((-431, -400, -336), "Greek city-states", UPPER_AXIOS, "Thrace"),
    ((-431, -400), "Greek city-states", RHODOPE, "Odrysian Kingdom"),
    # Rome held Latium, and its coast only as far as Anxur (Terracina), until the 340s
    ((-431, -400), "Roman Republic", rect(12.5, 40.0, 15.0, 41.28), None),
]

# --- 431 BC: the two leagues at the outbreak of the Peloponnesian War, after Thucydides 2.9
PELOPONNESE_TO_LOCRIS = [(20.9, 36.2), (20.98, 37.95), (21.2, 38.28), (21.9, 38.32), (22.4, 38.28), (22.35, 38.5), (22.4, 38.72), (22.55, 38.84), (22.8, 38.84),
                         (23.0, 38.76), (23.25, 38.75), (23.45, 38.55), (23.6, 38.43), (23.72, 38.36), (23.62, 38.25), (23.35, 38.18), (23.47, 38.05),
                         (23.4, 37.9), (23.3, 37.7), (23.8, 37.4), (23.3, 37.1), (23.3, 36.2)]
AMBRACIA = [(20.55, 38.75), (20.55, 39.05), (20.75, 39.18), (20.85, 39.32), (21.2, 39.32), (21.25, 39.0), (21.0, 38.86), (20.85, 38.75)]  # with Leucas, Anactorium
ACHAEA = [(21.2, 38.3), (21.3, 38.03), (21.75, 37.93), (22.3, 37.95), (22.45, 38.2), (21.9, 38.32)]
ARGOS = [(22.42, 37.42), (22.45, 37.72), (22.75, 37.85), (22.95, 37.7), (22.95, 37.45), (22.75, 37.4)]
ATTICA = [(23.72, 38.36), (23.62, 38.25), (23.35, 38.18), (23.47, 38.05), (23.4, 37.9), (23.8, 37.5), (24.3, 37.6), (24.15, 38.2), (23.95, 38.36)]
CHALCIDICE = [(22.95, 39.8), (22.95, 40.35), (23.1, 40.5), (23.55, 40.6), (23.7, 40.85), (23.75, 40.95), (24.1, 41.02), (24.6, 41.1), (25.2, 41.12), (25.9, 41.08),
              (26.25, 40.95), (26.25, 40.62), (25.0, 40.5), (24.5, 39.8)]  # with Amphipolis, Abdera, Aenus
THRACIAN_CHERSONESE = [(26.1, 40.35), (26.6, 40.75), (26.95, 40.72), (26.75, 40.4), (26.3, 40.0), (26.1, 40.1)]
BYZANTIUM = [(27.3, 40.8), (27.4, 41.12), (28.2, 41.22), (28.95, 41.35), (29.12, 41.25), (29.02, 41.0), (28.95, 40.8)]  # with Perinthus, Selymbria
CHALCEDON = [(29.0, 41.02), (29.12, 41.3), (29.45, 41.25), (29.5, 40.85), (29.1, 40.9)]
IONIA = [(28.2, 40.6), (28.15, 40.28), (27.6, 40.18), (27.0, 40.16), (26.62, 40.02), (26.5, 39.72), (26.9, 39.75), (27.15, 39.6), (27.12, 39.4), (26.98, 39.15),
         (27.2, 38.95), (27.3, 38.7), (27.25, 38.4), (27.4, 38.25), (27.55, 38.0), (27.5, 37.7), (27.65, 37.5), (27.9, 37.3), (28.15, 37.12), (28.5, 37.0),
         (28.5, 35.8), (27.0, 35.8), (26.9, 36.9), (25.6, 38.0), (25.6, 39.5), (25.9, 40.0), (26.3, 40.05), (26.75, 40.4), (27.4, 40.6)]  # Cyzicus to Caria, the islands
HISTIAEA = [(22.8, 38.84), (23.0, 38.78), (23.25, 38.75), (23.5, 38.58), (23.3, 39.1), (22.95, 39.05)]  # the western tip of Euboea
CYCLADES = [(24.55, 38.05), (24.8, 38.1), (25.9, 37.3), (25.7, 36.8), (24.85, 36.8), (24.85, 37.35)]  # all but Melos and Thera
ACARNANIA = [(20.75, 38.8), (21.0, 38.86), (21.25, 39.0), (21.45, 38.95), (21.45, 38.5), (21.3, 38.25), (21.0, 38.4)]
NAUPACTUS = [(21.65, 38.33), (21.65, 38.58), (22.12, 38.58), (22.12, 38.33)]
CORCYRA, CEPHALONIA = rect(19.5, 39.55, 19.97, 39.9), rect(20.2, 37.6, 20.97, 38.5)
ASSIGN += [((-431,), ring, "Athens and allies", []) for ring in (ATTICA, EUBOEA, HISTIAEA, CHALCIDICE, THRACIAN_CHERSONESE, BYZANTIUM, CHALCEDON, IONIA, CYCLADES,
                                                                 ACARNANIA, NAUPACTUS, CORCYRA, CEPHALONIA)]
ASSIGN += [((-431,), ring, "Sparta and allies", []) for ring in (PELOPONNESE_TO_LOCRIS, AMBRACIA)]
ASSIGN += [((-431,), ring, "Greek city-states", []) for ring in (ACHAEA, ARGOS)]  # neutral

# --- 336 BC: Alexander's accession, with the borders Philip II left; Persia as it was until 334
subject(-336, "Macedon", ["League of Corinth"])
EPIRUS = [(19.0, 40.4), (20.2, 40.5), (20.8, 40.6), (21.1, 39.95), (21.25, 39.5), (21.15, 39.3), (20.85, 39.3), (20.6, 39.0), (20.0, 39.2), (19.98, 39.85),
          (19.7, 40.0)]
LACONIA = [(22.25, 37.25), (22.6, 37.3), (22.85, 37.15), (23.3, 36.95), (23.3, 36.2), (22.32, 36.2), (22.32, 36.75), (22.25, 37.0)]
# Macedonia with Paeonia, Thessaly (Philip was its archon for life) and Thrace south of the Haemus, conquered in 342-340 BC
PHILIPS_KINGDOM = [(20.7, 40.4), (21.1, 39.95), (21.25, 39.5), (21.5, 39.1), (22.2, 38.98), (22.7, 39.0), (23.1, 39.02), (23.4, 39.1), (24.5, 39.8), (26.1, 40.0),
                   (26.75, 40.4), (27.3, 40.75), (28.2, 40.9), (29.2, 41.2), (28.6, 42.4), (28.0, 42.74), (26.5, 42.78), (25.0, 42.76), (24.0, 42.7),
                   (23.3, 42.3), (22.6, 42.1), (21.6, 41.95), (20.8, 41.4), (20.6, 41.0)]
CUT += [
    ((-336, -323), "Greek city-states", EPIRUS, "Epirus"),
    ((-323,), "Empire of Alexander", EPIRUS, "Epirus"),
    ((-336,), "Greek city-states", LACONIA, "Sparta"),
    ((-336,), "Greek city-states", [(19.4, 36.8), (22.0, 36.2), (23.9, 36.3), (24.2, 36.9), (25.9, 36.7), (25.9, 37.4), (24.9, 38.3), (23.5, 39.6), (22.8, 41.0),
                                    (19.4, 41.0)], "League of Corinth"),
    ((-336,), "Odrysian Kingdom", rect(22.0, 39.5, 31.0, 46.0), "Thrace"),  # what Philip did not take, north of the Haemus
]
ASSIGN += [
    ((-336,), PHILIPS_KINGDOM, "Macedon", []),
    ((-336,), BYZANTIUM, "Greek city-states", []),  # besieged by Philip in vain in 340 BC
    # Latium and northern Campania, after the Latin War of 340-338 BC
    ((-336,), [(11.6, 42.0), (12.2, 42.3), (12.6, 42.25), (12.9, 41.95), (13.4, 41.65), (13.9, 41.5), (14.2, 41.3), (14.45, 41.1), (14.2, 40.93), (14.08, 40.78), (13.95, 40.6),
               (12.0, 41.0)], "Roman Republic", []),
]

# --- 117: Trajan's conquests, in the last months of his reign
subject(117, "Roman Empire", ["Parthamaspates"])
# the province of Dacia, with the plain of Wallachia and southern Moldavia, held from Lower Moesia until 118
DACIA_117 = [(20.35, 44.9), (20.3, 45.3), (20.7, 46.0), (21.6, 46.35), (22.5, 46.9), (22.9, 47.3), (24.0, 47.45), (25.0, 47.15), (25.9, 46.5), (26.4, 45.9),
             (27.0, 45.95), (28.2, 46.0), (28.4, 45.3), (28.2, 44.2), (27.0, 44.0), (25.6, 43.5), (24.4, 43.6), (22.9, 43.8), (22.4, 44.4), (21.3, 44.6)]
CUT += [
    *[((117,), old, EVERYWHERE, "Roman Empire") for old in ("Dacia", "Armenia")],  # made provinces in 106 and 114
    ((117,), "Nabatean Kingdom", EVERYWHERE, None),  # annexed in 106; ARABIA gives its land to Rome
    ((200,), "Roman Empire", [(19.4, 45.6), (20.2, 45.35), (20.8, 44.75), (21.2, 45.0), (21.8, 44.9), (22.45, 44.7), (22.7, 44.2), (22.95, 43.9), (24.4, 43.76),
                              (25.6, 43.66), (26.8, 44.1), (27.95, 44.2), (27.9, 45.5), (28.0, 49.0), (19.4, 49.0)], None),  # DACIA_200 gives the province back
    ((117,), "Roman Empire", [(24.0, 47.45), (25.0, 47.15), (25.9, 46.5), (26.4, 45.9), (27.0, 45.95), (27.6, 45.98), (28.2, 47.5), (25.5, 48.5), (22.0, 48.5),
                              (22.0, 47.4), (22.9, 47.3)], None),
    # the provinces of Mesopotamia and Assyria, down to Dura and the lower Diyala
    ((117,), "Parthian Empire", [(37.5, 38.7), (43.3, 38.7), (44.6, 38.0), (44.7, 37.4), (45.2, 36.4), (45.2, 35.5), (44.9, 34.5), (44.2, 33.85), (42.9, 33.6), (41.0, 33.8),
                                 (37.0, 35.0)], "Roman Empire"),
    # Babylonia and Characene, under the king Trajan crowned in Ctesiphon
    ((117,), "Parthian Empire", [(41.0, 33.8), (42.9, 33.6), (44.2, 33.85), (44.9, 34.5), (45.7, 33.7), (46.4, 32.9), (47.4, 32.1), (47.9, 31.3), (48.4, 30.6),
                                 (49.0, 29.9), (48.0, 29.0), (41.0, 32.0)], "Parthamaspates"),
]
# without Wallachia east of the Olt and its watch-line, given up by Hadrian
DACIA_200 = [*DACIA_117[:9], (26.1, 45.7), (25.3, 45.45), (24.8, 45.3), (24.75, 44.5), (24.95, 43.7), (24.4, 43.6), (22.9, 43.8), (22.4, 44.4), (21.3, 44.6)]
ARABIA = [(32.2, 31.4), (34.3, 31.7), (35.5, 31.5), (36.4, 32.8), (36.9, 32.3), (37.3, 31.4), (37.2, 30.2), (37.6, 29.0), (38.2, 27.8), (38.4, 25.9), (32.5, 25.9)]
ASSIGN += [((117,), DACIA_117, "Roman Empire", []), ((200,), DACIA_200, "Roman Empire", []), ((117, 200), ARABIA, "Roman Empire", [])]

# --- 476: the west when the last emperor in Italy was deposed
# Julius Nepos, expelled from Italy in 475, was still recognised in Dalmatia until 480
NEPOS = [(13.9, 44.6), (14.2, 45.35), (15.2, 45.35), (16.3, 45.05), (17.3, 44.9), (18.4, 44.85), (19.4, 44.75), (19.4, 41.9), (18.0, 41.8)]
SOISSONS = [(1.2, 50.25), (2.5, 49.95), (3.6, 49.95), (4.6, 49.7), (5.3, 49.0), (5.2, 48.2), (3.7, 47.9), (3.0, 47.45), (1.5, 47.6), (0.3, 47.35),
            (-1.0, 47.25), (-2.6, 47.2), (-2.6, 48.0), (-1.7, 48.9), (-2.2, 50.0)]
SOUTH_OF_LOIRE = [(-2.6, 46.0), (-2.6, 47.2), (-1.0, 47.25), (0.3, 47.35), (1.5, 47.6), (3.0, 47.45), (3.66, 46.9), (3.66, 46.0)]
ALEMANNIA = [(7.0, 49.3), (8.9, 49.5), (10.3, 49.2), (10.6, 48.6), (10.3, 47.5), (9.5, 47.05), (8.4, 46.9), (7.4, 47.2), (6.95, 47.6), (6.9, 48.5)]
CUT += [
    ((500,), "Franks", SOUTH_OF_LOIRE, "Visigoths"),  # until the battle of Vouillé in 507
    ((476,), "Ostrogoths", EVERYWHERE, "Kingdom of Odoacer"),  # with most of Sicily, given up by the Vandals for tribute
    ((476,), "Kingdom of Odoacer", NEPOS, "Western Roman Empire"),
    ((476,), "Kingdom of Odoacer", [(16.0, 49.0), (16.1, 47.5), (16.2, 46.6), (16.7, 46.0), (17.2, 45.3), (18.4, 44.85), (19.4, 44.75), (19.4, 49.0)], None),  # Pannonia
    ((476,), "Anglo-Saxons", [(-2.6, 50.0), (0.25, 50.5), (0.1, 51.45), (-0.9, 51.6), (-0.8, 53.6), (-1.0, 55.6), (-2.6, 55.6)], "Brittonic kingdoms"),
    *[((476, 500), old, GEPIDIA, "Gepids") for old in (None, "Eastern Roman Empire")],  # from the 450s; Sirmium until 504
    ((476, 500), None, rect(20.3, 44.4, 22.0, 45.0), "Eastern Roman Empire"),
]
ASSIGN += [
    ((476,), SOUTH_OF_LOIRE, "Visigoths", ["Armorica"]),
    ((476,), [(2.9, 47.4), (3.6, 48.0), (5.3, 48.3), (5.6, 47.9), (3.9, 47.2), (3.66, 46.4)], "Burgundians", []),
    ((476,), SOISSONS, "Domain of Soissons", ["Armorica", "Visigoths"]),
    ((476,), ALEMANNIA, "Alamans", []),
]

# --- 1187: Saladin's lands on the eve of the battle of Hattin
rename(1187, {"Principality of Galicia-Volhynia": "Other Rus Principalities"})  # united in 1199
subject(1187, "Ayyubid Sultanate", ["Zengids"])  # Mosul submitted in 1186
JERUSALEM_1187 = [(35.2, 33.95), (35.6, 34.02), (35.8, 33.95), (35.72, 33.5), (35.66, 33.2), (35.68, 32.75), (35.75, 32.5), (35.62, 32.2), (35.6, 31.9), (35.95, 31.7),
                  (36.02, 31.2), (35.9, 30.6), (35.6, 30.15), (35.3, 29.8), (34.98, 29.75), (34.6, 30.4), (34.3, 31.1), (34.05, 31.35), (34.4, 32.3), (34.8, 33.2)]
TRIPOLI_1187 = [(35.35, 33.98), (35.6, 34.02), (35.95, 34.2), (36.25, 34.55), (36.42, 34.8), (36.25, 35.0), (36.1, 35.1), (35.6, 35.15), (35.5, 34.5)]
ANTIOCH_1187 = [(35.55, 35.15), (36.1, 35.1), (36.3, 35.5), (36.45, 35.9), (36.45, 36.3), (36.25, 36.58), (35.9, 36.6), (35.5, 36.1)]
CUT += [
    ((1187, 1200), "Almohad Caliphate", rect(1.0, 38.5, 4.5, 40.2), "Almoravid dynasty"),  # the Banu Ghaniya held the Balearics until 1203
    # Khwarazm itself, a tributary of the Kara Khitai but not their land
    ((1187, 1200), "Kara Khitai Khaganate", rect(50.0, 36.0, 62.5, 43.8), "Khwarazmian Empire"),
    ((1187, 1200), "Bulgar Khanate", rect(16.0, 42.0, 18.7, 44.0), "Serbia"),  # Hum
    ((1187, 1200), "Khwarazmian Empire", [(40.0, 24.0), (40.0, 31.0), (45.0, 29.4), (46.6, 28.95), (47.9, 29.35), (48.6, 29.7), (49.6, 29.0), (50.6, 27.8),
                                          (51.6, 26.7), (52.5, 25.5), (52.5, 24.0)], None),  # the Arabian shore of the Gulf
    # the last Seljuk sultan of Iraq and his atabegs, until 1194; Kerman under the Oghuz chief Malik Dinar
    ((1187,), "Khwarazmian Empire", [(44.0, 38.2), (49.0, 37.8), (51.0, 37.5), (54.0, 37.2), (54.3, 35.5), (55.0, 34.0), (55.4, 32.0), (55.4, 31.6), (55.0, 30.0),
                                     (55.0, 24.0), (40.0, 24.0), (40.0, 38.2)], "Seljuk Empire"),
    ((1187,), "Khwarazmian Empire", [(54.9, 24.0), (54.9, 30.0), (55.4, 31.6), (56.6, 31.9), (58.2, 31.5), (59.4, 31.0), (59.7, 29.4), (60.6, 27.5), (61.0, 24.0)], "Oghuz"),
    # Bulgaria between the Haemus and the Danube, in revolt since 1185
    ((1187,), "Bulgar Khanate", [(18.0, 45.4), (22.7, 45.2), (22.9, 43.9), (23.3, 43.3), (24.0, 42.9), (25.0, 42.78), (26.5, 42.8), (27.6, 42.9), (27.7, 43.4),
                                 (29.0, 43.5), (29.0, 41.0), (18.0, 41.0)], "Byzantine Empire"),
]
ASSIGN += [((1187,), ring, name, []) for ring, name in ((JERUSALEM_1187, "Kingdom of Jerusalem"), (TRIPOLI_1187, "County of Tripoli"),
                                                        (ANTIOCH_1187, "Principality of Antioch"))]


# the year of the "today's borders" layer when the timeline ends before today; None uses the last snapshot
MODERN = None

# --- after an independent check of the five maps; the neighbouring snapshots shared most of these faults
PEOPLES.add("Italic peoples")
for y in (100, 117):
    subject(y, "", ["Suren Kingdom"])  # no source makes it a vassal of the Kushans
for y in (1187, 1200):
    subject(y, "Denmark", ["Pomerania"])  # a Danish fief from 1185 to 1227
    subject(y, "Angevin Empire", ["Britany"])
# Italy: the Greeks held the coast of the south, not its hills; Veii was Etruscan until 396 BC
ITALIC_EAST = [(14.6, 41.3), (15.0, 42.3), (16.3, 42.1), (18.9, 40.4), (18.5, 39.6), (17.95, 40.05), (17.7, 40.27), (17.5, 40.42), (17.4, 40.62), (17.05, 40.68),
               (16.7, 40.55), (16.45, 40.3), (16.25, 40.05), (16.2, 39.8), (16.2, 39.55), (16.5, 39.38), (16.8, 39.25), (16.75, 39.02), (16.42, 38.8), (16.3, 38.5)]
SOUTH_ITALY = [*ITALIC_EAST, (16.1, 38.38), (16.05, 38.55), (16.25, 38.75), (16.2, 39.0), (16.1, 39.3), (15.95, 39.7), (15.8, 40.0), (15.45, 40.25), (15.2, 40.55), (14.9, 40.75)]
SOUTH_ITALY_336 = [*ITALIC_EAST, (16.05, 38.35), (15.75, 38.45), (15.5, 39.0), (15.5, 40.0), (15.35, 40.08), (15.4, 40.22), (15.1, 40.3), (14.6, 40.3)]  # Lucanians, Bruttians
VEII = [(11.5, 42.7), (11.5, 41.7), (12.22, 41.74), (12.42, 41.87), (12.5, 41.96), (12.52, 42.08), (12.65, 42.25), (12.65, 42.7)]
CUT += [
    *[(ys, old, SOUTH_ITALY, "Italic peoples") for ys, old in (((-500,), "Greek city-states"), ((-431, -400), "Greek colonies"))],
    *[(ys, old, SOUTH_ITALY_336, "Italic peoples") for ys, old in (((-336,), "Greek colonies"), ((-323, -300), "Greek city-states"))],
    ((-431, -400), "Roman Republic", VEII, "Etrurians"),
    ((-336,), "Etrurians", [(12.0, 44.4), (12.1, 43.72), (12.3, 43.7), (13.3, 42.6), (14.2, 42.9), (14.2, 44.4)], "Celts"),  # the Senones
]
ASSIGN += [
    ((-336,), [(14.08, 40.78), (14.15, 40.9), (14.3, 40.95), (14.45, 40.85), (14.4, 40.72), (14.2, 40.7)], "Greek colonies", []),  # Naples
    ((-431,), [(23.15, 38.16), (23.17, 38.25), (23.3, 38.265), (23.42, 38.24), (23.45, 38.1), (23.3, 38.12)], "Athens and allies", []),  # Plataea
    ((-431,), [(23.15, 40.2), (23.18, 40.42), (23.45, 40.45), (23.6, 40.3), (23.5, 40.18), (23.3, 40.17)], "Greek city-states", []),  # Potidaea, Olynthus
]

# the Rhine and Danube frontiers: the river's left bank, and the land beyond it that Rome held from the 70s to about 260
RHINE_BANK = [(5.0, 50.3), (5.0, 52.0), (6.0, 51.88), (6.3, 51.8), (6.6, 51.6), (6.73, 51.4), (6.72, 51.2), (6.9, 51.05), (7.0, 50.92), (7.1, 50.72), (7.3, 50.53), (7.6, 50.35), (7.65, 50.15),
              (7.9, 49.97), (8.3, 50.02), (8.35, 49.8), (8.45, 49.4), (8.3, 49.0), (7.5, 49.0), (6.5, 50.0)]
NORICAN_BANK = [(15.5, 48.0), (15.7, 48.38), (16.35, 48.28), (16.6, 48.16), (17.0, 48.15), (17.2, 48.03), (17.8, 47.78), (17.0, 47.6)]
TAUNUS = [(7.3, 50.53), (7.7, 50.42), (8.1, 50.25), (8.45, 50.38), (8.75, 50.48), (8.95, 50.3), (9.0, 50.05)]
SOUTH_OF_THE_LIMES = [(12.2, 48.9), (11.5, 48.3), (9.8, 47.6), (8.5, 47.3), (7.6, 47.4), (7.6, 48.5), (7.9, 49.3), (7.6, 50.1)]
AGRI_117 = [*TAUNUS, (9.12, 49.8), (9.05, 49.6), (9.15, 49.25), (9.2, 48.85), (9.4, 48.68), (9.75, 48.6), (10.2, 48.72), (10.9, 48.82), (11.6, 48.85), *SOUTH_OF_THE_LIMES]
AGRI_200 = [*TAUNUS, (9.22, 49.7), (9.42, 49.45), (9.62, 48.9), (9.75, 48.82), (10.1, 48.9), (10.75, 49.12), (11.4, 48.98), (11.85, 48.88), *SOUTH_OF_THE_LIMES]
BOHEMIA = [(12.0, 50.4), (12.1, 49.5), (12.6, 49.0), (13.4, 48.4), (14.4, 48.1), (15.6, 48.3), (16.3, 48.25), (17.5, 48.5), (17.5, 49.8), (16.3, 50.1), (15.7, 50.75), (14.9, 50.95),
           (14.0, 51.05), (13.2, 50.95)]
ASSIGN += [
    ((-1, 100, 117, 200), BOHEMIA, "Boihaenum", ["Roman Empire"]),
    ((100, 117), AGRI_117, "Roman Empire", []), ((200,), AGRI_200, "Roman Empire", []),
    ((-1, 100, 117, 200, 300), RHINE_BANK, "Roman Empire", []), ((400,), RHINE_BANK, "Western Roman Empire", []),
    ((476, 500), RHINE_BANK, "Franks", ["Alamans", "Domain of Soissons"]), ((555,), RHINE_BANK, "Frankish Kingdom", []),
    ((-1, 100, 117, 200), NORICAN_BANK, "Roman Empire", []),
    ((400, 476, 500, 555), [(20.1, 44.4), (20.1, 44.75), (20.3, 44.86), (20.52, 44.84), (20.85, 44.73), (21.1, 44.68), (21.1, 44.4)], "Eastern Roman Empire", []),  # Singidunum
]
# south of the Caucasus: Colchis under Pontus and then Rome, Iberia up to the main ridge
COLCHIS = [(39.9, 43.55), (41.0, 43.35), (42.0, 43.2), (42.8, 43.0), (43.4, 42.82), (43.5, 42.2), (43.2, 41.9), (42.6, 41.75), (42.0, 41.6), (41.5, 41.35), (40.5, 41.2), (39.5, 42.5)]
IBERIA = [(43.4, 42.82), (44.0, 42.7), (44.6, 42.65), (45.5, 42.45), (46.4, 41.95), (46.6, 41.5), (46.4, 41.1), (45.5, 41.2), (44.0, 41.1), (43.0, 41.1), (42.0, 41.2), (42.0, 41.6), (42.6, 41.75), (43.2, 41.9), (43.5, 42.2)]
ALBANIA_N = [(46.4, 41.95), (47.2, 41.55), (47.9, 41.3), (48.3, 41.9), (48.7, 41.9), (49.6, 40.9), (50.8, 40.7), (50.8, 40.0), (49.3, 40.2), (47.5, 40.8), (46.4, 41.1), (46.6, 41.5)]
ASSIGN += [
    ((-100,), COLCHIS, "Kingdom of Pontus", ["Armenia"]), ((100, 117, 200), COLCHIS, "Roman Empire", ["Armenia"]),
    ((-100, -1, 100, 117, 200), IBERIA, "Kingdom of Iberia", ["Armenia", "Roman Empire"]), ((-100, -1, 100, 117, 200), ALBANIA_N, "Caucasian Albania", ["Armenia"]),
]

# Raetia went with Italy, and the Thuringians' heartland lay between the Harz and the Saale
RAETIA = [(8.45, 45.9), (8.5, 47.3), (9.5, 47.6), (11.0, 47.6), (11.0, 45.9)]
CUT += [((476,), "Burgundians", RAETIA, "Kingdom of Odoacer"), ((500,), "Burgundians", RAETIA, "Ostrogoths")]
ASSIGN += [((476, 500), [(9.4, 51.9), (10.6, 51.95), (11.4, 52.1), (12.1, 51.85), (12.4, 51.3), (12.1, 50.7), (11.7, 50.3), (11.4, 49.8), (10.0, 49.8)], "Turingians",
            ["Saxons", "Franks", "Alamans", "Ostrogoths", "Kingdom of Odoacer"])]

# the high Middle Ages
CUT += [
    # Spoleto and the March were the emperor's until 1198
    ((1100, 1187), "Papal States", [(11.8, 44.5), (11.9, 43.6), (12.35, 42.95), (12.55, 42.55), (12.8, 42.2), (13.2, 42.05), (13.4, 41.9), (14.4, 42.3), (14.4, 44.5)], "Holy Roman Empire"),
    ((1187, 1200), "Navarre", [(-3.6, 42.75), (-2.6, 42.55), (-2.4, 42.5), (-2.0, 42.35), (-1.9, 42.15), (-1.95, 41.95), (-1.95, 40.9), (-3.6, 40.9)], "Castilla"),
    ((1279, 1300), "Navarre", [(-3.6, 42.75), (-2.6, 42.55), (-2.4, 42.5), (-2.0, 42.35), (-1.9, 42.15), (-1.95, 41.95), (-1.95, 40.9), (-3.6, 40.9)], "Castile"),
    ((1187, 1200, 1279, 1300), "Navarre", [(-1.95, 40.9), (-1.95, 41.95), (-1.7, 41.97), (-1.4, 41.95), (-1.25, 42.3), (-0.95, 42.65), (-0.7, 42.95), (-0.1, 42.9), (0.0, 40.9)], "Aragón"),
]
ABRUZZO = [(14.4, 43.0), (13.9, 42.89), (13.6, 42.78), (13.3, 42.72), (13.1, 42.55), (13.05, 42.3), (13.1, 42.05), (13.4, 41.9), (13.5, 41.65), (13.55, 41.5), (13.4, 41.25), (15.0, 41.3), (15.5, 42.4)]
WEST_OF_VALLADOLID = [(-4.6, 42.7), (-4.95, 42.4), (-5.05, 41.9), (-5.1, 41.4), (-5.05, 41.0), (-5.45, 40.6), (-5.65, 40.35), (-6.2, 40.15), (-6.15, 39.9), (-5.0, 39.9), (-4.0, 41.0), (-4.0, 42.5)]
LA_MANCHA = [(-5.3, 40.1), (-5.0, 39.4), (-4.6, 38.88), (-3.9, 38.75), (-3.3, 38.85), (-2.9, 39.2), (-2.3, 39.5), (-1.7, 39.85), (-1.5, 40.2), (-2.5, 40.6), (-5.0, 40.6)]
CUMBRIA = [(-3.9, 53.9), (-3.75, 54.85), (-3.05, 54.98), (-2.7, 55.18), (-2.3, 55.42), (-2.1, 55.65), (-2.03, 55.82), (-1.5, 55.8), (-1.8, 54.4), (-2.2, 53.9)]
SOUTH_WALES = [(-5.6, 51.5), (-5.4, 51.95), (-4.7, 51.92), (-4.2, 51.75), (-3.6, 51.7), (-3.1, 51.92), (-2.9, 52.05), (-2.4, 52.05), (-2.4, 51.2)]
EAST_BRITTANY = [(-2.7, 48.8), (-1.5, 48.68), (-1.15, 48.45), (-1.1, 47.9), (-1.1, 47.35), (-1.5, 47.03), (-2.3, 46.9), (-3.2, 47.2), (-2.5, 48.0)]
EAST_OF_THE_RHONE = [(4.95, 46.5), (4.76, 46.1), (4.76, 45.7), (4.8, 45.3), (4.75, 44.8), (4.63, 44.3), (4.72, 44.0), (4.58, 43.7), (4.55, 43.2), (5.6, 43.1), (5.6, 46.5)]
ERZURUM = [(40.0, 40.45), (40.9, 40.72), (41.9, 40.95), (42.6, 40.95), (43.35, 40.88), (43.35, 40.3), (42.6, 40.08), (42.3, 39.75), (41.5, 39.55), (40.6, 39.55), (40.1, 39.8)]
ERZINCAN = [(37.7, 39.65), (38.8, 39.95), (39.6, 40.2), (40.0, 40.3), (40.1, 39.8), (40.3, 39.5), (39.5, 39.35), (38.6, 39.1), (37.8, 39.1)]
ASSIGN += [
    *[(ys, ABRUZZO, to, []) for ys, to in (((1187, 1200, 1279), "Sicily"), ((1300,), "Naples"))],
    ((1187, 1200), WEST_OF_VALLADOLID, "Castilla", []), ((1187,), LA_MANCHA, "Castilla", []),
    ((1100,), CUMBRIA, "England", []), ((1187, 1200), CUMBRIA, "Angevin Empire", []), ((1187, 1200), SOUTH_WALES, "Angevin Empire", []),
    ((1187, 1200), EAST_BRITTANY, "Britany", []), ((1100, 1187, 1200), EAST_OF_THE_RHONE, "Burgandy", []), ((1279, 1300), EAST_OF_THE_RHONE, "Holy Roman Empire", []),
    # Limousin and La Marche; Henry II also held Châteauroux
    ((1187,), [(0.4, 47.35), (1.3, 47.2), (1.8, 46.98), (1.9, 46.75), (2.15, 46.5), (2.35, 46.1), (2.3, 45.6), (2.45, 45.2), (2.4, 44.9), (1.0, 45.3), (0.4, 46.0)], "Angevin Empire", []),
    ((1200,), [(0.4, 46.6), (1.2, 46.5), (2.15, 46.4), (2.35, 46.1), (2.3, 45.6), (2.45, 45.2), (2.4, 44.9), (1.0, 45.3), (0.4, 46.0)], "Angevin Empire", []),
    ((1187, 1200), ERZURUM, "Saltukids", ["Byzantine Empire"]), ((1187, 1200), ERZINCAN, "Mengujekids", ["Byzantine Empire"]),
    ((1187,), [(43.35, 40.88), (44.0, 40.8), (44.2, 40.3), (43.35, 40.25)], "Eldiguzids", []),  # the Shaddadids of Ani, their vassals
]

# --- after checking the owner of some 300 towns on every snapshot against histories of each place (December 2026)
PEOPLES.add("Atlantic Bronze Age cultures")
IDENTITY_GROUPS["este"] = ["Ferrara and Modena", "Modena"]
IDENTITY_GROUPS["yugoslavia"] = ["Yugoslavia"]
VARIANTS["Yugoslavia"] = [(lambda y: y >= 1992, "federal")]
for old, test, new in (("Serbia", lambda y: y in (1994, 2000), "Yugoslavia"),  # one federal state with Montenegro, 1992-2003
                       ("Montenegro", lambda y: y in (1994, 2000), "Yugoslavia"),
                       ("Picts", lambda y: y == 900, "Scotland"), ("Scots", lambda y: y == 900, "Scotland"),  # one kingdom since the 840s
                       ("Bulgar Khanate", lambda y: y == 1400, "Ottoman Empire"),  # Tarnovo fell in 1393, Vidin in 1396
                       ("Georgia", lambda y: y in (1279, 1300), "Imereti"),  # the west, out of the Mongols' reach since 1259
                       ("Abdelouadides", lambda y: y == 1279, "Merinides"),  # the Rif and the upper Moulouya
                       ("Lombardy", lambda y: y in (1650, 1700), "Mantua"),  # the Gonzagas, until 1708
                       ("Lombardy", lambda y: y == 1715, "Milan"),  # Mantua, Austrian
                       ("Lombardy", lambda y: y == 1783, "Venice"),  # Bergamo and Brescia
                       ("Netherlands", lambda y: y == 1783, "Dutch Republic")):
    RENAMES.setdefault(old, []).insert(0, (test, new))
subject(800, "Mercia", ["Kent", "Essex", "East Anglia"])
for y in (1279, 1300):
    subject(y, "Ilkhanate", ["Georgia"])
    subject(y, "", ["Imereti"])
subject(1279, "Hungary", ["Bosnia"])
subject(1400, "Hungary", ["Ragusa"])
subject(1400, "Timurid Empire", ["Shirvan"])
subject(1400, "Milan", ["Siena"])  # Gian Galeazzo Visconti, 1399-1404
subject(1500, "France", ["Milan"])  # 1499-1512
for y in (1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800):
    subject(y, "Ottoman Empire", ["Ragusa"])  # a republic that paid the sultan tribute
subject(1800, "France", ["Ligurian Republic", "Subalpine Republic"])
subject(1800, "", ["Kingdom of Sardinia"])  # the king kept only the island
for y in (1900, 1914):
    subject(y, "Denmark", ["Iceland"])

REASSIGN += [
    (900, "Kingdom of Italy (medieval)", "Papal States", 800), (1000, "Holy Roman Empire", "Papal States", 1100),
    *[(y, old, "Parma", 1650) for y in (1600,) for old in ("Milan", "Florence")],
    (1783, "Kingdom of Sardinia", "Genoa", 1700),
    (1783, "Bavaria", "Holy Roman Empire", 1800),  # the many small states of Franconia and Swabia
]
CUT += [((1000,), "Papal States", [(11.8, 44.5), (11.9, 43.6), (12.35, 42.95), (12.55, 42.55), (12.8, 42.2), (13.2, 42.05), (13.4, 41.9), (14.4, 42.3), (14.4, 44.5)], "Holy Roman Empire")]

# Antiquity: no Urnfield people in Britain by 700 BC; Italy south of the Po had Etruscans, Italic peoples and the first Greek colonies
BRITISH_ISLES = [(-11.0, 51.0), (-7.0, 49.0), (0.0, 50.4), (1.35, 50.9), (2.5, 52.5), (0.0, 61.5), (-9.0, 61.5)]
BITHYNIA = [(29.09, 41.4), (29.04, 41.1), (28.99, 40.95), (29.1, 40.7), (29.1, 40.5), (29.7, 40.2), (30.6, 40.2), (31.4, 40.4), (31.9, 40.8), (31.7, 41.5)]
NORTH_PHRYGIA = [(27.5, 40.75), (28.7, 40.75), (29.1, 40.5), (29.7, 40.2), (30.6, 40.2), (31.4, 40.4), (31.9, 40.8), (33.0, 40.7), (33.8, 40.3), (34.2, 39.6), (34.4, 38.9), (31.0, 39.0), (27.5, 39.8)]
ASSIGN += [
    ((-700,), BRITISH_ISLES, "Atlantic Bronze Age cultures", []),
    ((-700,), [(9.6, 44.2), (10.5, 44.35), (11.5, 44.05), (12.2, 43.6), (12.45, 42.9), (12.45, 42.2), (12.45, 41.9), (12.0, 41.5), (9.6, 43.0)], "Etrurians", []),
    ((-700,), [(11.5, 44.05), (12.8, 44.1), (15.0, 43.0), (19.0, 40.5), (18.5, 38.5), (15.65, 38.3), (15.4, 38.7), (12.0, 41.5), (12.45, 41.9), (12.45, 42.9), (12.2, 43.6)], "Italic peoples", []),
    # Cumae, Taras, the towns from Sybaris to Rhegion, and those of eastern Sicily
    ((-700,), [(13.9, 40.75), (14.0, 41.0), (14.35, 40.95), (14.45, 40.75), (14.2, 40.65)], "Greek city-states", []),
    ((-700,), [(16.6, 40.55), (17.0, 40.7), (17.45, 40.62), (17.5, 40.2), (16.9, 40.2)], "Greek city-states", []),
    ((-700,), [(16.6, 39.9), (16.3, 39.85), (16.3, 39.5), (16.75, 39.3), (16.8, 38.95), (16.5, 38.7), (16.25, 38.4), (15.95, 38.4), (15.55, 38.35), (15.6, 37.7), (17.6, 38.6), (17.6, 39.8)], "Greek city-states", []),
    ((-700,), [(15.7, 38.3), (15.3, 38.15), (15.05, 37.85), (14.85, 37.5), (14.85, 37.1), (15.0, 36.6), (15.6, 36.5)], "Greek city-states", []),
    ((-323, -300), BITHYNIA, "Bithynia", []),
    ((-323,), NORTH_PHRYGIA, "Empire of Alexander", []), ((-300,), NORTH_PHRYGIA, "Kingdom of Lysimachus", []),  # his after Ipsus, 301 BC
]

# England before it was one kingdom
NORTH_OF_THE_HUMBER = [(0.5, 53.45), (-0.3, 53.65), (-0.9, 53.68), (-1.3, 53.48), (-1.65, 53.33), (-2.3, 53.4), (-3.4, 53.35)]
SUSSEX = [(-0.95, 50.5), (-0.95, 51.0), (-0.6, 51.12), (0.05, 51.14), (0.4, 51.05), (0.75, 50.9), (0.7, 50.5)]
KENT = [(0.02, 51.49), (0.0, 51.3), (0.05, 51.14), (0.4, 51.05), (0.75, 50.9), (1.7, 50.8), (1.7, 51.5), (0.6, 51.49)]
SURREY = [(-0.95, 51.0), (-0.75, 51.3), (-0.6, 51.45), (-0.3, 51.42), (-0.15, 51.48), (0.02, 51.49), (0.0, 51.3), (0.05, 51.14), (-0.6, 51.12)]
MIDDLESEX = [(-0.6, 51.45), (-0.55, 51.65), (-0.35, 51.95), (0.02, 52.08), (0.02, 51.49), (-0.15, 51.48), (-0.3, 51.42)]
ESSEX = [*MIDDLESEX[:4], (0.4, 52.07), (0.75, 51.98), (1.4, 51.93), (1.4, 51.5), (0.6, 51.49), (0.02, 51.49), (-0.15, 51.48), (-0.3, 51.42)]
EAST_ANGLIA = [(0.15, 53.1), (0.05, 52.6), (0.1, 52.25), (0.4, 52.07), (0.75, 51.98), (1.4, 51.93), (2.2, 52.2), (2.2, 53.1)]
WESSEX = [(-1.0, 50.2), (-0.95, 51.0), (-0.75, 51.3), (-0.6, 51.5), (-0.95, 51.6), (-1.25, 51.75), (-1.7, 51.68), (-2.3, 51.55), (-2.75, 51.55), (-3.1, 51.3), (-4.3, 51.3), (-4.55, 50.95), (-4.35, 50.7), (-4.2, 50.35), (-4.1, 49.9)]
CORNWALL = [(-4.55, 50.95), (-4.35, 50.7), (-4.2, 50.35), (-4.1, 49.8), (-6.5, 49.5), (-6.5, 50.6)]
# the line of Alfred and Guthrum's treaty and Watling Street, then the Peak and the Mersey
DANELAW_LINE = [(0.02, 51.51), (-0.02, 51.75), (-0.3, 51.88), (-0.45, 52.1), (-0.75, 52.03), (-1.15, 52.35), (-1.55, 52.6), (-1.7, 52.85), (-1.85, 53.2), (-2.3, 53.4), (-3.3, 53.38)]
for y, name in ((600, "Cantia"), (700, "Cantia"), (800, "Kent")):
    ASSIGN.append(((y,), KENT, name, []))
ASSIGN += [
    ((600, 700, 800), [(-0.95, 51.4), (-0.95, 52.15), (-0.3, 52.15), (-0.35, 51.95), (-0.55, 51.65), (-0.6, 51.4)], "Mercia", []),  # the Chilterns
    ((600, 700, 800), EAST_ANGLIA, "East Anglia", []), ((600, 700, 800), ESSEX, "Essex", []), ((600, 700), SUSSEX, "Sussex", []), ((800,), SUSSEX, "Mercia", []),
    ((900,), [(-3.1, 51.35), (-3.1, 51.7), (-2.5, 51.7), (-2.5, 51.35)], "Wessex", ["Welsh"]),  # a scrap by the Severn
    ((700, 800), MIDDLESEX, "Mercia", []), ((600,), SURREY, "Wessex", []), ((700,), SURREY, "Wessex", []), ((800,), SURREY, "Mercia", []),  # London, Mercian from about 670
    ((600,), [*NORTH_OF_THE_HUMBER, (-4.0, 54.0), (-3.6, 55.2), (-2.4, 55.4), (-2.2, 55.9), (-1.5, 56.0), (0.8, 54.3)], "Northumbria", ["Celtic kingdoms"]),
    ((600,), [(-3.5, 53.3), (-2.3, 53.4), (-1.65, 53.33), (-1.3, 53.48), (-1.25, 53.9), (-1.6, 54.3), (-1.95, 54.6), (-3.8, 54.3)], "Celtic kingdoms", []),  # Elmet and the north-west, still British
    ((600,), [(-1.0, 50.2), (-0.95, 51.0), (-0.75, 51.3), (-0.6, 51.5), (-0.95, 51.75), (-1.25, 51.95), (-1.9, 51.9), (-2.5, 51.75), (-2.65, 51.55), (-2.35, 51.25), (-2.2, 50.95), (-1.95, 50.75), (-1.9, 50.2)], "Wessex", []),
    ((600,), [(-2.65, 51.55), (-2.35, 51.25), (-2.2, 50.95), (-1.95, 50.75), (-1.9, 50.2), (-6.5, 49.3), (-5.2, 51.2), (-3.2, 51.45)], "Dumnonia", []),
    ((700,), [*NORTH_OF_THE_HUMBER, (-3.9, 54.3), (-3.9, 54.9), (-3.6, 55.35), (-3.4, 55.75), (-3.6, 56.02), (-3.1, 56.03), (-1.5, 56.2), (0.8, 54.3)], "Northumbria", []),
    ((800,), [*NORTH_OF_THE_HUMBER, (-3.7, 54.3), (-4.1, 54.6), (-5.3, 54.55), (-5.3, 54.95), (-4.4, 55.15), (-3.6, 55.35), (-3.4, 55.75), (-3.6, 56.02), (-3.1, 56.03), (-1.5, 56.2), (0.8, 54.3)], "Northumbria", []),
    ((700, 800), WESSEX, "Wessex", []), ((800,), CORNWALL, "Celtic kingdoms", []),
    ((900,), [*DANELAW_LINE, (-3.3, 53.2), (-3.0, 53.05), (-3.05, 52.6), (-3.05, 52.2), (-3.2, 51.9), (-2.8, 51.5), (-3.1, 51.4), (-4.6, 51.4), (-6.5, 50.7), (-6.5, 49.3), (0.0, 50.2), (1.7, 50.8), (1.7, 51.5), (0.6, 51.49)], "Wessex", ["Welsh"]),
    ((900,), [*DANELAW_LINE, (-3.3, 54.1), (-2.6, 54.25), (-2.0, 54.5), (-1.0, 54.65), (0.5, 54.8), (2.5, 53.2), (2.2, 51.8), (0.6, 51.49)], "Danelaw", []),
    ((900,), [(-1.0, 54.65), (-2.0, 54.5), (-2.4, 54.8), (-2.5, 55.3), (-3.0, 55.6), (-3.3, 56.04), (-2.0, 56.2), (0.0, 55.0)], "Northumbria", []),  # Bamburgh, still English
]

# the lands beyond the Rhine under the Merovingians, and the north
SAXONY = [(7.2, 53.8), (7.2, 51.75), (8.0, 51.6), (8.6, 51.45), (9.4, 51.4), (10.2, 51.6), (11.0, 51.65), (11.6, 51.8), (11.9, 52.05), (11.7, 52.5), (11.0, 53.0), (10.6, 53.3), (10.6, 53.9), (10.2, 54.35), (8.5, 54.4), (8.2, 53.9)]
THURINGIA_BAVARIA = [(7.6, 51.75), (8.0, 51.6), (8.6, 51.45), (9.4, 51.4), (10.2, 51.6), (11.0, 51.65), (11.6, 51.8), (11.95, 51.2), (11.7, 50.7), (11.5, 50.3), (12.1, 50.1), (12.5, 49.6), (13.3, 49.0),
                     (13.9, 48.7), (14.5, 48.3), (14.6, 47.6), (13.6, 47.3), (12.9, 47.0), (12.2, 47.0), (11.0, 47.3), (10.5, 48.0), (8.5, 49.8), (7.0, 51.0)]
ASSIGN += [
    ((600, 700), SAXONY, "Saxons", ["Frisians"]), ((600, 700), THURINGIA_BAVARIA, "Frankish Kingdom", ["Czechs", "Lombard principalities"]),
    ((600, 700), [(2.3, 50.95), (2.4, 51.4), (3.3, 51.7), (4.0, 52.0), (6.2, 51.6), (6.2, 50.9)], "Frankish Kingdom", ["Frisians", "Neustria"]),
    ((700,), [(4.0, 57.5), (8.0, 57.7), (11.0, 58.85), (11.5, 59.6), (12.2, 60.6), (12.4, 61.5), (12.2, 62.5), (12.2, 63.3), (10.6, 64.4), (4.0, 64.0)], "Norsemen", []),
    ((700,), [(11.0, 58.85), (11.5, 59.6), (12.2, 60.6), (13.6, 60.4), (13.6, 59.2), (14.5, 58.9), (14.4, 58.0), (13.5, 57.3), (12.6, 57.0), (11.4, 57.4)], "Swedes", []),
    ((700,), [(11.0, 58.85), (11.6, 59.1), (13.3, 59.1), (14.3, 58.9), (14.3, 58.0), (13.5, 57.3), (12.6, 57.0), (11.4, 57.4)], "West Getaes", []),
    ((700,), [(8.0, 54.35), (10.2, 54.35), (10.3, 55.0), (8.0, 55.0)], None, []),
    ((800, 900, 1000), [(22.5, 54.3), (23.4, 54.0), (24.6, 53.95), (25.9, 54.25), (26.6, 55.2), (26.4, 56.1), (25.0, 56.4), (22.0, 56.4)], "Baltic tribes", []),
]

# 900: the middle kingdom had fallen apart. Lotharingia went with the East, Dijon with the West; two kingdoms between the
# Jura, the Alps and the sea, and that of Italy
EAST_OF_SCHELDT_AND_MEUSE = [(3.3, 51.6), (3.8, 51.3), (4.3, 51.15), (3.72, 51.03), (3.6, 50.85), (3.38, 50.55), (3.0, 50.2), (3.3, 49.95), (4.0, 49.95), (4.6, 49.85), (4.85, 49.6), (5.0, 49.2), (5.15, 48.85), (5.3, 48.45), (5.6, 48.1), (5.85, 47.95)]
WEST_OF_SAONE_AND_RHONE = [(5.85, 47.95), (5.7, 47.65), (5.5, 47.35), (5.3, 47.1), (5.2, 46.75), (4.95, 46.45), (4.75, 46.15), (4.4, 45.95), (4.1, 45.5), (4.3, 44.9), (4.1, 44.4), (4.3, 43.9), (4.5, 43.2)]
JURA_TO_ALPS = [(5.2, 46.75), (5.5, 46.45), (5.75, 46.25), (5.9, 45.9), (6.3, 45.75), (6.8, 45.65), (7.1, 45.45)]
ASSIGN += [
    ((900,), [*EAST_OF_SCHELDT_AND_MEUSE, *WEST_OF_SAONE_AND_RHONE, (3.8, 43.2), (3.6, 47.0), (3.3, 49.0), (2.9, 51.6)], "West Francia", []),
    ((900,), [*EAST_OF_SCHELDT_AND_MEUSE, (7.0, 47.75), (7.4, 47.5), (7.75, 47.35), (8.6, 47.4), (8.6, 54.0), (3.3, 54.0)], "East Francia", []),
    ((900,), [*WEST_OF_SAONE_AND_RHONE[:5], *JURA_TO_ALPS[1:], (7.6, 45.6), (7.9, 45.95), (8.3, 46.3), (8.4, 46.6), (8.2, 46.9), (7.95, 47.1), (7.75, 47.35), (7.4, 47.5), (7.0, 47.75)], "Upper Burgundy", []),
    ((900,), [*WEST_OF_SAONE_AND_RHONE[4:], (4.5, 42.8), (6.3, 42.7), (7.55, 43.5), (7.55, 44.1), (7.0, 44.3), (7.0, 44.65), (6.75, 44.95), (7.0, 45.2), *JURA_TO_ALPS[::-1][:-1]], "Provence", []),
    ((900,), rect(11.6, 41.9, 12.1, 42.2), "Papal States", []), ((800, 900), [(12.3, 42.2), (12.9, 42.15), (13.3, 41.95), (13.6, 41.7), (13.6, 41.3), (13.2, 41.0), (12.2, 41.5)], "Papal States", []),
    ((900,), EAST_BRITTANY, "Britany", []),  # with Rennes and Nantes since 851
    ((900, 1000), [(12.25, 44.95), (12.1, 45.25), (12.1, 45.5), (12.5, 45.7), (13.35, 45.78), (13.4, 45.6), (12.8, 45.3), (12.65, 44.9)], "Venice", []),
    ((900,), [(-10.0, 40.1), (-8.3, 40.05), (-7.5, 40.7), (-6.9, 41.1), (-5.8, 41.45), (-5.0, 41.5), (-4.2, 41.85), (-3.6, 42.25), (-2.95, 42.5), (-2.6, 42.75), (-2.3, 43.6), (-10.0, 44.2)], "Asturias", []),  # to the Mondego and the Duero
    ((900,), [(-2.35, 43.4), (-2.45, 42.75), (-2.2, 42.5), (-1.7, 42.4), (-1.2, 42.55), (-0.9, 42.9), (-1.4, 43.15), (-1.7, 43.4)], "Navarre", []),
]

# the high Middle Ages
RUS_BORDER = [(22.5, 49.4), (22.6, 49.9), (22.95, 50.6), (23.4, 51.2), (23.2, 52.3), (23.0, 53.0), (23.3, 53.8), (24.0, 53.95), (26.5, 54.0), (26.5, 49.0)]
JAMTLAND = [(12.05, 62.2), (12.8, 61.8), (14.3, 61.9), (14.9, 62.3), (15.7, 62.7), (16.5, 63.4), (16.0, 63.9), (15.4, 64.5), (14.4, 64.8), (13.9, 64.55), (14.1, 64.1), (13.2, 64.1), (12.7, 63.95), (12.1, 63.5), (12.0, 63.2), (12.25, 62.9)]
VERDUN = [(5.05, 49.6), (5.05, 49.2), (5.25, 48.85), (5.45, 48.5), (5.6, 48.1), (5.9, 47.98), (6.4, 48.1), (6.4, 49.45), (5.6, 49.65)]
PRESSBURG = [(17.0, 47.6), (16.98, 48.3), (17.1, 48.8), (17.6, 48.95), (18.5, 49.4), (19.5, 49.4), (19.5, 47.6)]
ASSIGN += [
    ((1000,), RUS_BORDER, "Kyivan Rus", ["Baltic tribes", "Magyars"]), ((1100,), RUS_BORDER, "Kievan Rus", ["Baltic tribes", "Hungary", "Principality of Polotsk"]),
    ((1187,), RUS_BORDER, "Other Rus Principalities", ["Baltic tribes", "Hungary"]), ((1200,), RUS_BORDER, "Principality of Galicia-Volhynia", ["Baltic tribes", "Hungary", "Other Rus Principalities"]),
    ((1200,), [(23.0, 53.0), (23.3, 53.8), (24.0, 53.95), (26.5, 54.0), (26.5, 53.0)], "Other Rus Principalities", ["Baltic tribes"]),  # Grodno
    ((1279,), [(21.3, 50.2), (22.2, 50.35), (22.9, 50.7), (23.1, 51.3), (22.7, 51.9), (22.6, 52.5), (21.3, 52.6)], "Poland", []),  # Lublin
    ((1000, 1100, 1187, 1200, 1279, 1300, 1400, 1492, 1500, 1530), VERDUN, "Holy Roman Empire", []),
    ((1187, 1200, 1279, 1300), JAMTLAND, "Norway", []), ((1492, 1530, 1600), JAMTLAND, "Denmark-Norway", []),  # Swedish from 1645
    ((1000, 1100), [(44.2, 41.2), (44.4, 41.9), (45.3, 41.8), (45.6, 41.2)], "Emirate of Tiflis", []),
    # Romagna, papal from 1278
    ((1279, 1300, 1400), [(11.0, 44.2), (11.0, 44.65), (11.5, 44.72), (12.0, 44.62), (12.6, 44.65), (12.9, 43.9), (12.4, 43.75), (11.9, 43.95), (11.4, 44.1)], "Papal States", []),
    ((1279, 1300), PRESSBURG, "Hungary", []), ((1400,), PRESSBURG, "Kingdom of Hungary", []), ((1492, 1500), PRESSBURG, "Imperial Hungary", []),
    # Silesia, still under Polish dukes, and Toruń and Chełmno under the Teutonic Order
    ((1300,), [(15.0, 51.3), (15.5, 51.95), (16.5, 52.0), (18.0, 51.5), (18.9, 51.2), (19.4, 50.3), (19.0, 49.75), (18.6, 49.5), (17.8, 49.95), (17.4, 50.25), (16.9, 50.35), (16.2, 50.65), (15.6, 50.75)], "Poland", []),
    ((1279, 1300, 1400), [(18.25, 53.05), (18.6, 52.96), (19.0, 52.95), (19.5, 53.1), (19.7, 53.4), (19.5, 53.75), (18.8, 53.75), (18.7, 53.4)], "Teutonic Knights", []),
    # Gdańsk and Pomerelia (1308-1466), Samogitia (1398-1409), Gotland (1398-1408)
    ((1400,), [(17.3, 54.95), (17.4, 54.3), (17.2, 53.9), (17.1, 53.5), (17.7, 53.4), (18.25, 53.05), (18.8, 53.3), (19.0, 54.5), (18.9, 55.0)], "Teutonic Knights", []),
    ((1400,), [(20.9, 55.2), (22.2, 55.05), (23.4, 55.0), (23.9, 55.3), (23.8, 55.9), (23.0, 56.4), (20.9, 56.4)], "Teutonic Knights", []),
    ((1400,), rect(17.9, 56.8, 19.5, 58.1), "Teutonic Knights", []),
    # the Balkans: a Bosnian ban under Hungary, Serbia with Kosovo, Hungary with Belgrade
    ((1279, 1300), [(16.75, 44.75), (17.0, 44.2), (17.35, 43.8), (17.9, 43.6), (18.5, 43.5), (19.0, 43.55), (19.35, 43.9), (19.15, 44.4), (19.1, 44.85), (18.0, 45.1), (17.0, 45.1)], "Bosnia", []),
    ((1279,), [(19.4, 42.5), (20.3, 43.3), (21.2, 43.15), (21.6, 42.7), (21.4, 42.3), (21.0, 42.1), (20.5, 41.9), (19.6, 41.9)], "Serbia", []),
    ((1300,), [(19.4, 42.5), (20.3, 43.3), (21.2, 43.15), (22.3, 42.8), (22.7, 42.3), (22.5, 41.6), (21.5, 41.4), (20.6, 41.6), (19.6, 41.8)], "Serbia", []),
    ((1279,), [(18.9, 45.2), (19.1, 44.4), (20.2, 44.3), (20.9, 44.35), (21.5, 44.4), (22.4, 44.45), (22.4, 44.8), (21.4, 45.1), (20.5, 45.2)], "Hungary", ["Bulgar Khanate"]),
]
for y, name in ((1400, "Kingdom of Hungary"), (1492, "Imperial Hungary"), (1500, "Imperial Hungary")):
    ASSIGN.append(((y,), [(19.7, 45.1), (19.8, 44.7), (20.3, 44.6), (20.75, 44.62), (20.95, 44.8), (20.8, 45.1)], name, []))  # Belgrade, until 1521
RAGUSA = [(16.95, 43.05), (17.5, 42.98), (17.95, 42.88), (18.35, 42.72), (18.6, 42.55), (18.5, 42.3), (17.9, 42.4), (16.9, 42.68)]
ASSIGN.append(((1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800), RAGUSA, "Ragusa", []))

# Asia Minor and the Caucasus under the Mongols and after
SANGARIUS_TO_CARIA = [(31.3, 40.8), (30.4, 40.45), (29.8, 40.0), (29.1, 39.3), (28.9, 38.6), (28.75, 38.0), (28.2, 37.6), (27.2, 37.3), (27.25, 36.64), (28.3, 36.56), (28.9, 36.5), (29.1, 36.0)]
PAPHLAGONIA = [(31.0, 41.0), (31.0, 41.7), (33.3, 42.3), (33.6, 41.85), (32.3, 41.25), (31.4, 40.85)]
SHIRVAN = [(47.0, 40.75), (47.0, 41.3), (46.8, 41.9), (47.8, 42.2), (48.6, 42.2), (51.0, 41.5), (51.0, 39.3), (48.9, 39.6), (48.3, 40.05)]
WEST_CILICIA = [(34.3, 36.2), (34.4, 37.1), (35.0, 37.5), (35.8, 37.7), (36.9, 37.5), (36.9, 36.95), (36.1, 36.4), (35.6, 36.2)]
ASSIGN += [
    ((1279,), [*SANGARIUS_TO_CARIA, (31.0, 36.0), (32.0, 38.0), (35.0, 41.2), (33.6, 41.85), (32.3, 41.25)], "Seljuk Caliphate", ["Armenian Kingdom of Cilicia"]),
    ((1300,), [(31.3, 40.8), (30.4, 40.45), (29.8, 40.1), (28.9, 39.75), (28.0, 39.5), (27.5, 39.15), (27.7, 38.65), (27.65, 38.1), (27.5, 37.8), (27.0, 37.5), (27.25, 36.64), (28.3, 36.56), (28.9, 36.5), (29.1, 36.0), (30.7, 36.0), (30.9, 37.8), (30.9, 39.4)], "Turkish beyliks", []),
    ((1300,), [(31.3, 40.8), (30.9, 39.4), (32.0, 39.5), (35.0, 41.2), (33.6, 41.85), (32.3, 41.25)], "Seljuk Caliphate", []),
    ((1279, 1300), PAPHLAGONIA, "Byzantine Empire", []), ((1279, 1300), [(34.3, 41.5), (34.3, 42.3), (36.3, 42.2), (36.2, 41.4), (35.4, 41.3)], "Seljuk Caliphate", []),  # Sinope
    ((1279, 1300, 1400, 1492, 1500, 1530), KARTLI, "Georgia", []), ((1400, 1492, 1500), SHIRVAN, "Shirvan", []),
    ((1492, 1500), WEST_CILICIA, "Mamluke Sultanate", []),  # the Ramadanids of Adana
    ((1530,), [(42.2, 38.0), (42.5, 38.75), (43.0, 39.3), (44.0, 39.5), (45.0, 39.5), (45.0, 37.3), (43.2, 37.5)], "Safavid Empire", []),  # Van, until 1548
]

# North Africa: Tlemcen and Tunis
TLEMCEN = [(-2.2, 35.4), (-2.0, 34.0), (-2.0, 32.0), (1.8, 32.3), (2.2, 34.5), (2.2, 37.2), (-1.0, 36.6)]
CONSTANTINE = [(4.6, 37.5), (4.4, 36.0), (4.6, 34.5), (5.5, 32.3), (9.0, 32.3), (9.0, 37.5)]
TRIPOLITANIA = [(9.3, 33.2), (9.5, 31.0), (10.5, 28.5), (17.0, 28.5), (19.0, 30.2), (17.5, 31.6), (15.3, 32.8), (12.5, 33.6), (11.3, 33.4)]
ORAN = [(-1.1, 35.95), (-1.0, 35.55), (-0.45, 35.5), (-0.2, 35.75), (-0.3, 36.1)]
ASSIGN += [
    ((1279, 1400), TLEMCEN, "Zayyanid Caliphate", []), ((1300,), TLEMCEN, "Morocco", []),  # Marinid troops as far as Algiers
    ((1300,), [(-1.75, 34.65), (-1.8, 35.05), (-1.2, 35.15), (-0.95, 34.9), (-1.1, 34.6)], "Zayyanid Caliphate", []),  # Tlemcen, under siege 1299-1307
    ((1492, 1500), CONSTANTINE, "Hafsid Caliphate", []), ((1492, 1500, 1530), TRIPOLITANIA, "Hafsid Caliphate", []),
    ((1530, 1600, 1650, 1700, 1783), ORAN, "Spain", []),  # 1509-1708 and 1732-1792
    ((1530,), [(12.8, 33.2), (12.75, 32.7), (13.6, 32.6), (13.7, 33.2)], "Spain", []),  # Tripoli, handed to the Knights that year
]

# the kingdoms of Iberia: Murcia was Castilian but for 1296-1304
MURCIA = [(-2.4, 38.3), (-1.4, 38.75), (-1.0, 38.35), (-0.95, 38.05), (-0.75, 37.8), (-0.6, 37.3), (-1.7, 36.8), (-2.2, 36.8), (-2.2, 37.5)]
ASSIGN += [((1279,), [(-2.4, 38.3), (-1.4, 38.75), (-0.6, 38.65), (0.4, 38.8), (0.0, 38.2), (-0.6, 37.3), (-1.7, 36.8), (-2.2, 36.8), (-2.2, 37.5)], "Castile", []),
           ((1400,), MURCIA, "Castile", []), ((1492, 1500), MURCIA, "Castille", [])]
# Gascony: Poitou had been French since 1224, and by 1400 the English held little beyond Bordeaux and Bayonne
AQUITAINE = [(-2.0, 43.35), (-1.35, 43.15), (-0.4, 43.0), (1.0, 43.3), (2.2, 46.0), (2.2, 47.0), (-3.0, 47.0), (-3.0, 44.0)]
ASSIGN += [
    ((1279, 1300, 1400), AQUITAINE, "France", ["Navarre", "Aragón", "Castile"]),
    ((1279, 1300), [(-2.2, 43.6), (-2.0, 43.0), (-1.3, 43.0), (-0.4, 42.95), (0.1, 43.5), (0.5, 43.9), (1.0, 44.2), (1.05, 44.7), (0.6, 45.1), (0.1, 45.55), (-0.6, 45.75), (-1.4, 45.8), (-3.0, 45.5)], "English territory", ["Navarre", "Aragón", "Castile"]),
    ((1400,), [(-2.2, 43.6), (-2.0, 43.0), (-1.3, 43.0), (-0.75, 43.5), (-0.4, 43.9), (-0.2, 44.35), (0.15, 44.65), (0.0, 45.05), (-0.45, 45.2), (-0.75, 45.35), (-1.6, 45.6), (-3.0, 45.3)], "English territory", ["Navarre", "Aragón", "Castile"]),
]

# Italy from the communes to Napoleon
SIENA = [(10.95, 43.2), (11.1, 43.42), (11.5, 43.4), (11.75, 43.1), (11.95, 42.85), (11.65, 42.6), (11.5, 42.3), (11.0, 42.2), (10.5, 42.7), (10.75, 42.95)]
PISA = [(10.0, 43.75), (10.35, 43.78), (10.65, 43.7), (10.8, 43.45), (10.95, 43.2), (10.75, 42.95), (10.4, 42.9), (10.0, 43.4)]
LUCCA = [(10.1, 43.85), (10.2, 44.0), (10.4, 44.12), (10.65, 44.05), (10.72, 43.88), (10.6, 43.76), (10.35, 43.78), (10.0, 43.75)]
MANTUA = [(10.35, 45.15), (10.5, 45.4), (10.75, 45.42), (10.95, 45.28), (11.35, 45.05), (11.25, 44.92), (10.9, 44.98), (10.5, 44.95)]
MODENA = [(10.3, 44.25), (10.45, 44.6), (10.5, 44.95), (10.9, 44.98), (11.2, 44.92), (11.1, 44.6), (11.05, 44.4), (10.95, 44.15), (10.6, 44.1), (10.4, 44.12), (10.2, 44.0), (9.95, 44.0), (9.8, 44.3), (9.85, 44.5), (10.2, 44.35)]
FERRARA = [(10.95, 44.15), (11.05, 44.4), (11.1, 44.6), (11.4, 44.72), (11.75, 44.65), (12.2, 44.6), (12.6, 44.6), (12.6, 44.95), (12.2, 45.12), (11.35, 45.15), (11.2, 44.92), (10.9, 44.98)]
PARMA = [(9.25, 44.75), (9.3, 45.1), (9.9, 45.14), (10.5, 44.97), (10.47, 44.6), (10.3, 44.25), (9.8, 44.42), (9.5, 44.5)]
NICE = [(7.2, 43.6), (7.15, 43.9), (6.9, 44.05), (6.85, 44.35), (7.05, 44.5), (7.7, 44.15), (7.6, 43.85), (7.55, 43.6)]
SAVOY = [(5.5, 45.6), (5.8, 46.15), (6.2, 46.27), (6.4, 46.45), (6.82, 46.45), (6.85, 46.1), (7.05, 45.9), (6.95, 45.5), (7.15, 45.25), (6.6, 45.08), (6.2, 45.15), (5.8, 45.4)]
NOVARA = [(8.2, 45.1), (8.1, 45.5), (8.15, 46.0), (8.3, 46.5), (8.6, 46.15), (8.55, 45.95), (8.65, 45.7), (8.85, 45.42), (9.0, 45.22), (9.25, 45.1), (9.25, 44.75), (9.0, 44.68), (8.5, 44.85)]
LIGURIA = [(7.6, 43.6), (7.6, 43.9), (7.8, 44.1), (8.1, 44.35), (8.5, 44.6), (9.0, 44.65), (9.4, 44.6), (9.7, 44.4), (10.05, 44.15), (10.05, 43.9), (9.0, 43.5)]
PIEDMONT = [(6.5, 45.05), (6.6, 45.08), (7.15, 45.25), (6.95, 45.5), (7.05, 45.95), (7.9, 46.0), (8.2, 46.5), (8.6, 46.15), (8.55, 45.95), (8.65, 45.7), (8.85, 45.42), (9.0, 45.22), (9.4, 45.1), (9.3, 44.65), (9.0, 44.65), (8.5, 44.6),
            (8.1, 44.35), (7.8, 44.1), (7.55, 44.1), (6.8, 44.2)]
TRIESTE = [(13.55, 45.83), (13.6, 45.62), (13.8, 45.55), (14.0, 45.42), (14.4, 45.38), (14.4, 45.9), (13.6, 46.0)]
ASSIGN += [
    ((1400, 1492, 1500, 1530, 1600), LUCCA, "Lucca", []), ((1400, 1492, 1500, 1530), SIENA, "Siena", []), ((1400,), PISA, "Milan", []),  # Visconti, 1399-1402
    ((1400, 1492, 1500, 1530, 1600), MANTUA, "Mantua", []), ((1492, 1500, 1530), MODENA, "Ferrara and Modena", []), ((1400, 1492, 1500, 1530), FERRARA, "Ferrara and Modena", ["Venice", "Mantua"]),
    ((1400,), [(10.8, 44.15), (10.75, 44.6), (10.85, 44.98), (11.2, 44.92), (11.1, 44.6), (11.05, 44.4), (10.95, 44.15)], "Ferrara and Modena", []), ((1600, 1650, 1700, 1715), MODENA, "Modena", []),
    ((1400,), [(12.0, 43.95), (12.7, 43.9), (12.35, 43.3), (12.2, 43.3), (12.1, 43.45), (12.08, 43.7)], "Papal States", []),  # Urbino, Gubbio
    ((1400,), [(9.7, 44.5), (10.2, 44.5), (10.4, 44.2), (10.0, 44.25), (9.95, 44.32)], "Milan", []),
    ((1400,), [(10.3, 44.25), (10.3, 44.98), (10.85, 44.98), (10.75, 44.6), (10.8, 44.15), (10.6, 44.1), (10.4, 44.12), (10.2, 44.0), (9.95, 44.0), (9.85, 44.3)], "Milan", []),  # Reggio, until 1409
    ((1400, 1492, 1500), PARMA, "Milan", []), ((1400, 1492, 1500, 1530, 1600), [(10.15, 44.95), (10.15, 45.45), (10.5, 45.42), (10.35, 45.15), (10.5, 44.95)], "Milan", []),
    ((1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815), [(11.45, 42.3), (11.65, 42.6), (11.9, 42.8), (12.25, 42.8), (12.25, 42.0), (11.5, 41.9)], "Papal States", []),  # Tuscia
    ((1530,), PARMA, "Papal States", []), ((1600, 1650, 1700, 1715, 1783, 1800, 1815), PARMA, "Parma", []),
    *[(ys, NICE, name, []) for ys, name in (((1400, 1492, 1500, 1530, 1600), "Savoy"), ((1650, 1700, 1715), "Sardinia-Piedmont"), ((1783, 1815), "Kingdom of Sardinia"))],
    ((1783, 1815), NOVARA, "Kingdom of Sardinia", []),
    ((1800,), PIEDMONT, "Subalpine Republic", []), ((1783,), LIGURIA, "Genoa", []), ((1800,), LIGURIA, "Ligurian Republic", []), ((1800,), SAVOY, "France", []), ((1800,), [(7.2, 43.6), (6.7, 43.7), (6.7, 44.45), *NICE[4:]], "France", []),
    ((1400, 1492, 1500, 1530, 1600, 1650, 1700), TRIESTE, "Holy Roman Empire", []), ((1715,), TRIESTE, "Austrian Empire", []),  # Habsburg from 1382
    *[(ys, ABRUZZO, name, []) for ys, name in (((1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1812), "Naples"), ((1783, 1800, 1815), "Kingdom of the Two Sicilies"))],
]

# France and the Low Countries: Calais, and the conquests of Henry II, Richelieu and Louis XIV
CALAIS = [(1.5, 50.8), (1.5, 51.1), (2.1, 51.1), (2.1, 50.85), (1.85, 50.78)]
THREE_BISHOPRICS = [(5.0, 49.5), (5.45, 49.48), (5.7, 49.38), (6.1, 49.3), (6.5, 49.2), (6.5, 48.95), (6.05, 48.85), (5.98, 48.5), (5.6, 48.45), (5.2, 48.8)]
LORRAINE = [(5.5, 48.1), (5.65, 48.42), (5.98, 48.5), (6.05, 48.85), (6.5, 48.95), (6.5, 49.2), (6.45, 49.45), (7.2, 49.15), (7.35, 48.95), (7.15, 48.55), (7.0, 48.3), (6.88, 47.88), (6.2, 47.95)]
SUNDGAU = [(6.88, 47.85), (7.0, 48.2), (7.35, 48.27), (7.62, 48.15), (7.6, 47.95), (7.57, 47.62), (7.35, 47.43), (7.0, 47.5)]
ALSACE = [(6.88, 47.85), (7.0, 48.3), (7.15, 48.55), (7.35, 48.95), (7.6, 49.08), (8.2, 48.97), (7.85, 48.6), (7.72, 48.3), (7.6, 47.95), (7.57, 47.62), (7.35, 47.43), (7.0, 47.5)]
ARTOIS = [(1.4, 49.9), (1.4, 51.1), (2.5, 51.15), (2.45, 50.9), (2.2, 50.8), (2.4, 50.65), (2.75, 50.6), (2.95, 50.4), (3.05, 50.1), (3.0, 49.9)]
FLANDERS_1697 = [(1.4, 49.9), (1.4, 51.1), (2.55, 51.15), (2.65, 51.0), (2.95, 50.93), (3.2, 50.82), (3.3, 50.5), (3.65, 50.45), (3.95, 50.33), (4.2, 50.25), (4.2, 49.95), (4.7, 49.9), (4.8, 49.7)]
ROUSSILLON = [(1.7, 42.4), (2.0, 42.35), (2.5, 42.33), (3.3, 42.43), (3.3, 42.9), (2.6, 42.87), (2.0, 42.75), (1.7, 42.6)]
EAST_OF_LUXEMBOURG = [(6.4, 48.95), (6.45, 49.45), (6.5, 49.8), (6.15, 50.0), (6.1, 50.3), (6.2, 50.5), (6.0, 50.75), (6.0, 51.0), (6.15, 51.2), (6.4, 51.4), (6.4, 51.65), (6.0, 51.87), (6.5, 51.95), (7.3, 51.9), (7.3, 48.95)]
ASSIGN += [
    ((1400,), CALAIS, "English territory", []), ((1492, 1500), CALAIS, "England", []), ((1530,), CALAIS, "England and Ireland", []), ((1600,), CALAIS, "France", []),
    ((1650, 1700), EAST_OF_LUXEMBOURG, "Holy Roman Empire", ["Dutch Republic", "France"]),
    ((1600, 1650, 1700, 1715), THREE_BISHOPRICS, "France", []), ((1650, 1700, 1715), LORRAINE, "Holy Roman Empire", []),  # the duchy, French in 1766
    ((1650,), SUNDGAU, "France", []), ((1700, 1715), ALSACE, "France", []),
    ((1650,), ARTOIS, "France", []), ((1700,), FLANDERS_1697, "France", []), ((1650,), ROUSSILLON, "France", []),
    ((1650, 1700), CUMBRIA, "England and Ireland", []),  # Carlisle
]

# Germany in 1783 and 1800: Prussia held only pieces of Westphalia; Cologne, Münster, Trier and Mainz had archbishops and bishops
WESTPHALIA = [(7.6, 50.36), (7.1, 50.7), (6.97, 50.95), (6.72, 51.2), (6.65, 51.55), (6.35, 51.75), (6.1, 51.9), (6.8, 52.0), (7.0, 52.5), (7.6, 52.45), (8.0, 52.05), (8.4, 52.1), (8.9, 52.4), (9.2, 51.9), (9.4, 51.6), (9.1, 51.2), (8.6, 50.8), (8.0, 50.5)]
MARK = [(7.15, 51.5), (7.4, 51.62), (7.9, 51.75), (8.1, 51.6), (7.9, 51.35), (7.85, 51.1), (7.5, 51.1), (7.2, 51.25)]
RAVENSBERG = [(8.15, 52.05), (8.4, 52.25), (8.6, 52.5), (9.1, 52.45), (9.0, 52.2), (8.75, 52.1), (8.6, 51.9), (8.3, 51.9)]
CLEVES = [(5.95, 51.72), (6.1, 51.9), (6.5, 51.87), (6.9, 51.7), (6.85, 51.45), (6.6, 51.4), (6.2, 51.55)]
EAST_FRISIA = [(6.95, 53.3), (6.95, 53.75), (7.95, 53.85), (7.95, 53.4), (7.6, 53.1), (7.25, 53.15)]
HESSE_KASSEL = [(9.0, 51.0), (9.1, 51.5), (9.45, 51.66), (9.6, 51.4), (9.95, 51.35), (10.1, 51.0), (9.8, 50.6), (9.3, 50.7)]
SALZBURG = [(12.9, 48.08), (13.2, 47.97), (13.4, 47.72), (13.62, 47.55), (13.55, 47.32), (13.95, 47.25), (13.95, 47.05), (13.4, 46.98), (12.9, 46.93), (12.1, 46.95), (12.05, 47.2), (12.4, 47.4), (12.7, 47.65), (12.95, 47.7)]
OTHERS = ["Dutch Republic", "Batavian Republic", "Hanover", "Waldeck", "Lippe-Detmold", "Oldenburg", "Brunswick"]
ASSIGN += [
    ((1783,), LEFT_BANK, "Holy Roman Empire", ["France", "Austrian Netherlands", "Dutch Republic"]), ((1783, 1800), WESTPHALIA, "Holy Roman Empire", ["France", *OTHERS]),
    ((1783, 1800), MARK, "Prussia", []), ((1783, 1800), RAVENSBERG, "Prussia", OTHERS), ((1783,), CLEVES, "Prussia", ["Dutch Republic"]),
    ((1783, 1800), EAST_FRISIA, "Prussia", ["Dutch Republic", "Batavian Republic"]), ((1715, 1783, 1800), HESSE_KASSEL, "Holy Roman Empire", []), ((1815,), HESSE_KASSEL, "Electoral Hesse", []),
    ((1715, 1783, 1800), SALZBURG, "Holy Roman Empire", ["Bavaria"]),  # the archbishop's own, until 1803
    ((1783,), [(18.3, 54.6), (18.35, 54.3), (18.55, 54.15), (18.95, 54.15), (19.0, 54.6)], "Poland", []), ((1783,), [(18.3, 53.12), (18.8, 53.12), (18.9, 52.9), (18.3, 52.85)], "Poland", []),  # Danzig, Thorn
]

# the Baltic, Belarus and the Don
MEMEL = [(20.9, 55.2), (20.9, 55.95), (21.4, 55.92), (21.65, 55.55), (22.4, 55.15), (22.8, 54.9), (22.0, 54.9)]
INGRIA = [(27.9, 60.05), (28.1, 59.4), (27.8, 58.9), (28.5, 58.3), (32.0, 58.3), (32.5, 60.8), (30.6, 61.1), (29.9, 60.25)]
ASSIGN += [
    ((1530, 1600), MEMEL, "Prussia", []), ((1500,), [(27.3, 60.05), (27.3, 58.9), *INGRIA[3:]], "Grand Duchy of Moscow", ["Teutonic Knights"]), ((1600,), INGRIA, "Tsardom of Muscovy", []),  # regained in 1595, Swedish from 1617
    # conquered by 1710: Ingria, Estonia, Livonia, Vyborg and Kexholm
    ((1715,), [(21.4, 59.0), (21.4, 57.8), (23.5, 57.75), (24.0, 57.0), (24.6, 56.85), (25.5, 56.45), (26.8, 56.2), (28.2, 56.4), (33.0, 58.0), (33.0, 62.5), (31.0, 62.4), (29.9, 61.8), (28.5, 61.0), (27.8, 60.55), (27.8, 60.1), (25.0, 59.9), (22.0, 59.5)], "Tsardom of Muscovy", ["Polish–Lithuanian Commonwealth"]),
    ((1700,), [(38.0, 47.0), (38.3, 47.5), (39.5, 47.75), (40.3, 47.6), (40.2, 47.05), (39.4, 46.8), (38.6, 46.85)], "Tsardom of Muscovy", []),  # Azov, 1696-1711
    ((1783,), [(26.6, 55.9), (27.6, 55.75), (28.8, 55.35), (29.3, 55.1), (29.8, 54.6), (30.0, 53.9), (30.05, 53.1), (30.6, 52.3), (30.8, 51.95), (32.0, 52.0), (32.8, 53.5), (31.8, 55.3), (31.0, 56.5), (28.0, 56.5)], "Russian Empire", []),  # the first partition
]

# the nineteenth and twentieth centuries
HATAY = [(35.6, 36.4), (35.9, 36.75), (36.1, 36.95), (36.5, 36.9), (36.7, 36.3), (36.4, 36.0), (36.2, 35.82), (35.7, 35.85)]
LUBECK = [(10.3, 53.72), (10.6, 53.68), (10.78, 53.78), (10.89, 53.95), (11.3, 54.15), (11.3, 54.5), (10.3, 54.5)]
ASSIGN += [
    ((1871, 1878, 1880, 1900), [(20.1, 44.4), (20.25, 44.75), (20.42, 44.84), (20.6, 44.86), (20.95, 44.74), (21.0, 44.4)], "Serbia", []),
    ((1930,), HATAY, "Syria (France)", []), ((1945,), LUBECK, "Germany (UK)", []), ((1960,), LUBECK, "West Germany", []),
]


# ---------------------------------------------------------------------------------------------------------------------------
# 218 BC, 378, 751, 1095, 1347 and 1453: six more years for which the source has no layer, so that a story that begins with the year
# is told on the borders of that year.
def called(year, names):
    """In the snapshot of that year only, give these states another name in every table above: {NAME: NAME}."""
    new = lambda name: names.get(name, name)
    for source, tests in list(RENAMES.items()):
        name = next((to for test, to in tests if test(year)), source)
        if name in names:
            rename(year, {source: names[name]})
    rename(year, {old: to for old, to in names.items() if old not in RENAMES})
    for name, tests in list(OVERLORD_FIXES.items()):
        lord = next((to for test, to in tests if test(year)), None)
        if lord is not None and (name in names or lord in names):
            subject(year, new(lord), [new(name)])
    for table in (CUT, ASSIGN):
        rows = []
        for row in table:
            ys, *rest = row
            other = tuple(new(cell) if isinstance(cell, str) else [new(n) for n in cell] if i == 2 and table is ASSIGN else cell
                          for i, cell in enumerate(rest))
            if year in ys and other != tuple(rest):
                ys = tuple(y for y in ys if y != year)
                rows += [(ys, *rest)] if ys else []
                if table is ASSIGN or other[0] != other[2]:  # nothing to cut between two names that are now one
                    rows.append(((year,), *other))
            else:
                rows.append(row)
        table[:] = rows
    REASSIGN[:] = [(y, new(old) if y == year else old, *rest) for y, old, *rest in REASSIGN]
    for _, _, spans in MISSING_LAND:
        spans[:] = [(a, b, new(name) if a == b == year else name) for a, b, name in spans]


for year, base in ((-218, -200), (378, 300), (751, 700), (1095, 1100), (1347, 1400), (1453, 1492)):
    like(year, base)

# --- 218 BC: the spring in which Hannibal set out from New Carthage
CARTHAGINIAN_SPAIN = [(-7.6, 36.3), (-7.5, 37.1), (-7.4, 38.0), (-6.6, 38.9), (-5.3, 39.5), (-4.0, 40.05), (-2.8, 40.1), (-1.9, 40.2), (-1.0, 40.4), (-0.2, 40.8), (0.4, 41.0),
                      (0.6, 40.85), (0.95, 40.65), (1.5, 39.5), (0.5, 37.0), (-5.3, 35.98)]  # up to the Ebro, the limit agreed with Rome in 226 BC
EMPORIA = [(9.5, 34.1), (10.0, 33.2), (11.0, 32.5), (13.0, 32.1), (15.0, 31.4), (15.6, 30.8), (17.5, 29.9), (19.2, 29.8), (19.2, 30.7), (16.0, 32.0), (15.5, 33.0), (12.5, 33.4),
           (11.5, 34.4), (10.4, 34.4)]  # the coast of Tripolitania, Punic until 162 BC
CISALPINE_GAUL = [(6.4, 43.3), (6.4, 47.2), (14.2, 47.2), (13.9, 45.6), (12.7, 44.5), (12.35, 44.12), (12.0, 43.95), (11.4, 44.03), (10.8, 44.1), (10.3, 44.08), (9.9, 43.9), (9.0, 43.6)]
SYRACUSE = [(15.5, 36.55), (14.9, 36.65), (14.7, 36.95), (14.75, 37.2), (14.95, 37.38), (15.3, 37.42), (15.6, 37.1)]
AETOLIA = [(21.15, 38.3), (21.2, 38.6), (21.35, 38.85), (21.6, 39.05), (22.2, 39.05), (22.7, 39.0), (22.72, 38.8), (22.5, 38.6), (22.6, 38.45), (22.4, 38.28), (21.9, 38.33), (21.5, 38.28)]
ELIS = [(20.9, 37.9), (21.1, 38.05), (21.35, 38.05), (21.65, 37.95), (21.85, 37.7), (21.85, 37.45), (21.7, 37.3), (21.3, 37.3)]
SOUTH_THRACE = [(24.7, 40.7), (24.4, 41.4), (24.0, 42.4), (28.9, 42.4), (28.9, 41.3), (28.0, 40.85), (26.9, 40.6), (25.5, 40.6)]
PTOLEMAIC_ASIA = [
    [(28.35, 36.9), (28.8, 36.98), (29.4, 36.9), (30.2, 36.8), (30.65, 36.55), (30.65, 36.0), (29.0, 35.9), (28.5, 36.4)],  # Lycia
    [(27.0, 37.5), (27.5, 37.45), (27.85, 37.2), (28.1, 37.02), (27.95, 36.6), (27.0, 36.6)],  # Halicarnassus
    [(26.4, 37.5), (26.4, 38.0), (27.2, 38.12), (27.55, 38.1), (27.55, 37.72), (27.1, 37.6)],  # Ephesus and Samos
]
subject(-218, "Roman Republic", ["Syracuse"])  # King Hiero II, an ally since 263 BC
CUT += [
    ((-218,), "Roman Republic", rect(-10.0, 35.5, 3.5, 43.4), None),
    # Hannibal's Gaulish allies; the Boii and Insubres were not beaten again until the 190s, the Ligurians later still
    ((-218, -200), "Roman Republic", CISALPINE_GAUL, "Celts"),
    ((-218,), "Macedon and Hellenic League", SOUTH_THRACE, "Thrace"),
    ((-218,), "Seleucid Kingdom", [(25.0, 41.5), (25.0, 36.0), (31.8, 36.3), (32.6, 37.1), (33.6, 37.8), (32.6, 38.9), (31.0, 40.2), (28.0, 41.5)], "Kingdom of Achaeus"),
]
ASSIGN += [
    ((-218,), CARTHAGINIAN_SPAIN, "Carthage", []), ((-218,), rect(1.1, 38.6, 1.7, 39.2), "Carthage", []), ((-218, -200), EMPORIA, "Carthage", ["Ptolemaic Kingdom"]),
    ((-218,), SYRACUSE, "Syracuse", []),
    ((-218, -200), AETOLIA, "Aetolian League", []), ((-218, -200), ELIS, "Aetolian League", []), ((-218, -200), LACONIA, "Sparta", []),
    ((-218,), [(25.2, 40.7), (25.2, 41.02), (26.3, 41.05), (27.05, 40.75), (26.95, 40.45), (26.1, 40.0)], "Ptolemaic Kingdom", []),  # Maroneia, Aenus, the Chersonese
    ((-218, -200), BYZANTIUM, "Greek city-states", []), ((-218, -200), rect(27.5, 35.8, 28.4, 36.5), "Greek city-states", []), *[((-218, -200), ring, "Ptolemaic Kingdom", []) for ring in PTOLEMAIC_ASIA],
]

# Celtic Europe and inner Iberia, blank in these layers though the one of 400 BC has them; and Athens, free from 229 BC and an ally of Rome
CELTIC = (-300, -218, -200, -100)
REASSIGN += [(y, None, "La Tène culture", -400) for y in CELTIC]
CUT[:] = [((*ys, *CELTIC), old, area, to) if old == "La Tène culture" and -400 in ys and to != "Odrysian Kingdom" else (ys, old, area, to)
          for ys, old, area, to in CUT]
CUT += [(CELTIC, "La Tène culture", [(23.2, 41.0), (23.2, 43.75), (24.4, 43.72), (25.6, 43.63), (26.8, 44.08), (27.9, 44.15), (28.05, 45.3), (29.5, 45.6), (29.5, 41.0)], "Thrace"),
        ((-218, -200), None, [(23.0, 40.9), (23.0, 43.0), (28.7, 43.6), (28.7, 40.9)], "Thrace"),
        ((-300, -100), "Thrace", rect(19.0, 40.0, 22.4, 43.9), "Illyrians"), ((-100,), "Thrace", rect(18.0, 40.0, 32.0, 49.0), "Dacians"),
        ((-300, -218), None, [(-3.0, 42.0), (-3.0, 40.0), (0.4, 40.2), (3.4, 41.6), (3.4, 42.4), (0.7, 42.8), (-1.9, 43.4)], "Iberian peoples"),
        ((-300,), None, rect(9.3, 43.6, 13.6, 46.7), "La Tène culture"),  # the Boii and Senones
        ((-300, -218, -200), None, [(3.0, 42.3), (2.2, 42.4), (2.9, 43.9), (4.6, 44.2), (7.6, 44.5), (8.6, 44.4), (7.5, 43.2)], "Greek city-states")]  # Massalia and its towns
ASSIGN += [((-218, -200), [(23.15, 38.05), (23.3, 38.25), (23.8, 38.35), (24.2, 38.0), (24.2, 37.55), (23.5, 37.75)], "Greek city-states", [])]

# --- 378: the summer of the battle of Adrianople; two emperors, Valens in the east and Gratian in the west, but one empire
REASSIGN += [(378, None, new, 400) for new in ("Franks", "Alamans", "Burgundians", "Swedes", "Geats")]
subject(378, "Huns", ["Ostrogoths", "Caucasian Alans"])
subject(378, "Sasanian Empire", ["Caucasian Albania"])  # its king fought for Shapur II at Amida
BEYOND_NISIBIS = [(41.15, 38.3), (41.1, 37.6), (40.98, 37.15), (40.88, 36.5), (40.75, 35.2), (40.4, 34.5), (43.6, 34.5), (44.0, 38.0)]  # ceded by Jovian in 363
CUT += [((378,), "Heruli", EVERYWHERE, None)]
ASSIGN += [
    ((378, 400, 476, 500, 555), BEYOND_NISIBIS, "Sasanian Empire", ["Armenia"]),
    ((378,), [(30.6, 45.6), (29.3, 47.3), (28.5, 48.6), (30.5, 49.6), (34.0, 50.2), (39.0, 50.5), (44.5, 50.5), (47.5, 48.5), (48.5, 46.0), (46.5, 44.0), (42.0, 43.8), (38.0, 44.2), (33.5, 44.0)],
     "Huns", []),
    ((378,), [(30.4, 45.8), (29.35, 47.3), (30.0, 48.2), (32.2, 48.2), (33.4, 47.0), (32.0, 45.9)], "Ostrogoths", []),
    ((378,), [(36.9, 45.0), (38.8, 47.1), (44.5, 47.1), (46.7, 45.0), (46.0, 43.2), (42.0, 43.8), (38.5, 44.0)], "Caucasian Alans", []),
]

# --- 751: Pepin made king; Aistulf the Lombard in Ravenna; the Abbasids in Damascus for a year
called(751, {"Umayyad Caliphate": "Abbasid Caliphate", "Eastern Roman Empire": "Byzantine Empire", "Visigothic Kingdom": "Al-Andalus", "Neustria": "Frankish Kingdom",
             "Broërec": "Britany", "Bulgars": "Khazars", "Sabirs": "Khazars", "Huns": "Khazars", "Cantia": "Kent", "Mauri": "Berbers", "Warsenis": "Berbers", "Aures": "Ifriqiya",
             "Armenia": "Abbasid Caliphate", "Caucasian Albania": "Abbasid Caliphate", "Georgian Kingdom": "Abbasid Caliphate"})
subject(751, "Mercia", ["Kent", "Essex", "Sussex"])  # Æthelbald
subject(751, "Khazars", ["Magyars", "Goths"])
subject(751, "Frankish Kingdom", ["Bavaria", "Duchy of Aquitaine", "Vasconia"])
subject(751, "Byzantine Empire", ["Duchy of Rome", "Abkhazia"])
subject(751, "Abbasid Caliphate", ["Ifriqiya"])  # the Fihrids, who recognised the new caliph for a few years
subject(751, "", ["Berbers", "Britany"])
AQUITAINE_751 = [(-2.6, 46.6), (-1.6, 47.0), (0.0, 47.05), (1.2, 47.0), (2.6, 47.4), (3.1, 46.9), (3.2, 46.3), (3.6, 45.6), (3.7, 44.9), (3.2, 44.25), (2.6, 43.75), (2.1, 43.3), (1.6, 43.0), (1.6, 42.4),
                 (0.0, 42.6), (-1.5, 43.0), (-2.6, 43.4)]
BAVARIA_751 = [(10.9, 47.4), (10.85, 48.1), (10.95, 48.75), (11.6, 49.2), (12.3, 49.3), (13.0, 48.95), (13.8, 48.6), (14.9, 48.5), (14.9, 47.6), (14.0, 47.4), (13.2, 47.0), (12.3, 46.75),
               (11.5, 46.4), (11.0, 46.5), (10.4, 46.8), (10.4, 47.3)]
DUCHY_OF_ROME = [(11.3, 42.3), (11.7, 42.25), (11.9, 42.45), (12.5, 42.4), (12.9, 42.2), (13.0, 41.9), (13.4, 41.6), (13.9, 41.3), (13.6, 40.9), (12.0, 41.2)]
CUT += [
    ((751,), "Western Gokturk Khaganate", EVERYWHERE, None),  # gone since 657; the Türgesh, who followed, had broken up
    ((751,), "Abbasid Caliphate", rect(-10.0, 25.0, 19.3, 38.5), "Ifriqiya"),
    ((751,), "Ifriqiya", rect(-10.0, 34.0, -3.0, 36.2), "Berbers"),  # lost in the great revolt of 740
]
ASSIGN += [
    ((751,), [(-9.8, 42.95), (-7.8, 42.85), (-6.5, 42.85), (-5.0, 42.9), (-4.0, 42.8), (-3.3, 42.85), (-2.9, 43.2), (-2.9, 44.2), (-9.8, 44.2)], "Asturias", []),
    ((751,), AQUITAINE_751, "Duchy of Aquitaine", ["Al-Andalus", "Vasconia"]), ((751,), BAVARIA_751, "Bavaria", []),
    ((751,), [(3.2, 51.3), (3.2, 53.6), (6.15, 53.7), (6.25, 53.0), (6.8, 52.5), (7.6, 52.0), (7.6, 51.2), (5.0, 51.2)], "Frankish Kingdom", ["Saxons"]),  # Frisia west of the Lauwers, 734
    # the exarchate and the Pentapolis, taken by 751; the duchy of Benevento down to Brindisi, Taranto and Cosenza
    ((751,), [(10.0, 44.0), (10.9, 45.4), (11.5, 46.4), (12.4, 46.95), (13.2, 47.0), (13.95, 46.7), (13.8, 45.8), (13.2, 45.6), (12.5, 45.55), (12.1, 45.3), (12.6, 44.9), (13.9, 43.7), (14.4, 42.6), (16.4, 42.1), (18.3, 40.75), (17.95, 40.4), (17.0, 40.2), (16.65, 39.7), (16.4, 39.3), (15.95, 39.25),
              (15.6, 39.8), (15.0, 40.0), (14.7, 40.62), (14.5, 40.95), (14.1, 41.15), (13.9, 41.3), (13.4, 41.6), (13.0, 41.9), (12.9, 42.2), (12.5, 42.4), (11.9, 42.45), (11.7, 42.25), (11.3, 42.3),
              (10.2, 42.9)], "Lombard principalities", ["Frankish Kingdom"]),
    ((751,), [(13.55, 45.75), (13.3, 44.9), (13.9, 44.6), (14.35, 45.2), (14.0, 45.65)], "Lombard principalities", []), ((751,), CORSICA, "Lombard principalities", []),
    ((751,), DUCHY_OF_ROME, "Duchy of Rome", []),
    ((751,), [(1.6, 42.4), (1.6, 43.0), (2.1, 43.3), *SEPTIMANIA[3:]], "Al-Andalus", []),  # Carcassonne and Narbonne, until 759
    ((751,), [(35.4, 36.4), (35.6, 37.0), (36.8, 37.7), (37.8, 39.0), (40.6, 39.85), (41.2, 41.5), (43.4, 41.8), (45.0, 41.8), (44.0, 38.0), (41.0, 36.0)], "Abbasid Caliphate", ["Cyprus", "Alans"]),
    ((751,), CYPRUS, "Cyprus", []),  # taxes shared between emperor and caliph since 688
    ((751,), ABKHAZIA, "Abkhazia", []),
]

# --- 1095: the year of the council of Clermont. 1100 already shows what the First Crusade took
subject(1095, "Aragón", ["Navarre"]), subject(1100, "Aragón", ["Navarre"])  # one king, 1076-1134
called(1095, {"County of Edessa": "Armenian lords", "Principality of Antioch": "Seljuk Empire", "Kingdom of Jerusalem": "Seljuk Empire"})
for y in (1095, 1100):
    called(y, {"León": "León and Castile", "Castilla": "León and Castile"})  # both kingdoms Alfonso VI's, 1072-1109
VALENCIA = [(-0.9, 39.3), (-1.1, 39.7), (-0.8, 40.0), (-0.3, 40.1), (0.2, 40.05), (0.4, 39.5), (0.0, 39.1), (-0.5, 39.18)]
RUM_1095 = [(26.0, 40.05), (26.7, 40.4), (27.5, 40.5), (28.6, 40.5), (29.1, 40.62), (29.7, 40.66), (30.4, 40.7), (31.2, 41.0), (32.5, 41.2), (33.5, 41.3), (34.4, 41.2), (35.0, 39.0), (35.8, 38.4),
            (36.2, 37.9), (36.3, 37.2), (36.1, 36.65), (35.5, 36.3), (34.0, 36.1), (33.0, 35.9), (31.0, 36.0), (30.5, 36.0), (29.5, 35.95), (28.6, 36.3), (28.2, 36.55), (27.5, 36.6), (27.2, 36.95),
            (27.15, 37.6), (27.0, 37.8), (26.2, 38.15), (26.15, 38.68), (26.6, 38.78), (26.75, 39.0), (26.5, 39.4), (25.9, 39.48)]
CUT += [
    ((1095,), "Byzantine Empire", rect(35.0, 34.0, 36.8, 35.95), "Seljuk Empire"),
    ((1095,), "Byzantine Empire", [(35.9, 36.5), (36.0, 38.6), (38.5, 38.8), (39.5, 38.0), (39.5, 36.5)], "Armenian lords"),
]
ASSIGN += [
    ((1095,), RUM_1095, "Seljuk Caliphate", ["Danishmends", "Armenian lords", "Seljuk Empire"]),
    # Rubenids and Oshin in the Taurus; Gabriel of Melitene, who lost it to the Danishmends after 1100
    ((1095,), [(34.2, 37.05), (34.5, 37.5), (35.6, 37.95), (36.6, 37.95), (37.0, 38.35), (37.7, 38.3), (37.6, 37.3), (36.9, 37.0), (36.3, 37.35), (35.3, 37.25), (34.8, 37.1)], "Armenian lords", []),
    ((1095, 1100), [(37.4, 37.9), (37.6, 38.5), (38.3, 38.75), (39.0, 38.5), (38.9, 38.05), (38.4, 37.8)], "Armenian lords", []),
    ((1095,), [(34.2, 31.2), (34.75, 31.5), (34.95, 32.0), (35.05, 32.6), (35.25, 33.1), (35.42, 33.5), (35.0, 33.6), (34.2, 32.2)], "Fatimid Caliphate", []),  # Ascalon to Tyre
    ((1095,), [(-0.9, 41.95), (-0.75, 42.28), (-0.2, 42.25), (0.0, 42.15), (0.05, 41.85), (-0.5, 41.75)], "Taifa of Zaragoza", []),  # Huesca fell in 1096
    ((1095, 1100), VALENCIA, "Principality of Valencia", []),  # the Cid from 1094, then his widow Jimena until 1102
    ((1095, 1100), rect(1.0, 38.5, 4.5, 40.2), "Taifa of Mallorca", []),
]

# --- 1347: the autumn in which the plague reached Messina. From the layer of 1400, with the north and the Rus lands of 1300
REASSIGN += [(1347, "Kalmar Union", new, 1300) for new in ("Norway", "Sweden", "Denmark")]
called(1347, {"Kingdom of Hungary": "Hungary", "Ottoman Empire": "Turkish beyliks", "Timurid Empire": "Jalayirids", "Zayyanid Caliphate": "Morocco", "Hafsid Caliphate": "Morocco",
              "Moldova": "Khanate of the Golden Horde", "Serbia": "Serbian Empire", "Despotate of Epirus": "Byzantine Empire"})  # Tlemcen from 1337 and Tunis from that September, both Marinid until 1348
HORDE = "Khanate of the Golden Horde"
for y in (1300, 1347):
    subject(y, HORDE, ["Grand Duchy of Moscow"])
subject(1347, HORDE, ["Rus Principalities", "Novgorod"])
subject(1347, "Hungary", ["Bosnia"]), subject(1347, "Lithuania", ["Principality of Galicia-Volhynia"]), subject(1347, "Mamluke Sultanate", ["Dulkadirids"])
subject(1347, "Pisa", ["Lucca"])  # 1342-1369
subject(1347, "", ["Serbian Empire", "Turkish beyliks", "Ottoman Beylik", "Siena", "Shirvan", "Principality of Wallachia"])
PRUSSIA = [(17.3, 54.95), (17.4, 54.3), (17.2, 53.9), (17.1, 53.5), (17.7, 53.4), (18.25, 53.05), (18.6, 52.96), (19.0, 52.95), (19.5, 53.1), (20.5, 53.2), (21.7, 53.35), (22.5, 53.6), (22.8, 54.3),
                (22.7, 55.0), (21.3, 55.8), (20.8, 55.8), (19.5, 54.6), (18.5, 55.0)]  # with Danzig, from 1309 to 1454
TVER = [(33.9, 56.2), (34.3, 57.2), (35.6, 57.5), (37.3, 57.5), (37.6, 57.0), (36.6, 56.5), (35.5, 56.1)]
LITHUANIA_1347 = [(21.3, 55.95), (21.4, 56.35), (24.5, 56.7), (26.2, 56.6), (28.2, 56.7), (30.0, 56.5), (30.9, 55.8), (31.2, 55.0), (31.1, 54.2), (30.9, 53.3), (30.2, 52.6),
                  (29.5, 51.9), (27.5, 51.6), (26.0, 51.7), (24.2, 51.6), (23.4, 51.9), (22.9, 52.3), (22.5, 52.8), (22.5, 53.6), (22.7, 54.4), (22.8, 54.9), (22.1, 55.15), (21.5, 55.5)]
GALICIA_VOLHYNIA = [(22.0, 49.0), (22.3, 49.9), (22.8, 50.3), (23.0, 50.7), (23.4, 51.1), (23.3, 51.6), (23.4, 51.9), (24.2, 51.6), (26.0, 51.7), (27.5, 51.6), (27.6, 50.6), (26.9, 49.9),
                    (26.3, 49.3), (26.3, 48.6), (25.2, 48.0), (24.3, 48.2), (23.0, 48.8)]
MASOVIA = [(19.3, 52.6), (19.6, 53.15), (20.6, 53.2), (21.7, 53.4), (22.5, 53.65), (22.5, 52.8), (22.7, 52.4), (21.8, 51.8), (20.9, 51.7), (20.2, 51.9), (19.6, 52.2)]
# Dušan's empire: Macedonia with Serres from 1345, Albania but for Durazzo; Epirus and Thessaly followed within a year
SERBIA_1347 = [(19.2, 44.1), (19.9, 44.3), (20.5, 44.4), (20.9, 44.72), (21.6, 44.7), (22.4, 44.5), (22.6, 44.2), (22.5, 43.5), (22.9, 42.9), (23.0, 42.5), (23.2, 42.1), (23.6, 41.7), (24.1, 41.5),
               (24.35, 41.15), (24.35, 40.6), (24.6, 40.0), (23.4, 39.8), (22.9, 40.1), (22.5, 40.02), (21.9, 39.92), (21.2, 39.95), (20.6, 40.1), (20.0, 40.0), (19.2, 40.2), (19.0, 41.5), (18.6, 42.3),
               (18.35, 42.65), (18.5, 43.0), (18.9, 43.4), (19.3, 43.6)]
BULGARIA_1347 = [(22.4, 44.5), (22.6, 44.2), (22.5, 43.5), (22.9, 42.9), (23.0, 42.5), (23.2, 42.1), (24.0, 41.95), (24.7, 41.75), (25.3, 41.9), (26.2, 42.1), (26.9, 42.3), (28.2, 42.2), (30.0, 44.0),
                 (30.0, 45.2), (28.8, 45.35), (28.2, 45.45), (28.0, 45.1), (27.9, 44.15), (26.8, 44.08), (25.6, 43.63), (24.4, 43.72), (22.9, 43.85)]
THRACE_1347 = [(24.35, 40.6), (24.35, 41.15), (24.1, 41.5), (23.6, 41.7), (23.2, 42.1), (24.0, 41.95), (24.7, 41.75), (25.3, 41.9), (26.2, 42.1), (26.9, 42.3), (28.2, 42.2), (29.3, 41.3), (29.08, 41.15),
               (29.02, 40.98), (28.0, 40.7), (27.2, 40.62), (26.8, 40.42), (26.45, 40.2), (26.1, 39.98), (24.8, 39.7), (24.6, 40.2)]  # with Thasos, Samothrace, Imbros and Lemnos
EPIRUS_THESSALY = [(19.2, 40.2), (20.0, 40.0), (20.6, 40.1), (21.2, 39.95), (21.9, 39.92), (22.5, 40.02), (22.9, 40.1), (23.4, 39.6), (23.5, 39.1), (22.9, 38.95), (21.9, 38.95), (22.3, 38.7), (22.3, 38.34), (21.5, 38.28), (20.9, 38.3),
                   (20.3, 39.0), (20.0, 39.45)]
NOT_THE_MOREA = [(20.9, 38.25), (21.7, 38.34), (22.2, 38.33), (22.95, 38.05), (23.2, 37.9), (23.5, 37.3), (22.9, 37.3), (22.6, 37.65), (22.2, 37.8), (21.95, 37.6), (21.85, 37.2), (22.2, 37.15), (22.2, 36.9),
                 (22.0, 36.6), (21.4, 36.5)]  # what the princes of Achaea and the lords of Argos still held
OTTOMAN_1347 = [(25.9, 39.42), (26.7, 38.95), (27.3, 38.95), (27.9, 39.1), (28.4, 39.4), (29.2, 39.6), (30.0, 39.7), (30.9, 39.95), (31.2, 40.4), (31.0, 40.9), (30.9, 41.3), (29.9, 41.35), (29.3, 41.3),
                (29.1, 41.0), (28.0, 40.68), (27.2, 40.6), (26.8, 40.4), (26.4, 40.15), (26.0, 39.95)]  # Bithynia, and Karasi from about 1345
KARAMAN = [(31.3, 38.5), (31.6, 38.9), (32.6, 38.9), (33.4, 38.8), (33.9, 38.2), (34.6, 37.75), (34.3, 37.3), (33.6, 36.95), (33.4, 36.0), (32.4, 35.9), (32.0, 36.5), (31.9, 37.0), (31.5, 37.5)]
CANDAR = [(32.4, 41.2), (32.0, 41.8), (33.5, 42.3), (35.4, 42.3), (35.7, 41.7), (35.0, 41.2), (34.0, 40.8), (33.0, 40.9)]
ERETNA = [(32.4, 39.6), (32.5, 40.3), (34.0, 40.8), (35.0, 41.2), (35.7, 41.7), (36.6, 41.4), (37.3, 41.05), (38.5, 40.6), (40.4, 40.6), (40.3, 39.2), (38.8, 38.6), (37.6, 38.5), (36.6, 38.3), (36.2, 37.4),
          (35.6, 37.4), (34.4, 37.2), (33.9, 38.2), (33.4, 38.8)]
DULKADIR = [(36.2, 37.6), (36.0, 38.0), (36.6, 38.5), (37.6, 38.7), (38.2, 38.5), (38.0, 38.0), (37.4, 37.5), (36.9, 37.3)]
CILICIA_1347 = [(33.2, 36.0), (33.4, 36.85), (34.4, 37.4), (35.6, 37.8), (36.0, 37.6), (35.9, 37.0), (35.5, 36.75), (35.4, 36.4), (34.5, 36.2)]  # Ayas was lost in 1337
CHOBANIDS = [(43.0, 38.6), (41.5, 38.9), (40.2, 39.2), (40.2, 40.2), (41.4, 41.4), (43.4, 41.2), (45.0, 41.1), (47.0, 41.25), (47.8, 40.7), (49.0, 40.2), (49.4, 39.2), (49.3, 38.3), (49.0, 37.4), (50.0, 36.6), (49.6, 35.8), (48.0, 36.0), (46.5, 36.3),
             (45.3, 37.0), (44.4, 37.8)]
INJUIDS = [(50.4, 33.3), (51.8, 33.7), (53.2, 32.9), (53.4, 31.2), (54.6, 30.4), (55.7, 28.9), (55.0, 27.2), (54.0, 26.0), (51.0, 26.5), (50.0, 29.8), (50.3, 31.3), (50.6, 32.4)]
MUZAFFARIDS = [(53.2, 32.9), (54.5, 33.5), (57.5, 33.4), (59.0, 31.5), (58.7, 29.5), (58.0, 27.0), (56.5, 26.8), (55.7, 28.9), (54.6, 30.4), (53.4, 31.2)]
CUT += [
    *[((1347,), "Poland-Lithuania", ring, name) for ring, name in ((LITHUANIA_1347, "Lithuania"), (GALICIA_VOLHYNIA, "Principality of Galicia-Volhynia"), (MASOVIA, "Masovia"),
                                                                   (rect(23.4, 45.0, 42.0, 58.0), "Rus Principalities"), (EVERYWHERE, "Poland"))],
    ((1347,), "Turkish beyliks", rect(19.0, 41.9, 30.5, 46.0), "Bulgar Khanate"), ((1347,), "Turkish beyliks", rect(22.0, 38.3, 22.6, 38.8), "Duchy of Athens"),
    ((1347,), "Turkish beyliks", rect(37.5, 37.4, 40.6, 39.1), "Mamluke Sultanate"),  # Malatya and Divriği
    ((1347,), "Jalayirids", rect(49.3, 24.0, 62.5, 45.0), None), ((1347,), "Jalayirids", rect(44.5, 41.15, 49.9, 44.0), None),  # petty lords from Rayy to Khurasan and the Gulf
    ((1347,), "Kalmar Union", rect(-10.0, 57.8, 12.3, 72.0), "Norway"), ((1347,), "Kalmar Union", rect(4.0, 54.0, 12.9, 57.8), "Denmark"), ((1347,), "Kalmar Union", EVERYWHERE, "Sweden"),
]
ASSIGN += [((1347,), ring, name, keep) for ring, name, keep in (
    (LITHUANIA_1347, "Lithuania", ["Teutonic Knights", "Novgorod"]), ([(21.3, 55.95), (21.4, 56.35), (24.0, 56.4), (24.0, 55.2), (22.8, 54.9), (22.1, 55.15), (21.5, 55.5)], "Lithuania", []),
    (TVER, "Rus Principalities", []), (rect(27.4, 56.4, 30.8, 57.2), "Novgorod", ["Lithuania", "Teutonic Knights"]),
    ([(33.4, 53.6), (35.5, 53.7), (36.6, 53.1), (36.6, 52.0), (33.4, 52.0)], "Rus Principalities", []),  # Bryansk
    (WALLACHIA, "Principality of Wallachia", []), (rect(17.9, 56.8, 19.5, 58.1), "Sweden", []),
    # Scania, Halland and Blekinge, Swedish from 1332 to 1360
    ([(11.7, 57.6), (16.8, 57.6), (16.5, 56.1), (14.8, 55.6), (14.2, 55.2), (12.8, 55.2), (12.65, 55.6), (12.68, 55.95), (12.5, 56.15), (12.0, 56.5)],
     "Sweden", []),
    ([(42.0, 57.2), (42.0, 55.0), (46.6, 54.8), (46.6, 57.6)], "Rus Principalities", ["Khanate of the Golden Horde"]),  # Suzdal and Nizhny Novgorod
    ([(-1.95, 43.38), (-1.3, 43.2), (-0.5, 43.45), (0.2, 43.95), (0.6, 44.4), (0.5, 44.9), (0.1, 45.3), (-0.4, 45.75), (-1.3, 45.78), (-3.0, 45.5), (-2.4, 43.7)], "English territory", ["Navarre", "Castile"]),
    (EAST_OF_THE_RHONE, "Holy Roman Empire", ["Savoy", "Genoa"]), ([(-5.85, 35.95), (-5.8, 36.3), (-5.5, 36.35), (-5.42, 36.1), (-5.55, 35.95)], "Castile", []),  # Algeciras, 1344
    # Italy: the lords of Milan had Brescia and Bergamo, the della Scala still Verona and Vicenza
    ([(9.4, 45.4), (9.4, 46.2), (10.2, 46.25), (10.55, 46.0), (10.65, 45.6), (10.55, 45.35), (10.2, 45.3), (9.9, 45.3)], "Milan", ["Mantua"]),
    ([(10.65, 45.35), (10.7, 45.85), (11.2, 45.8), (11.75, 45.75), (11.72, 45.55), (11.5, 45.35), (11.35, 45.1), (10.95, 45.15)], "Verona", ["Mantua", "Ferrara and Modena"]),
    ([(11.5, 45.35), (11.72, 45.58), (12.0, 45.5), (12.12, 45.3), (12.05, 45.15), (11.6, 45.1), (11.4, 45.2)], "Padua", []),
    (PISA, "Pisa", ["Lucca"]), ([(11.6, 43.35), (11.6, 43.65), (12.05, 43.75), (12.2, 43.5), (12.0, 43.2)], "Holy Roman Empire", ["Papal States", "Siena"]),  # Arezzo, a commune again from 1343
    (DALMATIA, "Venice", ["Ragusa"]),  # until 1358
    (SERBIA_1347, "Serbian Empire", ["Ragusa"]), (BULGARIA_1347, "Bulgar Khanate", []), (THRACE_1347, "Byzantine Empire", []), (EPIRUS_THESSALY, "Byzantine Empire", []),
    ([(22.6, 40.5), (22.65, 40.8), (23.1, 40.85), (23.4, 40.6), (23.0, 40.35)], "Byzantine Empire", []),  # Thessalonica, under the Zealots
    (rect(19.0, 41.1, 19.75, 41.6), "Naples", []), (CORCYRA, "Naples", []),  # Durazzo and Corfu
    ([(21.9, 38.95), (22.9, 38.98), (23.0, 38.8), (22.4, 38.68), (21.9, 38.75)], "Duchy of Athens", []), (NOT_THE_MOREA, "Principality of Achaea", ["Venice", "Naples"]),
    (PRUSSIA, "Teutonic Knights", ["Lithuania"]),
    ([(4.85, 44.2), (4.85, 45.75), (5.2, 45.85), (5.7, 45.5), (6.1, 45.3), (6.4, 45.05), (7.1, 44.9), (7.0, 44.4), (5.8, 44.1)], "Holy Roman Empire", ["Savoy"]),  # Dauphiné, sold in 1349
    ([(4.2, 45.4), (4.2, 46.2), (4.85, 46.2), (4.97, 45.8), (4.93, 45.65), (4.75, 45.45)], "France", []),  # Lyon, French since 1312
    (OTTOMAN_1347, "Ottoman Beylik", []), (ERETNA, "Eretnids", ["Trebizond"]), (KARAMAN, "Karamanids", []), (CANDAR, "Candarids", []), (DULKADIR, "Dulkadirids", []),
    (CILICIA_1347, "Armenian Kingdom of Cilicia", []), (CHOBANIDS, "Chobanids", ["Shirvan", "Georgia", "Trebizond", "Eretnids"]),
    (rect(25.8, 38.9, 26.65, 39.45), "Byzantine Empire", []),  # Lesbos, until 1355
    ([(41.4, 41.4), (41.6, 41.9), (43.6, 41.9), (43.6, 41.1)], "Georgia", []), (HISTIAEA, "Venice", []), (rect(12.0, 45.05, 12.4, 45.3), "Venice", ["Padua"]), (INJUIDS, "Injuids", []), (MUZAFFARIDS, "Muzaffarids", []),
)]
# 1400: Gian Galeazzo Visconti had taken Verona and Vicenza in 1387; the Carrara were back in Padua from 1390
ASSIGN += [
    ((1400,), [(9.4, 45.4), (9.4, 46.2), (10.2, 46.3), (10.6, 46.1), (10.8, 45.88), (11.2, 45.8), (11.6, 46.1), (12.3, 46.4), (12.35, 46.1), (11.9, 45.88), (11.75, 45.6), (11.5, 45.35), (11.35, 45.1), (10.95, 45.15),
               (10.6, 45.3), (9.9, 45.3)], "Milan", ["Mantua", "Venice", "Ferrara and Modena"]),
    ((1400,), [(11.5, 45.35), (11.72, 45.58), (12.0, 45.5), (12.12, 45.3), (12.05, 45.15), (11.6, 45.1), (11.4, 45.2)], "Padua", ["Venice"]),
    ((1400,), PRUSSIA, "Teutonic Knights", []),
    ((1400,), TVER, "Rus Principalities", []), ((1279, 1300, 1400, 1453), HISTIAEA, "Venice", []), ((1400,), rect(12.0, 45.05, 12.4, 45.3), "Venice", ["Padua"]),
    ((1400,), [(33.4, 53.6), (35.5, 53.7), (36.6, 53.1), (36.6, 52.0), (33.4, 52.0)], "Poland-Lithuania", []),  # Bryansk
]
# the duchy of Naxos, Venetian lords from 1207; the sultan's tributary from 1537
for y in (1279, 1300, 1347, 1400, 1453, 1492, 1500, 1530):
    subject(y, "Venice", ["Duchy of the Archipelago"])
    ASSIGN.append(((y,), CYCLADES, "Duchy of the Archipelago", []))

CUT += [
    ((1453,), "Ottoman Empire", [(33.95, 36.0), (34.15, 37.15), (35.3, 37.6), (36.4, 38.05), (36.6, 37.2), (36.0, 36.0)], "Mamluke Sultanate"),
    ((1453,), "Grand Duchy of Moscow", rect(26.0, 58.4, 35.8, 72.0), "Novgorod"),
    ((1453,), "Ottoman Empire", rect(20.4, 44.72, 21.6, 45.2), "Imperial Hungary"),
    ((1453,), "Ottoman Empire", [(18.8, 44.2), (18.9, 44.9), (19.9, 44.75), (19.8, 44.2)], "Serbia"),
    *[((1453, 1492, 1500), "Ottoman Empire", [(20.8, 45.4), (21.1, 44.8), (21.6, 44.7), (22.4, 44.6), (22.45, 45.05), (23.0, 45.42), (24.5, 45.57), (25.8, 45.47), (26.8, 45.7), (26.8, 46.6), (21.0, 46.6)],
       "Imperial Hungary")],  # the south of Transylvania and the Banat, with Sibiu and Brașov
]
CUT.append(((1453, 1492, 1500), "Emirate of the White Sheep Turks", rect(44.5, 41.75, 49.5, 45.0), None))  # Dagestan

# --- 1453: after the fall of Constantinople in May and of Bordeaux in October
called(1453, {"Wattasid Caliphate": "Morocco", "Castille": "Castile", "Astrakhan Khanate": "Golden Horde", "Emirate of the White Sheep Turks": "Black Sheep Turks", "White Horde": "Uzbek Khanate"})
subject(1453, "", ["Crimean Khanate"]), subject(1453, "Aragón", ["Naples"]), subject(1453, "Imperial Hungary", ["Ragusa"])
subject(1453, "Ottoman Empire", ["Serbia", "Duchy of Athens"]), subject(1453, "Mamluke Sultanate", ["Dulkadirids", "Cyprus"])
REASSIGN += [(1453, "Castile", "Granada", 1400), (1453, "Grand Duchy of Moscow", "Novgorod", 1400), (1453, "Grand Duchy of Moscow", "Siberians", 1400)]
LOW_COUNTRIES_1453 = [(1.3, 50.35), (1.55, 50.0), (2.2, 49.75), (3.0, 49.75), (3.5, 49.8), (4.1, 49.75), (4.9, 49.75), (5.0, 50.1), (5.1, 50.55), (4.95, 50.85), (5.4, 50.95), (5.75, 51.3), (5.9, 51.6), (5.5, 51.82),
                      (4.95, 51.88), (4.85, 52.2), (5.3, 52.35), (5.3, 52.9), (4.8, 53.15), (4.2, 52.6), (3.2, 51.7), (2.4, 51.25), (1.5, 51.05)]
LUXEMBOURG_1453 = [(5.0, 50.1), (5.4, 49.6), (6.0, 49.42), (6.45, 49.6), (6.5, 50.0), (6.1, 50.3), (5.7, 50.32), (5.3, 50.3)]
BURGUNDIES = [(3.3, 47.9), (3.9, 48.0), (4.7, 47.95), (5.6, 47.9), (6.1, 47.95), (6.8, 47.85), (7.0, 47.45), (6.4, 46.9), (6.05, 46.4), (5.4, 46.32), (4.9, 46.15), (4.3, 46.2), (3.9, 46.5), (3.9, 47.2), (3.4, 47.5)]
SERBIA_1453 = [(19.35, 44.3), (19.7, 44.6), (20.4, 44.62), (20.75, 44.72), (21.4, 44.75), (22.0, 44.55), (22.3, 44.3), (22.3, 43.8), (22.0, 43.3), (21.9, 42.9), (21.6, 42.5), (20.9, 42.5), (20.6, 42.8),
               (20.3, 43.1), (19.9, 43.5), (19.5, 43.9)]
BOSNIA_1453 = [(16.0, 44.9), (17.0, 45.1), (18.0, 45.05), (18.8, 44.85), (19.2, 44.5), (19.5, 43.9), (19.9, 43.5), (19.4, 43.2), (19.0, 42.8), (18.6, 42.4), (18.3, 42.65), (17.6, 42.9), (17.15, 43.05), (17.1, 43.3), (16.7, 43.6),
               (16.3, 44.1), (16.0, 44.5)]  # with Herzegovina
ALBANIA_1453 = [(19.5, 41.9), (20.0, 42.1), (20.4, 41.9), (20.6, 41.4), (20.5, 41.0), (20.1, 40.78), (19.7, 40.9), (19.2, 40.9), (19.1, 41.6)]  # Skanderbeg and the League of Lezhë
VENETIAN_ALBANIA = [(18.6, 42.35), (19.1, 42.6), (19.6, 42.3), (19.85, 42.0), (19.7, 41.7), (19.55, 41.5), (19.6, 41.25), (19.2, 41.2), (18.9, 41.8)]  # Scutari, Lezhë, Durazzo
MOREA = [(20.98, 38.2), (21.7, 38.34), (22.2, 38.33), (22.95, 38.0), (23.2, 37.85), (23.6, 37.2), (23.3, 36.2), (21.4, 36.4)]
KARAMAN_1453 = [(31.6, 37.4), (31.6, 38.4), (32.4, 39.0), (33.6, 39.1), (34.6, 38.95), (35.8, 38.95), (36.2, 38.4), (36.1, 37.9), (35.4, 37.4), (34.5, 37.1), (34.2, 36.8), (34.1, 36.0), (32.6, 35.9), (32.3, 36.4), (31.9, 36.9)]
AQ_QOYUNLU_1453 = [(38.4, 36.9), (38.2, 37.6), (38.6, 38.3), (38.4, 39.2), (38.4, 40.4), (39.5, 40.8), (40.6, 40.7), (40.7, 39.8), (40.9, 38.9), (41.6, 38.2), (41.7, 37.4), (41.0, 36.9), (39.5, 36.5)]
ASSIGN += [((1453,), ring, name, keep) for ring, name, keep in (
    (PROVENCE, "Holy Roman Empire", ["Savoy", "Genoa"]),  # René of Anjou's, until 1481
    (LOW_COUNTRIES_1453, "Burgundian State", ["England"]), (LUXEMBOURG_1453, "Burgundian State", []), (BURGUNDIES, "Burgundian State", ["Savoy", "Swiss Confederation"]), (CALAIS, "England", []),
    (PRUSSIA, "Teutonic Knights", []), (rect(-3.7, 58.7, -0.5, 61.0), "Denmark-Norway", []),  # Orkney and Shetland, pledged to Scotland in 1468-1469
    (TVER, "Principality of Tver", []),
    (SERBIA_1453, "Serbia", []), (BOSNIA_1453, "Bosnia", ["Venice", "Ragusa"]), (ALBANIA_1453, "Albania", []), (VENETIAN_ALBANIA, "Venice", []),
    (MOREA, "Despotate of the Morea", []), ([(22.6, 37.5), (22.7, 37.75), (22.95, 37.65), (23.1, 37.35), (22.8, 37.42)], "Venice", []),  # Argos and Nauplia
    ([(21.5, 36.6), (21.6, 36.97), (21.98, 36.97), (22.1, 36.7), (21.85, 36.55)], "Venice", []),  # Modon and Coron
    ([(22.3, 38.35), (22.5, 38.75), (23.3, 38.75), (24.3, 38.2), (24.3, 37.5), (23.4, 37.8), (23.0, 38.05)], "Duchy of Athens", []), (EUBOEA, "Venice", []),
    (rect(20.2, 37.6, 20.9, 38.5), "Naples", []),  # Cephalonia and Zante, under the Tocco
    (rect(25.8, 38.9, 26.65, 39.45), "Genoa", []), (rect(25.8, 38.1, 26.2, 38.65), "Genoa", []),  # Lesbos and Chios
    (CANDAR, "Candarids", []), (KARAMAN_1453, "Karamanids", ["Mamluke Sultanate"]), (DULKADIR, "Dulkadirids", []), (CYPRUS, "Cyprus", []),
    ([(38.2, 41.6), (38.3, 40.75), (39.2, 40.45), (40.5, 40.6), (41.4, 41.2), (41.6, 41.6)], "Trebizond", []),
    ([(40.4, 40.4), (40.5, 40.6), (41.4, 41.2), (41.7, 41.7), (41.9, 40.8), (41.0, 39.5)], "Black Sheep Turks", ["Trebizond", "Georgia"]),
    ([(28.15, 45.42), (28.2, 46.2), (30.0, 46.6), (30.7, 46.5), (30.3, 45.9), (29.8, 45.1), (28.8, 45.25)], "Moldova", []),  # Chilia and Akkerman
    ([(30.0, 46.6), (30.8, 47.8), (32.4, 47.4), (32.0, 46.3), (30.7, 46.2)], "Poland-Lithuania", ["Crimean Khanate"]), (AQ_QOYUNLU_1453, "Emirate of the White Sheep Turks", ["Trebizond"]),
    (rect(-5.6, 35.75, -5.2, 35.95), "Portugal", []),  # Ceuta
    ([(33.4, 44.3), (33.4, 44.65), (34.2, 44.72), (34.9, 44.95), (35.35, 45.2), (35.8, 45.1), (35.4, 44.6)], "Genoa", []),  # Caffa and the coast to Cembalo, until 1475
)]

# --- after a second reader had gone over these six maps: faults they share with their neighbours are corrected in all of them
S_POLAND = [(14.0, 49.5), (14.0, 51.7), (17.5, 51.8), (19.2, 51.2), (21.3, 50.8), (21.6, 49.2), (18.0, 49.0)]  # La Tène until the 2nd century BC, then Przeworsk
W_OF_BUG = [(13.0, 49.0), (13.0, 55.5), (18.9, 55.0), (19.3, 54.3), (20.6, 53.2), (23.2, 52.3), (23.8, 51.0), (22.0, 49.0)]
S_SCANDINAVIA = [(4.0, 57.6), (4.0, 61.5), (12.0, 61.5), (17.5, 61.0), (20.0, 59.7), (19.5, 56.5), (15.6, 54.4), (12.0, 54.4), (10.75, 54.6), (10.95, 56.0), (11.0, 57.8), (8.0, 57.7)]
GALATIA = [(30.9, 40.2), (32.2, 40.8), (33.2, 40.7), (34.9, 40.4), (35.4, 39.6), (34.2, 39.15), (32.6, 38.9), (31.2, 39.1)]
BITHYNIA = [(28.6, 40.25), (28.6, 41.8), (32.3, 41.9), (32.2, 40.8), (30.9, 40.2), (30.0, 39.8)]
PONTUS_200 = [(34.6, 42.4), (34.6, 41.0), (33.9, 40.6), (34.9, 40.4), (35.5, 39.9), (37.2, 39.9), (38.9, 40.2), (38.9, 41.6)]
CAPPADOCIA = [(33.4, 38.1), (33.7, 39.0), (34.2, 39.15), (35.4, 39.6), (35.5, 39.9), (37.2, 39.9), (38.8, 39.8), (39.0, 38.1), (37.2, 37.2), (34.6, 37.2)]
COLCHIS = [(41.7, 41.4), (40.0, 43.2), (41.4, 43.4), (42.9, 42.9), (43.5, 42.2), (42.9, 41.7), (42.3, 41.5)]
AGRI_DECUMATES = [(7.58, 47.58), (8.5, 47.6), (9.0, 47.68), (9.55, 47.55), (9.98, 47.6), (10.05, 48.4), (10.4, 48.55), (10.4, 49.3), (8.42, 49.3), (8.25, 48.95), (7.8, 48.5), (7.58, 48.1)]  # given up about 260
JUTLAND = [(8.0, 54.95), (8.0, 57.9), (10.8, 57.9), (11.0, 56.2), (10.9, 54.7)]
CARANTANIA = [(12.7, 46.6), (13.1, 47.4), (14.6, 47.75), (15.9, 47.4), (15.9, 46.7), (14.9, 46.4), (13.7, 46.45)]
SERBIA_1095 = [(16.6, 44.3), (16.6, 45.15), (18.0, 45.1), (19.0, 44.9), (19.4, 44.3), (20.2, 43.9), (20.8, 43.4), (20.75, 42.95), (20.2, 42.5), (19.9, 42.3), (19.4, 41.95), (18.9, 42.0), (18.4, 42.6), (18.5, 43.5)]  # Duklja with Raška
NAPLES_1095 = [(13.7, 40.9), (14.0, 40.98), (14.3, 41.02), (14.5, 40.88), (14.4, 40.68), (13.7, 40.5)]
CAPUA = [(13.3, 41.1), (13.7, 41.6), (14.4, 41.65), (14.65, 41.2), (14.5, 40.95), (14.3, 41.02), (14.0, 40.98), (13.8, 40.9)]
E_ARRAN = [(45.9, 39.7), (45.7, 40.75), (46.4, 41.05), (47.0, 41.0), (48.6, 40.2), (48.6, 39.5), (47.0, 39.5)]  # Ganja and Barda
REASSIGN += [(y, None, "Germanic tribes", -400, S_SCANDINAVIA) for y in (-300, -100)]
CUT += [
    ((-300, -218, -200), "Baltic tribes", S_POLAND, "La Tène culture"), ((-100,), "Baltic tribes", W_OF_BUG, "Germanic tribes"),
    ((-218, -200), "Norsemen", EVERYWHERE, "Germanic tribes"), ((-218, -200), "Celts", rect(-10.0, 36.0, -1.0, 44.0), "Iberian peoples"),
    ((-300,), "La Tène culture", [(9.8, 44.05), (10.6, 44.2), (11.4, 44.1), (12.2, 43.8), (12.2, 42.8), (10.0, 42.8)], "Etrurians"), ((-300,), "Etrurians", [(7.5, 44.0), (7.5, 45.6), (12.5, 45.6), (12.5, 44.0), (11.4, 44.1), (10.6, 44.2), (9.8, 44.05)], "La Tène culture"),
    ((-218, -200), "Scythians", rect(45.8, 38.0, 52.0, 42.4), "Caucasian Albania"), ((-218, -200), "Scythians", COLCHIS, "Colchis"), ((-218, -200), "minor states", COLCHIS, "Colchis"), ((-300,), None, COLCHIS, "Colchis"),
    ((-218, -200), "Scythians", rect(39.0, 40.0, 70.0, 60.0), "Sarmates"),  # they had crossed the Don by the 3rd century BC
    *[((-218, -200, -100), "minor states", ring, name) for ring, name in ((GALATIA, "Galatians"), (BITHYNIA, "Bithynia"), (CAPPADOCIA, "Cappadocia"))], ((-218, -200), "minor states", PONTUS_200, "Kingdom of Pontus"),
    ((-200,), None, rect(-7.3, 37.0, -6.4, 37.6), "Iberian peoples"), ((-100,), "minor states", rect(38.3, 39.2, 39.4, 39.95), "Kingdom of Pontus"),
    ((-200,), "Kingdom of Gala", EVERYWHERE, "Numidia"),  # Masinissa's; Gala had died about 206
    *[(ys, n, AGRI_DECUMATES, to) for ys, n, to in (((300,), "Roman Empire", None), ((378,), "Roman Empire", "Alamans"), ((400,), "Western Roman Empire", "Alamans"))],
    *[(ys, n, rect(-12.0, 30.0, -2.2, 34.95), None) for ys, n in (((300, 378), "Roman Empire"), ((400,), "Western Roman Empire"))], ((117, 200), "Roman Empire", rect(-12.0, 30.0, -6.6, 33.85), None),
    ((378, 400), "Burgundians", rect(7.5, 49.0, 9.1, 50.4), "Alamans"),  # Macrian's Bucinobantes, opposite Mainz
    *[((378, 400), n, LAZICA, "Lazica") for n in (None, "Kingdom of Iberia", "Sasanian Empire")],
    ((751,), "Al-Andalus", rect(-9.6, 42.2, -7.0, 43.5), "Asturias"),  # Galicia, taken by Alfonso I
    ((751,), "Al-Andalus", [(-9.5, 40.9), (-9.5, 43.2), (-4.0, 43.2), (-3.4, 42.5), (-4.2, 41.6), (-6.2, 41.3)], None),  # the empty march of the Duero after the Berber garrisons had gone
    ((751,), "Byzantine Empire", [(34.85, 36.4), (34.8, 37.05), (35.2, 37.5), (36.6, 37.8), (36.6, 36.4)], "Abbasid Caliphate"),  # Adana and Mopsuestia
    ((700, 751), "Balts", ESTONIA, "Ests"), ((800,), "Baltic tribes", ESTONIA, "Ests"), ((900,), "Baltic tribes", ESTONIA, "Chuds"),
    *[((751,), n, CARANTANIA, "Carantania") for n in ("Slavs", "Avars")], ((700, 751), None, JUTLAND, "Danes"), ((700, 751), "Severians", rect(26.0, 48.0, 30.6, 53.0), "Slavonic tribes"),
    ((1095, 1100), "Navarre", [(-4.0, 42.0), (-4.0, 43.7), (-2.35, 43.7), (-2.2, 43.0), (-2.1, 42.5), (-1.9, 42.0)], "León and Castile"),  # Biscay, Álava and La Rioja, since 1076
    ((1095, 1100), "Almoravid dynasty", [(-1.8, 39.75), (-1.75, 40.6), (0.6, 40.8), (0.8, 40.3), (0.2, 39.6), (-0.9, 39.5)], "Principality of Valencia"),  # Alpuente and the coast to Peñíscola
    *[((1095, 1100), n, E_ARRAN, "Seljuk Empire") for n in ("Tashir", "Arran", "Kakheti-Hereti")], ((1000,), "Alans", rect(45.5, 39.8, 47.6, 41.1), "Arran"),
    ((1095,), "Norway", rect(-8.2, 53.9, -4.2, 58.7), "Kingdom of the Isles"),  # Magnus Barefoot came in 1098
    ((1347,), "Savoy", rect(6.6, 43.3, 7.65, 44.3), "Holy Roman Empire"), ((1347,), "Chobanids", rect(40.3, 39.3, 42.3, 40.6), "Eretnids"),
    *[((1347,), n, [(-5.95, 35.95), (-5.7, 36.9), (-5.0, 36.9), (-5.05, 36.3), (-5.2, 35.95)], "Morocco") for n in ("Granada", "Castile")],  # Algeciras fell to Castile in 1344; see below
    *[((y,), "Navarre", [(-3.2, 42.0), (-3.2, 42.62), (-2.4, 42.5), (-2.0, 42.3), (-1.9, 41.9)], n) for y, n in ((1347, "Castile"), (1400, "Castile"), (1453, "Castile"), (1492, "Castille"), (1500, "Castille"))],  # Logroño
]
ASSIGN += [
    ((-218,), [(34.8, 32.72), (35.35, 32.72), (35.6, 33.3), (35.45, 33.5), (35.0, 33.5)], "Seleucid Kingdom", []),  # Tyre and Ptolemais, handed over by Theodotus in 219
    ((1095, 1100), SERBIA_1095, "Serbia", ["Kingdom of Hungary", "Hungary", "Croatia"]), ((1095, 1100), NAPLES_1095, "Duchy of Naples", []), ((1095, 1100), CAPUA, "Principality of Capua", ["Papal States"]),
    ((1000, 1095, 1100, 1187, 1200, 1279, 1300), RAGUSA, "Ragusa", []),
    ((1347,), [(-5.6, 35.98), (-5.62, 36.22), (-5.42, 36.3), (-5.4, 36.0)], "Castile", []),  # Algeciras and Tarifa
    ((1347,), [(35.2, 44.9), (35.2, 45.12), (35.6, 45.2), (35.6, 44.9)], "Genoa", []), ((1400,), [(33.4, 44.3), (33.4, 44.57), (33.9, 44.52), (34.45, 44.74), (34.9, 44.95), (35.35, 45.2), (35.8, 45.1), (35.4, 44.6)], "Genoa", []),
    ((1453, 1492, 1500), [(11.95, 44.27), (11.95, 44.62), (12.6, 44.65), (12.6, 44.2), (12.25, 44.2)], "Venice", []),  # Ravenna, from 1441 to 1509
    ((1347,), [(10.35, 44.35), (10.4, 44.92), (10.72, 44.96), (10.78, 44.4)], "Mantua", []),  # Reggio, the Gonzaga's from 1335 to 1371
    ((1453,), [(33.55, 44.56), (33.62, 44.85), (34.1, 44.82), (34.45, 44.72), (34.3, 44.6), (33.9, 44.5)], "Principality of Theodoro", []),
]
for y in (-218, -200):
    subject(y, "", ["Bosporan Kingdom"])
subject(378, "Roman Empire", ["Lazica"]), subject(400, "Eastern Roman Empire", ["Lazica"]), subject(751, "Frankish Kingdom", ["Carantania"]), subject(1095, "", ["Kingdom of the Isles"])
for y, lord in ((1000, "Byzantine Empire"), (1095, "Byzantine Empire"), (1100, "Byzantine Empire"), (1187, "Sicily"), (1200, "Byzantine Empire"), (1279, "Venice"), (1300, "Venice"), (1347, "Venice")):
    subject(y, lord, ["Ragusa"])
subject(1347, "Sicily", ["Duchy of Athens"])  # the Catalan duchies of the house of Aragon in Sicily
PEOPLES |= {"Galatians"}

# ---------------------------------------------------------------------------------------------------------------------------
# 600 BC, 146 BC, 70, 271, 451, 843 and 1212: years whose stories were told on borders fifty years or more away from them. Each takes
# over every correction made above to its base layer.
for year, base, skip in ((-600, -700, ()), (-146, -100, ()), (70, 100, ()), (271, 300, ()), (451, 476, ()), (843, 800, ()), (1212, 1200, ("Almoravid dynasty",))):
    like(year, base, skip)


def without(year, area):
    """Take the year out of the ASSIGN rows for that area."""
    ASSIGN[:] = [(tuple(y for y in ys if y != year) if ring == area else ys, ring, to, keep) for ys, ring, to, keep in ASSIGN]


# --- 600 BC: Assyria gone since 609; Nebuchadnezzar in Syria, Alyattes in Lydia, Necho II in Egypt; Greek towns from Gaul to the Black Sea
called(-600, {"Assyria": "Neo-Babylonian Empire", "Babylonia": "Neo-Babylonian Empire", "Phrygians": "Lydia", "Medes": "Median Kingdom", "Cimerians": "Scythians",
              "Proto-Scythian culture": "Scythians", "Arameans": "Arabian pastoral nomads"})
subject(-600, "Neo-Babylonian Empire", ["Kingdom of Judah"])  # a vassal that rebelled about now; Jerusalem was taken in 597
COLONIES_600 = [
    [(4.95, 43.1), (4.95, 43.5), (5.9, 43.45), (5.9, 42.95)],  # Massalia
    [(21.0, 32.35), (20.9, 32.9), (21.8, 33.1), (22.7, 32.95), (22.6, 32.45)],  # Cyrene
    [(13.9, 36.9), (14.0, 37.3), (15.0, 37.6), (15.6, 37.0), (15.0, 36.5)], [(12.7, 37.45), (12.75, 37.72), (13.15, 37.7), (13.15, 37.35)],  # Gela, Selinus
    [(13.65, 37.85), (13.65, 38.1), (14.05, 38.1), (14.05, 37.85)],  # Himera
    [(23.15, 40.1), (23.2, 40.5), (24.1, 40.45), (24.5, 40.1), (24.1, 39.85), (23.4, 39.85)], [(19.2, 41.1), (19.2, 41.5), (19.75, 41.5), (19.75, 41.1)],  # Chalcidice, Epidamnus
    [(28.6, 40.8), (28.7, 41.25), (29.3, 41.25), (29.35, 40.75)], [(27.35, 42.25), (27.35, 42.6), (27.95, 42.6), (27.95, 42.25)],  # Byzantium and Chalcedon, Apollonia
    [(28.3, 44.25), (28.4, 44.75), (29.1, 44.75), (29.0, 44.2)], [(31.4, 46.45), (31.4, 46.95), (32.15, 46.95), (32.2, 46.45)],  # Istros, Olbia
    [(34.7, 41.75), (34.8, 42.2), (35.45, 42.1), (35.4, 41.65)], [(39.35, 40.8), (39.35, 41.2), (40.1, 41.15), (40.1, 40.75)],  # Sinope, Trapezus
]
CUT += [
    ((-600,), "Neo-Hittite states", [(32.7, 35.8), (33.1, 37.15), (34.6, 37.6), (36.2, 37.75), (37.0, 37.1), (36.4, 35.8)], "Cilicia"),
    ((-600,), "Neo-Hittite states", [(30.0, 37.4), (32.2, 37.7), (33.3, 38.4), (33.5, 39.3), (34.0, 40.2), (33.5, 40.7), (30.0, 41.2)], "Lydia"),  # as far as the Halys
    ((-600,), "Neo-Hittite states", EVERYWHERE, None),
    ((-600,), "Lydia", rect(27.0, 35.8, 33.0, 37.35), None),  # Lycia and Pamphylia
    ((-600,), "Neo-Babylonian Empire", [(41.6, 38.6), (42.0, 37.5), (43.6, 37.15), (44.6, 36.3), (45.3, 35.3), (46.6, 34.4), (47.5, 38.6)], "Median Kingdom"),  # the mountains
]
ASSIGN += [
    ((-600,), [(43.4, 32.5), (43.7, 33.6), (45.4, 34.2), (46.4, 33.2), (47.4, 32.2), (47.9, 31.2), (48.6, 30.3), (48.3, 29.8), (47.2, 30.1), (45.6, 30.4), (44.3, 31.3)],
     "Neo-Babylonian Empire", ["Elam"]),  # Uruk, Ur and the sea
    ((-600,), [(9.6, 36.55), (9.7, 37.4), (11.2, 37.15), (10.9, 36.4)], "Carthage", []),
    *[((-600,), ring, "Greek city-states", []) for ring in COLONIES_600],
]

# --- 146 BC: Carthage and Corinth destroyed; Viriathus in Spain; Pergamon still a kingdom, Mesopotamia still Seleucid
without(-146, [(0.5, 42.3), (0.8, 43.6), (1.6, 44.1), (3.5, 44.3), (4.6, 45.6), (5.9, 46.2), (7.0, 45.9), (8.0, 44.5), (7.8, 43.2), (6.0, 42.3)])  # Narbonensis
called(-146, {"Kushan Empire": "Bactria", "Judea": "Seleucid Kingdom"})  # Judaea free from 142
subject(-146, "", ["Bactria"])
CUT += [
    ((-146,), "Roman Republic", [(-0.5, 42.75), (0.7, 42.7), (2.2, 42.42), (3.4, 42.4), (4.0, 42.0), (7.55, 43.0), (7.6, 44.0), (6.95, 45.0), (6.9, 46.8), (-0.5, 46.8)], "La Tène culture"),
    ((-146,), "Roman Republic", [(-10.0, 37.3), (-7.6, 37.4), (-6.3, 38.3), (-5.6, 39.6), (-4.4, 40.6), (-3.0, 41.2), (-2.0, 41.45), (-1.7, 42.2), (-1.9, 42.8), (-2.0, 44.2), (-10.0, 44.2)],
     "Iberian peoples"),  # Lusitanians, Celtiberians of Numantia, the north-west
    # Lesbos, Chios and Samos; Caria, Lycia and Rhodes
    *[((-146,), "Roman Republic", ring, "Greek city-states") for ring in ([(25.4, 37.5), (25.4, 39.5), (26.3, 39.5), (26.62, 39.15), (26.6, 38.9), (26.15, 38.65), (26.2, 38.2), (26.9, 37.85), (27.08, 37.7), (27.0, 37.5)],
                                                                      [(26.0, 35.7), (26.0, 37.4), (27.2, 37.6), (28.2, 37.85), (29.1, 37.3), (29.7, 36.95), (30.6, 36.9), (30.6, 35.7)])],
    ((-1,), "Judea", rect(36.75, 31.0, 39.0, 34.0), None),  # desert
    ((-146,), "Roman Republic", rect(1.0, 38.5, 4.5, 40.2), None),  # the Balearic Islands, taken in 123
    ((-146,), "Roman Republic", rect(32.0, 35.8, 36.5, 37.6), "Seleucid Kingdom"),  # Cilicia
    ((-146,), "Roman Republic", rect(26.1, 36.0, 33.5, 41.0), "Pergamon"),
    ((-146,), "Kingdom of Pontus", [(40.6, 41.2), (40.0, 44.0), (44.5, 43.6), (43.8, 41.3), (41.6, 41.2)], "Colchis"),
    ((-146,), "Parthia", [(36.0, 39.0), (42.5, 38.6), (44.6, 37.0), (45.6, 35.6), (46.6, 34.4), (47.9, 33.4), (49.4, 32.6), (50.2, 31.5), (51.0, 30.2), (51.5, 28.5), (51.0, 24.0), (36.0, 24.0)],
     "Seleucid Kingdom"),  # Babylonia until 141
]
ASSIGN += [
    ((-146,), [(3.0, 43.0), (3.3, 43.4), (4.6, 43.75), (5.6, 43.65), (6.6, 43.6), (7.4, 43.85), (7.5, 43.5), (6.0, 42.8)], "Greek city-states", []),  # Massalia and its towns
    *[((-146,), ring, "La Tène culture", ["Roman Republic", "Greek city-states"]) for ring in ([(6.3, 43.7), (6.3, 44.7), (7.3, 44.7), (7.6, 43.9), (7.4, 43.8)],
                                                                                              [(2.0, 42.8), (2.2, 43.6), (3.3, 44.0), (3.5, 43.45), (3.0, 42.8)])],
    ((-146,), [(21.8, 41.9), (21.8, 43.8), (22.1, 43.8), (23.1, 41.9)], "Illyrians", ["Roman Republic", "Odrysian Kingdom"]),  # the Dardanians
    ((-146,), [(27.0, 35.8), (27.0, 37.4), (28.2, 37.85), (29.1, 37.3), (29.7, 36.95), (30.6, 36.9), (30.6, 35.8)], "Greek city-states", []),
]

# --- 70: Vespasian's first full year; no Roman yet beyond the Rhine, the Severn or the Humber
without(70, AGRI_117)
subject(70, "Roman Empire", ["Commagene"])  # annexed in 72
CUT += [
    ((70,), "Roman Empire", [(-3.7, 53.35), (-2.9, 53.3), (-2.2, 53.25), (-1.6, 53.3), (-0.9, 53.6), (-0.3, 53.68), (0.5, 53.5), (0.5, 55.4), (-4.0, 55.4)], "Brigantes"),
    ((70,), "Roman Empire", [(-6.0, 51.3), (-3.6, 51.3), (-2.75, 51.55), (-2.85, 52.2), (-2.9, 52.9), (-2.9, 53.5), (-6.0, 53.6)], None),  # Silures, Ordovices
    ((70,), "Roman Empire", [*TAUNUS[:1], (7.6, 50.4), (8.25, 50.03), (8.35, 49.8), (8.45, 49.4), (8.3, 49.0), (7.85, 48.5), (7.6, 47.9), (7.62, 47.6), (8.6, 47.6), (9.3, 47.55), (9.8, 47.6),
                             (10.0, 48.1), (10.3, 48.5), (10.9, 48.72), (11.6, 48.78), (12.1, 49.02), (12.1, 49.6), (9.0, 51.0), (7.3, 50.9)], None),
]
ASSIGN += [((-1,), [(34.45, 31.2), (34.55, 31.6), (34.4, 32.0), (34.6, 32.6), (34.95, 32.6), (35.1, 32.9), (35.25, 33.1), (35.7, 33.2), (36.5, 33.2),
                    (36.85, 32.85), (36.3, 32.7), (35.75, 32.7), (35.45, 32.35), (35.75, 32.2), (35.75, 31.6), (35.4, 30.95)], "Judea", [])]  # the lands of Herod's three sons, round the Decapolis
ASSIGN += [((-1, 70, 100), [(35.3, 30.6), (35.6, 31.0), (35.7, 31.7), (36.05, 31.9), (36.1, 32.4), (36.35, 32.75), (36.9, 32.7), (37.6, 32.1),
                                (37.6, 31.0), (37.0, 30.2), (36.0, 30.4)], "Nabatean Kingdom", [])]  # Moab and Bostra, until 106
ASSIGN += [((70,), [(37.1, 37.15), (37.2, 37.9), (38.2, 38.1), (39.0, 37.75), (38.4, 37.3)], "Commagene", [])]

# --- 271: an empire in three. Tetricus in Gaul, Zenobia in the East, Aurelian between them; Spain and the lands east of the Rhône had come back in 269
subject(271, "Sasanian Empire", ["Armenia", "Kingdom of Iberia", "Caucasian Albania"])  # as Shapur's inscription lists them
without(271, RHINE_BANK)
CUT += [
    ((271,), "Roman Empire", [(-8.0, 48.0), (-2.6, 45.5), (-1.9, 43.35), (-1.4, 43.05), (-0.7, 42.85), (0.7, 42.7), (1.6, 42.6), (3.4, 42.4), (4.0, 42.8), (4.75, 43.2), (4.8, 45.0), (5.3, 45.7),
                              (6.1, 46.2), (6.9, 47.0), (7.6, 47.5), (9.0, 48.5), (9.0, 54.0), (2.0, 56.5), (-8.0, 56.5)], "Gallic Empire"),
    ((271,), "Roman Empire", [(24.9, 24.0), (24.9, 33.0), (31.5, 33.2), (34.8, 33.9), (34.9, 35.95), (30.7, 35.9), (31.0, 37.0), (31.9, 38.3), (31.6, 39.6), (32.1, 40.35), (33.6, 40.6),
                              (35.2, 40.3), (37.0, 40.0), (39.0, 39.7), (41.5, 39.6), (46.0, 38.0), (46.0, 24.0)], "Palmyrene Empire"),
]
ASSIGN += [((271,), RHINE_BANK, "Gallic Empire", [])]

# --- 451: Attila in Gaul. The Vandals hold only what the treaty of 442 gave them; the Suebi most of Spain
called(451, {"Kingdom of Odoacer": "Western Roman Empire", "Domain of Soissons": "Western Roman Empire"})
subject(451, "Hunnic Empire", ["Gepids"])
ROMAN_GAUL = [(-2.6, 43.35), (-1.4, 43.0), (1.6, 42.4), (3.5, 42.3), (7.6, 43.2), (7.7, 45.0), (7.0, 46.2), (7.6, 47.6), (6.9, 48.6), (7.1, 49.3), (7.3, 50.2), (6.0, 50.3), (4.9, 50.1),
              (3.3, 50.0), (2.4, 50.0), (1.2, 50.2), (-2.6, 50.4)]
VISIGOTHS_451 = [(-2.2, 43.3), (-1.4, 43.0), (0.5, 42.65), (1.6, 42.6), (2.2, 43.2), (2.1, 44.1), (1.4, 44.9), (0.9, 45.7), (0.8, 46.5), (0.0, 47.0), (-1.0, 47.2), (-2.8, 47.1), (-2.8, 44.0)]
HUNS_451 = [(16.4, 48.25), (16.2, 47.5), (15.9, 46.6), (16.7, 46.0), (17.2, 45.3), (18.4, 44.85), (19.4, 44.75), (20.4, 44.75), (21.0, 44.8), (22.4, 44.6), (22.9, 43.87), (24.4, 43.72),
            (25.6, 43.63), (26.8, 44.08), (27.9, 44.15), (28.1, 45.4), (29.7, 45.3), (30.7, 46.0), (32.4, 45.2), (33.4, 45.2), (35.0, 45.6), (36.8, 46.5), (39.5, 46.9), (44.0, 46.8), (47.2, 46.0),
            (48.6, 47.0), (47.0, 49.5), (42.0, 50.6), (36.0, 50.8), (30.0, 50.4), (25.0, 50.4), (20.0, 50.4), (16.5, 50.5), (14.3, 50.3), (14.0, 49.3), (15.0, 48.6)]
CUT += [
    ((451,), "Vandals", rect(0.5, 38.3, 10.0, 43.5), "Western Roman Empire"),  # Sardinia, Corsica and the Balearics, taken after 455
    ((451,), "Vandals", rect(-3.0, 30.0, 7.1, 38.0), "Western Roman Empire"), ((451,), "Vandals", rect(11.0, 28.0, 20.0, 33.6), "Western Roman Empire"),
    ((451,), "Anglo-Saxons", rect(-2.0, 52.95, 0.75, 55.8), "Brittonic kingdoms"), ((451,), "Gepids", EVERYWHERE, "Hunnic Empire"),
]
ASSIGN += [
    ((451,), ROMAN_GAUL, "Western Roman Empire", ["Alamans", "Armorica", "Basques"]),
    ((451,), VISIGOTHS_451, "Visigoths", ["Basques", "Armorica"]),
    ((451,), [(5.4, 45.4), (5.4, 46.1), (6.0, 46.9), (6.9, 47.0), (7.5, 46.5), (7.0, 45.9), (6.3, 45.3)], "Burgundians", []),  # Sapaudia, from 443
    ((451,), [(-10.0, 35.9), (-10.0, 44.2), (-5.0, 43.8), (-4.6, 42.4), (-4.4, 41.3), (-3.6, 40.4), (-2.0, 39.5), (-1.5, 38.6), (-0.9, 38.1), (-0.5, 37.4), (-1.5, 36.4), (-5.3, 35.97)],
     "Suebi", ["Basques"]),
    ((451,), [(-4.6, 42.4), (-4.4, 41.3), (-3.6, 40.4), (-2.0, 39.5), (-1.5, 38.6), (-0.9, 38.1), (0.6, 38.4), (3.6, 41.8), (3.3, 42.42), (1.6, 42.5), (0.6, 42.65), (-1.8, 43.2), (-3.4, 43.0)],
     "Western Roman Empire", ["Basques"]),
    ((451,), HUNS_451, "Hunnic Empire", ["Eastern Roman Empire"]),
    ((451,), [(21.0, 47.6), (21.3, 48.4), (22.6, 48.7), (24.2, 48.1), (24.4, 47.2), (23.4, 46.8), (21.8, 47.0)], "Gepids", []),  # the upper Tisza; the plain and Transylvania only after 454
]

# --- 843: the treaty of Verdun
called(843, {"Essex": "Wessex", "Kent": "Wessex", "Picts": "Scotland", "Scots": "Scotland"})  # 825; Kenneth MacAlpin, by tradition in this year
subject(843, "", ["East Anglia", "Wessex"])
subject(843, "Middle Francia", ["Croatian kingdom", "Papal States"])  # the dukes answered to Lothar's Italy; Rome was under the emperor's oversight
VERDUN_WEST = [(3.35, 51.45), (3.75, 51.1), (3.6, 50.75), (3.3, 50.35), (3.1, 50.1), (3.6, 49.95), (4.3, 49.95), (4.75, 49.75), (4.95, 49.3), (5.1, 48.7), (5.4, 48.1), (5.6, 47.7), (5.45, 47.3),
               (5.1, 47.1), (4.95, 46.7), (4.8, 46.3), (4.7, 45.95), (4.25, 45.7), (4.4, 45.2), (4.4, 44.6), (4.15, 44.2), (4.3, 43.9), (4.6, 43.6), (4.7, 43.2), (4.0, 41.0), (-6.0, 41.0),
               (-6.0, 52.0), (2.5, 52.0)]
VERDUN_EAST = [(8.45, 54.2), (8.35, 53.5), (7.9, 53.1), (7.25, 53.0), (7.0, 52.4), (6.75, 51.9), (6.75, 51.4), (6.85, 51.05), (7.15, 50.75), (7.55, 50.4), (7.85, 50.0), (7.7, 49.65), (7.6, 49.25),
               (7.95, 49.0), (8.2, 48.97), (7.85, 48.55), (7.58, 48.0), (7.6, 47.58), (8.2, 47.6), (8.0, 47.25), (7.75, 46.9), (8.1, 46.6), (8.6, 46.5), (9.3, 46.42), (10.1, 46.5), (10.6, 46.5),
               (11.2, 46.5), (12.2, 46.65), (13.5, 46.55), (14.0, 46.2), (14.4, 45.75), (14.9, 45.4), (22.0, 45.0), (22.0, 55.5), (8.45, 55.5)]
CUT += [
    ((843,), "Carolingian Empire", VERDUN_WEST, "West Francia"), ((843,), "Carolingian Empire", VERDUN_EAST, "East Francia"),
    ((843,), "Carolingian Empire", EVERYWHERE, "Middle Francia"),
    ((843,), "Avars", EVERYWHERE, None),
]
ASSIGN += [
    ((843,), [(-2.35, 50.3), (-1.8, 51.65), (-1.2, 51.62), (-0.9, 51.48), (-0.2, 51.48), (0.45, 51.47), (1.6, 51.5), (1.7, 50.6), (-0.5, 50.3)], "Wessex", ["West Francia"]),  # Surrey, Sussex and Kent
    ((843,), [(-6.0, 49.8), (-5.6, 50.6), (-4.6, 50.95), (-4.0, 50.9), (-4.0, 50.0)], "Wessex", []),  # Cornwall, beaten in 838
    ((843,), [(-2.3, 42.55), (-2.0, 43.15), (-1.3, 43.1), (-0.75, 42.85), (-1.0, 42.5), (-1.7, 42.4)], "Navarre", []),
    ((843,), [(16.2, 48.7), (16.0, 49.4), (16.8, 49.9), (17.8, 49.7), (18.6, 49.4), (18.9, 48.6), (18.7, 47.85), (17.6, 47.8), (17.1, 48.0), (16.9, 48.5)], "Great Moravia", []),
    ((843,), [(14.45, 45.2), (15.2, 45.3), (16.4, 45.0), (17.4, 44.3), (17.3, 43.6), (16.6, 43.65), (16.3, 43.6), (15.6, 43.95), (15.2, 44.35), (14.9, 44.7)], "Croatian kingdom", []),
    ((843,), [(19.0, 43.3), (19.2, 44.0), (20.3, 44.2), (21.3, 43.7), (21.4, 42.9), (20.6, 42.75), (19.6, 42.8)], "Serbia", []),
    ((843,), [(19.4, 45.3), (19.5, 44.85), (20.4, 44.3), (21.3, 43.7), (21.4, 42.9), (21.2, 42.2), (20.6, 41.6), (20.7, 41.0), (21.6, 40.95), (22.4, 41.25), (23.4, 41.45), (24.5, 41.6),
              (24.9, 42.2), (26.5, 42.25), (28.0, 42.4), (28.9, 43.5), (30.0, 45.25), (28.6, 45.9), (26.6, 46.0), (24.5, 46.6), (22.4, 46.8), (20.5, 46.6), (20.2, 45.6)], "Danube Bulgars", ["Magyars"]),
    ((843,), [(12.0, 37.3), (12.2, 38.3), (13.9, 38.2), (13.9, 37.6), (14.0, 37.0), (13.2, 37.1)], "Aghlabid Emirate", []),  # western Sicily, landed in 827
    ((843,), CRETE, "Emirate of Crete", []),
]

# --- 1212: Las Navas de Tolosa; the crusaders of 1204 and the Greeks in exile; John has lost Normandy, Anjou and Poitiers
called(1212, {"Shah-Armens": "Ayyubid Sultanate", "Saltukids": "Seljuk Caliphate", "Kara Khitai Khaganate": "Khwarazmian Empire"})
subject(1212, "Kingdom of France", ["Britany"]), subject(1212, "Venice", ["Ragusa"])
subject(1212, "Latin Empire", ["Kingdom of Thessalonica", "Duchy of Athens", "Principality of Achaea", "Duchy of the Archipelago"])
CUT += [
    ((1212,), "Angevin Empire", [(-2.8, 46.8), (-1.0, 46.7), (-0.1, 46.15), (0.5, 45.8), (0.9, 45.2), (1.2, 44.6), (1.8, 44.4), (3.4, 45.0), (3.6, 51.0), (1.6, 51.0), (0.0, 50.1), (-2.8, 50.0)],
     "Kingdom of France"),
    ((1212,), "Almohad Caliphate", [(-5.1, 38.95), (-5.0, 40.2), (-1.5, 40.2), (-1.5, 39.3), (-2.3, 38.65), (-3.4, 38.35), (-4.5, 38.45)], "Castilla"),  # La Mancha, won back that summer
    ((1212,), "Byzantine Empire", rect(24.2, 36.2, 26.1, 38.05), "Duchy of the Archipelago"),
    ((1212,), "Byzantine Empire", rect(29.6, 35.7, 34.0, 37.8), "Seljuk Caliphate"),  # Antalya fell in 1207
    ((1212,), "Byzantine Empire", rect(31.3, 40.2, 43.0, 42.6), "Trebizond"),  # David Komnenos held the coast to Heraclea until 1214
    ((1212,), "Byzantine Empire", CRETE, "Venice"), ((1212,), "Byzantine Empire", EUBOEA, "Venice"),
    ((1212,), "Byzantine Empire", rect(27.4, 35.7, 28.5, 36.6), "Empire of Nicaea"),  # Rhodes, under Leo Gabalas
    ((1212,), "Byzantine Empire", [(25.0, 37.5), (25.0, 40.7), (26.1, 40.2), (28.0, 40.62), (28.7, 40.35), (28.3, 39.9), (27.1, 39.55), (26.55, 39.45), (26.62, 39.1), (26.6, 38.9), (26.15, 38.65),
                                   (26.2, 38.2), (26.9, 37.85), (27.08, 37.7), (27.0, 37.5)], "Latin Empire"),  # the Troad, Lesbos, Chios, Samos
    ((1212,), "Byzantine Empire", [(26.3, 35.9), (26.3, 40.0), (28.0, 40.6), (29.0, 40.72), (29.15, 41.3), (33.0, 42.0), (33.0, 35.9)], "Empire of Nicaea"),
    ((1212,), "Byzantine Empire", [(20.9, 36.2), (20.9, 38.3), (21.9, 38.36), (22.8, 38.05), (23.12, 37.95), (23.7, 37.3), (23.4, 36.0)], "Principality of Achaea"),
    ((1212,), "Byzantine Empire", [(19.0, 42.4), (20.7, 42.4), (20.7, 41.7), (20.9, 41.1), (21.2, 40.2), (21.4, 39.3), (21.7, 38.75), (21.95, 38.3), (20.0, 37.9), (19.0, 39.9)], "Despotate of Epirus"),
    ((1212,), "Byzantine Empire", [(21.7, 38.75), (22.5, 38.88), (23.2, 38.9), (24.6, 38.0), (24.3, 37.3), (23.12, 37.95), (22.8, 38.05), (21.95, 38.3)], "Duchy of Athens"),
    ((1212,), "Byzantine Empire", [(21.4, 39.3), (21.2, 40.2), (20.9, 41.1), (21.6, 41.2), (23.6, 41.45), (24.5, 41.3), (24.75, 40.8), (24.6, 39.5), (23.6, 39.0), (22.5, 38.88), (21.7, 38.75)],
     "Kingdom of Thessalonica"),
    ((1212,), "Byzantine Empire", EVERYWHERE, "Latin Empire"),
]
ASSIGN += [
    ((1212,), [(20.5, 41.15), (20.7, 42.2), (22.4, 42.35), (23.5, 41.75), (22.8, 41.25), (21.9, 40.85), (21.2, 40.9)], "Bulgar Khanate", ["Serbia"]),  # Ohrid, Skopje and Prosek
    ((1212,), [(0.3, 46.7), (1.2, 46.5), (2.2, 46.5), (2.5, 46.1), (2.45, 45.2), (2.4, 44.85), (1.6, 45.05), (1.0, 45.2), (0.5, 45.8)], "Kingdom of France", ["Comté de Toulouse"]),
    ((1212,), [(21.3, 39.3), (21.2, 39.95), (22.6, 40.0), (23.5, 39.6), (23.4, 39.0), (22.5, 38.88), (21.7, 38.75)], "Despotate of Epirus", ["Venice"]),  # Thessaly, that year
    *[((1212,), ring, "Venice", []) for ring in ([(19.3, 41.15), (19.3, 41.6), (19.75, 41.6), (19.75, 41.15)], [(19.5, 39.3), (19.5, 39.9), (20.0, 39.85), (20.15, 39.3)],  # Durazzo, Corfu
                                                [(21.6, 36.65), (21.65, 36.95), (22.05, 36.95), (22.05, 36.65)], [(14.9, 44.0), (15.0, 44.35), (15.5, 44.2), (15.45, 43.9)])],  # Modon and Coron, Zara
    ((1212,), [(41.6, 41.5), (42.2, 40.5), (42.9, 40.1), (43.6, 40.0), (44.6, 39.75), (45.4, 39.5), (46.0, 40.0), (46.4, 40.6), (46.8, 41.2), (45.6, 41.5), (43.0, 41.9)], "Georgia", []),  # Kars, Ani, Dvin
    ((1212,), [(23.95, 56.65), (23.9, 57.2), (24.3, 57.9), (25.3, 57.9), (26.4, 57.6), (27.2, 57.2), (27.3, 56.6), (26.5, 56.0), (25.2, 56.4)], "Crusader Livonia", []),
]

# --- 540, 641, 1861 and 1991: four years in which a story turns, each from the layer in BASE
# --- 540: Belisarius in Ravenna. The Goths kept Pavia and Verona; the Romans had no foothold in Spain yet
like(540, 555, ("Lombards",))
CUT[:] = [(tuple(y for y in ys if y != 540), old, area, to) if area is SPANIA or (old == "Ostrogoths" and area is EVERYWHERE) else (ys, old, area, to) for ys, old, area, to in CUT]
SOUTH_OF_PO = [(6.0, 45.05), (8.9, 45.08), (10.7, 45.0), (11.6, 44.97), (11.75, 45.55), (12.1, 46.0), (12.3, 47.0), (20.5, 47.0), (20.5, 36.0), (6.0, 36.0)]
CUT += [
    ((540,), "Ostrogoths", [(15.3, 46.6), (16.6, 46.3), (17.2, 45.95), (18.2, 45.8), (18.9, 45.55), (19.2, 45.3), (19.6, 50.0), (15.3, 50.0)], "Lombards"),  # over the Danube since 526-527
    ((540,), "Ostrogoths", [(13.6, 46.75), (15.3, 46.6), (15.3, 50.0), (13.3, 50.0)], None),  # Noricum
    ((540,), "Ostrogoths", SOUTH_OF_PO, "Eastern Roman Empire"),
]

# --- 641: the Arabs in Syria, Iraq and, by the end of the year, Egypt; Yazdegerd III still in Iran; Slavs in the Balkans
like(641, 700)
called(641, {"Umayyad Caliphate": "Rashidun Caliphate", "Barghawata": "Berbers", "Danube Bulgars": "Slavs"})
rename(641, {"Hejaz": "Rashidun Caliphate"}), rename(700, {"Barghawata": "Berbers"})  # the Barghawata made a state of their own about 744
IDENTITY_GROUPS["Umayyad Caliphate"] = ["Rashidun Caliphate", "Umayyad Caliphate"]
ARABIA = [(35.2, 26.0), (34.9, 28.0), (35.1, 29.6), (36.2, 31.2), (38.6, 34.0), (41.0, 33.2), (45.2, 30.9), (47.4, 29.6), (48.6, 28.6), (50.3, 26.8), (50.3, 26.0)]
# behind the Zagros: Jalula and Hulwan had fallen in 637-640, most of Khuzistan by 641; Nahavand followed in 642
IRAN_641 = [(45.2, 41.2), (44.4, 39.6), (44.2, 38.4), (44.6, 37.2), (45.3, 36.0), (45.9, 35.0), (46.3, 34.3), (47.3, 33.4), (48.5, 32.7), (49.6, 31.9), (50.1, 30.7), (50.2, 29.9), (51.0, 28.4), (54.0, 25.5),
            (64.0, 25.0), (64.0, 41.5), (49.5, 40.6)]
AFRICA_641 = [(4.0, 38.0), (4.0, 33.0), (10.0, 30.0), (20.0, 28.5), (25.1, 28.5), (25.1, 33.5), (12.0, 34.0), (12.0, 38.0)]
LIGURIA = [(7.45, 43.6), (7.6, 44.1), (8.2, 44.45), (8.9, 44.62), (9.5, 44.5), (9.9, 44.25), (10.2, 43.95), (9.6, 43.7), (8.0, 43.5)]  # Lombard from 643
SAMO = [(12.2, 50.2), (12.6, 50.9), (14.3, 51.3), (15.9, 50.8), (17.2, 50.1), (18.4, 49.6), (18.4, 48.5), (17.4, 47.9), (16.4, 48.0), (15.2, 48.2), (14.0, 48.5), (13.0, 49.2)]
CUT += [
    ((641,), "Rashidun Caliphate", IRAN_641, "Sasanian Empire"),
    ((641,), "Rashidun Caliphate", AFRICA_641, "Eastern Roman Empire"),
    ((641,), "Rashidun Caliphate", rect(-7.0, 34.6, -4.6, 36.2), "Berbers"),
    ((641,), "Magyars", EVERYWHERE, None), *[((641,), n, EVERYWHERE, "Samo's realm") for n in ("Czechs", "Moravians")],
]
ASSIGN += [
    ((641,), ARABIA, "Rashidun Caliphate", []), ((700,), ARABIA, "Umayyad Caliphate", []), ((751,), ARABIA, "Abbasid Caliphate", []),
    ((641,), [(-6.2, 35.5), (-6.1, 35.97), (-5.0, 35.97), (-5.1, 35.5)], "Eastern Roman Empire", []),  # Ceuta
    ((600, 641), LIGURIA, "Eastern Roman Empire", ["Frankish Kingdom"]),
    ((641,), SAMO, "Samo's realm", []),
    ((641,), [(41.4, 38.35), (41.6, 39.3), (42.6, 40.4), (43.4, 41.1), (44.6, 41.0), (45.6, 40.2), (46.5, 39.3), (45.4, 38.9), (44.6, 38.6), (44.3, 37.9), (43.6, 37.7), (42.6, 38.0)],
     "Armenia", ["Georgian Kingdom", "Caucasian Albania"]),  # with Vaspurakan
]

# --- 1861: 17 March, the kingdom of Italy, without Venice and Rome. The German states and Venetia are those of 1815
like(1861, 1871, ("Germany",))
GERMAN_STATES = ["Hanover", "Schleswig", "Holstein", "Oldenburg", "Brunswick", "Mecklenburg-Schwerin", "Mecklenburg-Strelitz", "Saxony", "Thuringia", "Anhalt", "Electoral Hesse", "Grand Duchy of Hesse",
                 "Nassau", "Waldeck", "Lippe-Detmold", "Palatinate", "Bavaria", "Württemberg", "Baden"]  # Hohenzollern had been Prussian since 1850
REASSIGN += [(1861, "Germany", n, 1815) for n in GERMAN_STATES] + [(1861, "Italy", "Venetia", 1815)]
called(1861, {"Austria Hungary": "Austrian Empire"})
subject(1861, "Austrian Empire", ["Venetia"])
subject(1861, "Denmark", ["Schleswig", "Holstein"]), subject(1815, "Denmark", ["Schleswig", "Holstein"])
LAZIO = [(11.55, 42.25), (11.62, 42.45), (11.8, 42.72), (12.1, 42.68), (12.4, 42.45), (12.62, 42.25), (12.95, 42.12), (13.3, 41.95), (13.6, 41.72), (13.5, 41.5), (13.3, 41.38), (13.25, 41.1), (12.0, 41.3)]
CUT += [((1861,), "Germany", EVERYWHERE, "Prussia"), ((1861,), "Greece", rect(19.3, 37.6, 20.95, 39.9), "Ionian Islands")]
ASSIGN += [((1861,), LAZIO, "Papal States", []),
           ((1861,), [(10.68, 45.42), (10.72, 45.2), (10.55, 45.08), (10.9, 44.95), (11.3, 44.95), (11.4, 45.2), (11.0, 45.45)], "Venetia", [])]  # Mantua

# --- 1991: the end of December. The Soviet Union dissolved, Slovenia, Croatia and Macedonia out of Yugoslavia, Bosnia still in it
like(1991, 1994)
rename(1991, {"Czech Republic": "Czechoslovakia", "Slovakia": "Czechoslovakia", "Bosnia and Herzegovina": "Yugoslavia"})

# --- Corrections found when the maps of 641 and 1861 were checked; the neighbouring years shared most of the faults
# the Lombards on the Venetian mainland: Vicenza, Treviso and Ceneda from 568-569, Padua and Monselice from 601-602, Oderzo about 640
VENETO_600 = [(11.15, 45.35), (11.45, 45.4), (11.75, 45.5), (12.0, 45.55), (12.2, 45.6), (12.35, 45.75), (12.4, 45.85), (12.45, 45.97), (12.3, 46.7), (11.2, 46.7)]
VENETO_641 = [(11.15, 45.35), (11.25, 45.1), (11.6, 45.12), (11.95, 45.15), (12.05, 45.3), (12.15, 45.5), (12.35, 45.57), (12.6, 45.72), (12.95, 45.85), (13.3, 45.92),
              (13.2, 46.1), (12.3, 46.7), (11.2, 46.7)]
BOLOGNA = [(11.15, 44.05), (11.1, 44.5), (11.15, 44.75), (11.7, 44.9), (12.0, 44.6), (11.8, 44.0)]  # Roman until 727
UPPER_DRAVA = [(12.35, 46.55), (12.4, 47.2), (13.75, 47.2), (13.75, 46.5), (12.7, 46.55)]  # Slavic from the 590s
# Amida, Martyropolis and Samosata, taken with the rest of Upper Mesopotamia in 639-640
JAZIRA_N = [(37.7, 36.6), (37.7, 37.35), (38.2, 37.75), (38.8, 38.0), (39.5, 38.3), (40.5, 38.45), (41.4, 38.4), (41.6, 38.6), (41.9, 38.2), (41.9, 36.6)]
IBERIA = [(43.0, 41.0), (44.5, 41.1), (45.2, 41.25), (46.1, 41.1), (46.5, 41.45), (46.3, 41.9), (45.7, 42.3), (44.8, 42.8), (43.0, 42.8)]  # Mtskheta, Tbilisi and Kakheti
INNER_THRACE = [(23.5, 41.3), (23.9, 41.8), (24.2, 42.2), (24.7, 42.48), (25.5, 42.6), (26.5, 42.7), (27.4, 42.8), (28.2, 42.8), (28.2, 41.5)]  # Philippopolis and Beroe, held behind the Haemus
# the Polesine, with Rovigo and Adria: Venetian from 1484, then Austrian until 1866
POLESINE = [(11.22, 45.3), (11.25, 44.97), (11.6, 44.92), (12.0, 44.97), (12.3, 44.9), (12.7, 44.85), (12.7, 45.3)]
VINSCHGAU = [(10.42, 46.53), (10.62, 46.5), (10.8, 46.55), (10.8, 47.0), (10.3, 47.0), (10.42, 46.75)]  # the upper Adige, with the county of Tyrol
LAUENBURG = [(10.33, 53.42), (10.55, 53.36), (10.72, 53.4), (10.9, 53.5), (10.97, 53.65), (10.88, 53.83), (10.62, 53.8), (10.4, 53.62)]  # the king of Denmark's, 1815-1864
WEST_BANK = [(35.0, 32.3), (35.05, 32.5), (35.2, 32.55), (35.42, 32.52), (35.55, 32.42), (35.9, 32.35), (35.9, 31.5), (35.45, 31.47), (35.2, 31.35), (34.95, 31.35), (34.9, 31.6), (35.2, 31.77), (35.0, 31.85), (34.98, 32.05)]
GAZA = [(34.1, 31.35), (34.25, 31.2), (34.37, 31.3), (34.57, 31.54), (34.4, 31.7)]
CUT += [
    ((600,), "Eastern Roman Empire", VENETO_600, "Lombard principalities"), ((641, 700), "Eastern Roman Empire", VENETO_641, "Lombard principalities"),
    ((600, 641, 700), "Lombard principalities", BOLOGNA, "Eastern Roman Empire"), ((600, 641, 700), "Eastern Roman Empire", UPPER_DRAVA, "Slavs"),
    ((641,), "Eastern Roman Empire", JAZIRA_N, "Rashidun Caliphate"), ((700,), "Eastern Roman Empire", JAZIRA_N, "Umayyad Caliphate"),
    ((641, 700), "Caucasian Albania", IBERIA, "Georgian Kingdom"),
    ((641, 700), "Slavs", INNER_THRACE, "Eastern Roman Empire"), ((751,), "Slavs", INNER_THRACE, "Byzantine Empire"),
    *[((1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783), n, POLESINE, "Venice") for n in ("Ferrara and Modena", "Papal States")],
    ((1815,), "Papal States", POLESINE, "Venetia"), *[((1861,), "Italy", area, "Venetia") for area in (POLESINE, [(12.0, 45.1), (12.0, 45.6), (13.3, 45.85), (13.8, 45.5), (12.6, 45.0)])],  # with the lagoon coast
   
    ((1815,), "Lombardy", VINSCHGAU, "Austrian Empire"), ((1861,), "Italy", VINSCHGAU, "Austrian Empire"), ((1871, 1878, 1880, 1900), "Italy", VINSCHGAU, "Austria Hungary"),
    ((1914,), "Kingdom of Italy", VINSCHGAU, "Austro-Hungarian Empire"), ((1715, 1783), "Venice", VINSCHGAU, "Austrian Empire"),
    *[((1453, 1492, 1500, 1530, 1600, 1650, 1700), n, VINSCHGAU, "Holy Roman Empire") for n in ("Venice", "Swiss Confederation")],
    ((1861,), "Prussia", rect(9.55, 53.5, 10.1, 53.8), "Holstein"),  # Altona
    ((1960,), "Israel", WEST_BANK, "Jordan"), ((1960,), "Israel", GAZA, "Egypt"),  # as they were from 1948 to 1967
]
ASSIGN += [((1815, 1861), LAUENBURG, "Holstein", ["Mecklenburg-Schwerin", "Mecklenburg-Strelitz"])]

# --- Caesar on the eve of the civil war (-50), Otto's imperial crown (962) and the Seven Years' War (1756)
like(-50, -100), like(962, 1000), like(1756, 1783)
called(-50, {"Dacians": "Dacia"})
called(962, {"Denmark-Norway": "Denmark", "Kingdom of Georgia": "Abkhazia", "Duchy of Swabia": "Holy Roman Empire", "Ghaznavid Emirate": "Samanid Empire", "Aragón": "Navarre", "Peshemegs": "Pechenegs"})


class AllBut:
    """for the keep of an ASSIGN row: every polity except these"""
    def __init__(self, *names):
        self.names = names

    def __contains__(self, name):
        return name not in self.names


# -50: December of 50 BC. Caesar's three provinces, with the Gaul he had conquered up to the Rhine; Pompey's eastern settlement of 63 BC
RHINE_50 = [(3.9, 51.98), (5.0, 51.98), *RHINE_BANK[2:-2], (7.8, 48.5), (7.58, 48.1), (7.58, 47.58), (8.5, 47.6), (9.0, 47.68), (9.55, 47.5)]
CAESAR = [*RHINE_50, (9.5, 47.2), (9.0, 46.9), (8.2, 46.6), (7.3, 46.4), (6.95, 46.3), (6.8, 45.9), (7.6, 45.95), (8.6, 46.1), (9.4, 46.2), (10.3, 46.0), (11.0, 45.95), (11.6, 46.1), (12.3, 46.3), (13.3, 46.5), (13.75, 46.3),
          (13.8, 45.8), (14.4, 45.6), (14.95, 45.2), (15.35, 44.6), (15.95, 44.1), (16.5, 43.75), (17.2, 43.35), (17.7, 43.15), (18.4, 42.75), (19.4, 42.35), (19.65, 41.75), (18.9, 41.5), (17.0, 42.4), (14.0, 43.8), *CISALPINE_GAUL[4:],
          (7.6, 43.0), (4.5, 42.9), (3.3, 42.4), (1.6, 42.4), (-1.4, 43.0), (-2.2, 43.35), (-6.0, 47.5), (-5.8, 49.2), (-2.0, 50.2), (1.3, 50.75), (2.0, 51.4), (3.2, 51.9)]
NORICUM = [(12.2, 46.6), (13.5, 46.6), (14.6, 46.45), (15.7, 46.35), (16.3, 47.0), (16.4, 48.15), (15.0, 48.3), (13.5, 48.55), (12.6, 48.2), (12.2, 47.6)]
SUEBI = [*RHINE_50[:-1], (9.0, 48.1), (10.0, 48.4), (11.5, 48.75), (12.4, 49.0), (12.6, 49.3), (12.1, 50.2), (13.0, 50.65), (14.3, 51.0), (15.5, 50.8), (16.5, 50.3), (17.8, 49.9), (19.0, 49.6), (19.5, 53.5), (3.9, 53.5)]
BUREBISTA = [(19.0, 47.75), (19.1, 46.5), (19.3, 45.6), (20.3, 44.8), (21.3, 44.5), (22.3, 43.7), (22.8, 43.0), (23.6, 42.9), (25.0, 42.75), (26.5, 42.75), (27.4, 42.6), (27.6, 42.3), (28.5, 42.3), (30.5, 45.0), (32.2, 46.3), (32.0, 46.95),
             (30.5, 46.9), (28.5, 47.6), (27.0, 48.3), (25.0, 48.5), (22.5, 48.8), (20.5, 48.7)]
THRACE_50 = [(22.8, 42.6), (23.0, 42.0), (23.4, 41.55), (24.2, 41.4), (25.2, 41.35), (26.1, 41.1), (26.9, 40.95), (27.6, 41.2), (28.2, 41.45), (28.6, 41.9), (27.6, 42.3), (27.4, 42.6), (26.5, 42.75), (25.0, 42.75), (23.6, 42.9)]
OLD_KINGDOMS = AllBut("Bithynia", "Kingdom of Pontus", "Seleucid Kingdom", "Crete", "minor states")
ASSIGN += [
    ((-50,), [(-3.1, 43.8), (-2.0, 43.6), (-1.4, 43.0), (0.6, 42.7), (0.6, 41.5), (-3.1, 41.5)], "Roman Republic", AllBut("Iberian peoples", "La Tène culture")),  # Pompaelo; the Cantabri and Astures stayed free
    ((-50,), SUEBI, "Germanic tribes", AllBut("La Tène culture")),
    ((-50,), CAESAR, "Caesar's provinces", AllBut("La Tène culture", "Roman Republic", "Illyrians", "Celts")),
    ((-50,), rect(6.5, 45.8, 13.9, 47.3), "La Tène culture", AllBut("Roman Republic")),  # the peoples of the Alps, free until 25-15 BC
    ((-50,), NORICUM, "Noricum", AllBut("La Tène culture")),
    ((-50,), THRACE_50, "Odrysian Kingdom", AllBut("Roman Republic", "Dacia")),
    ((-50,), BUREBISTA, "Dacia", AllBut("Odrysian Kingdom", "La Tène culture", "Illyrians", "Sarmates", "Roman Republic", None)),
    ((-50,), [(39.1, 35.9), (39.6, 35.5), (40.2, 34.95), (40.7, 34.3), (41.2, 33.4), (42.0, 33.0), (42.0, 36.5), (39.0, 36.5)], "Parthia", AllBut("Seleucid Kingdom")),  # Dura on the Euphrates
    ((-50,), [(39.2, 36.0), (38.9, 34.9), (38.4, 33.9), (37.6, 33.2), (36.9, 32.5), (42.0, 32.5), (42.0, 35.0)], None, AllBut("Seleucid Kingdom")),
    ((-50,), [(36.4, 41.6), (37.1, 40.8), (36.9, 40.3), (37.2, 39.7), (39.3, 39.7), (41.2, 40.9), (41.45, 41.5), (41.0, 42.0), (37.0, 42.0)], "Galatians", AllBut("Kingdom of Pontus")),  # Trapezus and Lesser Armenia, given to Deiotarus
    ((-50,), rect(39.0, 41.0, 44.0, 43.8), "Colchis", AllBut("Kingdom of Pontus")),
    ((-50,), [(37.1, 37.1), (37.1, 37.8), (37.7, 38.25), (38.7, 38.15), (38.9, 37.8), (38.4, 37.4), (37.9, 37.0)], "Commagene", AllBut("Seleucid Kingdom", "Parthia", "Cappadocia")),
    ((-50,), EVERYWHERE, "Roman Republic", OLD_KINGDOMS),
    ((-50,), rect(19.0, 29.0, 25.2, 33.5), "Roman Republic", AllBut("Ptolemaic Kingdom")), ((-50,), rect(31.5, 34.2, 35.0, 36.0), "Roman Republic", AllBut("Ptolemaic Kingdom")),  # Cyrene, 74 BC; Cyprus, 58 BC
    ((-50,), [(34.0, 31.35), (34.5, 31.35), (34.78, 31.7), (34.92, 32.0), (34.98, 32.5), (35.12, 32.75), (35.15, 33.3), (34.0, 33.3)], "Roman Republic", AllBut("Judea")),  # the coast and the Decapolis
    ((-50,), [(35.65, 33.4), (35.62, 32.5), (35.7, 32.2), (37.0, 32.2), (37.0, 33.4)], "Roman Republic", AllBut("Judea")),
]
subject(-50, "Roman Republic", ["Caesar's provinces", "Galatians", "Cappadocia", "Commagene", "Judea", "Bosporan Kingdom", "Colchis"])

# 962: February, when Otto was crowned in Rome
NORWAY = [(4.0, 57.87), (10.8, 57.87), (11.3, 58.9), (32.0, 58.9), (32.0, 72.0), (4.0, 72.0)]
MIESZKO = [(14.9, 52.0), (14.9, 52.9), (16.0, 53.1), (17.2, 53.2), (18.5, 53.2), (19.4, 52.9), (20.0, 52.5), (20.2, 51.7), (19.5, 51.1), (18.5, 51.1), (17.3, 51.5), (16.2, 51.7)]
BOLESLAV = [(12.0, 50.4), (12.1, 49.5), (12.6, 49.0), (13.4, 48.6), (14.4, 48.6), (15.2, 48.95), (16.9, 48.7), (17.3, 48.75), (18.2, 48.95), (19.0, 49.45), (20.1, 49.3), (21.3, 49.4), (22.0, 50.0), (21.3, 50.8), (20.2, 51.2), (19.5, 51.1),
            (18.5, 51.1), (17.3, 51.5), (16.2, 51.7), (15.3, 51.4), (15.0, 50.95), (14.0, 51.0), (13.2, 50.7)]
HAMDANIDS = [(33.8, 36.0), (34.0, 36.5), (34.5, 37.2), (35.3, 37.6), (36.3, 37.8), (37.2, 37.9), (38.2, 37.9), (39.2, 38.2), (40.3, 38.5), (41.3, 38.7), (42.7, 38.2), (43.4, 37.3), (43.9, 36.2), (43.6, 35.4), (42.5, 34.6), (41.0, 34.4),
             (39.5, 35.0), (38.3, 34.6), (37.3, 34.2), (36.3, 34.3), (35.6, 34.6), (35.4, 35.9)]
KHAZARIA = [(37.9, 47.3), (38.5, 48.8), (40.5, 50.3), (44.5, 51.5), (48.5, 51.0), (50.5, 48.5), (51.5, 46.5), (48.5, 45.5), (47.7, 43.3), (46.5, 43.3), (44.5, 43.8), (42.0, 44.4), (39.5, 44.8), (37.0, 44.6), (36.55, 45.4), (38.0, 46.0)]
ASSIGN += [
    ((962,), NORWAY, "Kingdom of Norway", AllBut("Denmark")),
    ((962,), [(-3.4, 55.95), (-3.1, 55.45), (-2.4, 55.35), (-1.5, 55.6), (-1.7, 56.1), (-2.7, 56.15)], "England", AllBut("Scotland")),  # Lothian, ceded about 973
    ((962,), rect(31.5, 34.2, 35.0, 36.0), "Cyprus", AllBut("Byzantine Empire")),  # shared with the caliphs until 965
    ((962,), HAMDANIDS, "Hamdanids", AllBut("Byzantine Empire", "Buwayhid Emirates", "Fatimid Caliphate", None)),
    ((962,), [(25.1, 20.0), (25.1, 33.5), (33.0, 33.2), (35.0, 34.4), (35.6, 34.6), (36.3, 34.3), (37.3, 34.2), (38.0, 33.5), (40.0, 32.0), (42.0, 20.0)], "Ikhshidids", AllBut("Fatimid Caliphate")),
    ((962,), [(-14.0, 25.0), (-14.0, 34.8), (-6.3, 35.45), (-5.2, 35.6), (-4.0, 35.0), (3.0, 37.0), (3.0, 25.0)], "Berbers", AllBut("Caliphate of Córdoba")),  # all but Ceuta and Tangier, after Jawhar's campaign
    ((962,), MIESZKO, "Poland", AllBut("Holy Roman Empire", "Slavic tribes")),
    ((962,), BOLESLAV, "Bohemia", AllBut("Holy Roman Empire", "Poland", "Magyars", "Kyivan Rus")),
    ((962,), [(13.0, 54.6), (13.0, 52.0), (14.9, 52.0), (14.9, 52.95), *MIESZKO[2:9], (20.2, 51.2), (21.3, 50.8), (22.0, 50.0), (24.5, 50.0), (24.5, 54.6), (18.0, 55.0)], "Slavic tribes", AllBut("Poland")),  # Pomeranians and Mazovians
    ((962,), [(14.0, 51.0), (15.0, 50.95), (15.3, 51.4), (16.2, 51.7), (14.9, 52.0), (14.9, 52.95), (14.0, 53.2)], "Slavic tribes", AllBut("Poland")),
    ((962,), [(14.6, 48.3), (14.6, 47.8), (15.9, 47.5), (17.2, 47.5), (17.2, 48.75), (16.9, 48.7), (15.2, 48.95), (14.4, 48.6)], "Magyars", AllBut("Holy Roman Empire")),  # east of the Enns
    ((962,), [(21.3, 49.3), (22.0, 50.0), (22.0, 53.3), (25.6, 53.0), (25.9, 51.0), (25.7, 49.2), (24.0, 48.6)], "Slavic tribes", AllBut("Kyivan Rus", "Poland")),  # Volhynia, taken in 981
    ((962,), [(26.3, 54.6), (26.3, 56.6), (29.5, 56.6), (30.3, 55.6), (29.9, 54.4), (28.0, 54.0)], "Principality of Polotsk", AllBut("Kyivan Rus", "Baltic tribes")),
    ((962,), [(34.5, 52.5), (34.5, 55.3), (36.5, 55.9), (39.5, 55.4), (41.0, 54.6), (41.0, 52.0), (36.0, 51.8)], "Slavic tribes", AllBut("Kyivan Rus", "Pechenegs")),  # the Vyatichi, tributary to the Khazars
    ((962,), KHAZARIA, "Khazars", AllBut("Pechenegs", "Alans", "Volga Bulgars", "Byzantine Empire", "Kyivan Rus", None)),
    ((962,), rect(46.0, 43.0, 62.0, 52.0), "Oghuz Turks", AllBut("Pechenegs")),
]
subject(962, "Khazars", ["Volga Bulgars"]), subject(962, "León", ["Castilla"]), subject(962, "Fatimid Caliphate", ["Emirate of Sicily"]), subject(962, "Holy Roman Empire", ["Bohemia"])

# 1756: August, when Frederick marched into Saxony. Poland before the partitions, the Crimean Khanate with its steppe, Lorraine under Stanisław
POLAND_1756 = [(23.89, 49.26), (21.77, 49.59), (21.77, 49.74), (21.3, 49.8), (20.98, 49.76), (20.68, 49.65), (20.53, 49.8), (20.02, 49.8), (19.9, 49.47), (19.56, 49.53), (19.56, 49.71), (19.38, 49.8), (19.11, 49.59), (18.95, 49.85),
               (19.17, 50.15), (19.08, 50.3), (19.0, 50.5), (18.9, 50.75), (18.45, 50.95), (17.64, 51.44), (17.55, 51.65), (17.29, 51.79), (17.2, 51.61), (16.86, 51.65), (16.86, 51.92), (16.51, 52.18), (16.51, 52.0), (15.77, 52.26), (15.76, 52.57),
               (15.84, 52.71), (16.05, 52.72), (16.2, 53.34), (16.42, 53.53), (16.66, 53.86), (16.99, 54.19), (17.11, 54.13), (17.75, 54.43), (17.66, 54.69), (18.28, 54.95), (19.0, 54.6), (19.3, 54.35), (19.55, 54.25), (18.99, 53.86),
               (18.81, 53.74), (18.93, 53.49), (19.8, 53.53), (20.01, 53.04), (20.1, 53.18), (20.48, 53.13), (20.7, 53.32), (21.12, 53.27), (22.81, 53.81), (22.66, 54.57), (22.82, 54.79), (22.79, 54.9), (21.68, 55.35), (21.28, 55.86),
               (20.92, 56.1), (20.6, 57.2), (21.6, 57.8), (22.7, 57.8), (23.3, 57.1), (23.7, 56.88), (24.03, 56.54), (25.67, 56.63), (26.3, 56.85), (27.4, 56.85), (27.9, 56.55), (28.4, 56.6), (29.0, 56.5), (30.1, 56.2), (30.9, 56.15), (31.7, 55.85),
               (31.25, 55.6), (31.51, 55.56), (31.73, 54.95), (31.43, 54.91), (31.56, 54.3), (32.21, 54.43), (32.47, 53.09), (31.38, 53.26), (31.3, 52.96), (31.38, 52.0), (30.56, 51.83), (30.34, 51.39), (30.4, 50.8), (30.1, 50.8), (29.7, 50.5),
               (29.9, 50.1), (30.47, 50.1), (30.52, 49.96), (31.51, 49.96), (31.51, 49.7), (32.6, 49.25), (32.9, 49.0), (32.2, 48.85), (31.5, 48.85), (30.95, 48.75), (30.85, 48.1), (30.0, 48.1), (29.2, 47.95), (28.65, 47.9), (27.8, 48.4), (26.6, 48.55),
               (26.2, 48.5), (25.6, 48.3), (25.1, 47.9), (24.8, 47.81), (24.74, 48.23), (24.34, 48.35), (24.16, 48.99)]
ERMLAND = [(20.47, 54.34), (21.01, 54.1), (20.56, 53.83), (20.41, 53.43), (20.08, 53.59), (19.93, 53.92), (19.68, 53.86), (19.57, 54.26), (19.91, 54.39), (20.05, 54.19)]
KHANATE_1756 = [(31.5, 46.2), (32.5, 46.5), (33.3, 46.8), (34.1, 47.5), (35.0, 47.45), (35.6, 47.35), (36.3, 47.2), (36.85, 46.75), (36.9, 46.3), (38.0, 46.7), (38.9, 47.0), (39.6, 46.9), (40.9, 46.4), (41.3, 45.6), (40.5, 45.25), (39.0, 45.0),
                (37.5, 45.05), (36.6, 44.9), (35.0, 44.3), (33.0, 44.2), (31.8, 45.3)]
YEDISAN = [(28.65, 47.9), (29.2, 47.95), (30.0, 48.1), (30.85, 48.1), (31.9, 47.2), (32.1, 46.85), (32.5, 46.55), (31.5, 46.2), (29.5, 45.9), (28.9, 47.0)]
NORTH_CAUCASUS = [(36.4, 45.3), (36.6, 44.9), (37.5, 45.05), (39.0, 45.0), (40.5, 45.25), (41.3, 45.6), (42.5, 44.6), (44.0, 43.85), (45.5, 43.75), (46.6, 43.85), (47.7, 43.5), (47.6, 42.0), (45.0, 41.8), (43.0, 42.6), (39.5, 43.2), (36.5, 44.4)]
INNVIERTEL = [(12.7, 48.1), (12.75, 48.35), (13.4, 48.6), (13.55, 48.5), (13.6, 48.3), (13.45, 48.05), (13.2, 47.98), (12.95, 48.02)]
ASSIGN += [
    ((1756,), POLAND_1756, "Poland", AllBut("Prussia", "Russian Empire", "Austrian Empire", "Ottoman Empire", "Moldova", None)), ((1756,), ERMLAND, "Poland", AllBut("Prussia")),
    ((1756,), MOLDAVIA_1538, "Moldova", AllBut("Austrian Empire", "Ottoman Empire")),
    ((1756,), KHANATE_1756, "Crimean Khanate", AllBut("Russian Empire", "Ottoman Empire")), ((1756,), YEDISAN, "Ottoman Empire", AllBut("Russian Empire", "Poland")),
    ((1756,), NORTH_CAUCASUS, None, AllBut("Russian Empire")), ((1756,), rect(46.5, 41.0, 49.0, 42.8), "Caucasian khanates", AllBut("Russian Empire")),
    ((1756,), INNVIERTEL, "Bavaria", AllBut("Austrian Empire")),
    ((1756,), LORRAINE, "Lorraine", AllBut("France")), ((1756,), CORSICA, "Corsican Republic", AllBut("France")),
    ((1756,), rect(3.7, 39.7, 4.4, 40.2), "France", AllBut("Spain", "United Kingdom")),  # Minorca, taken in June
]
subject(1756, "Ottoman Empire", ["Crimean Khanate"]), subject(1756, "", ["Georgia"]), subject(1756, "France", ["Lorraine"])

# --- Found by asking for the owner of some two hundred smaller towns on every snapshot (December 2026)
LIEGE = [(4.95, 51.1), (5.35, 51.25), (5.85, 51.17), (5.75, 50.95), (5.62, 50.85), (5.65, 50.72), (5.82, 50.65), (5.85, 50.52), (6.2, 50.5), (6.2, 50.35), (5.75, 50.3), (5.5, 50.4), (5.25, 50.4), (5.1, 50.1), (4.75, 49.98), (4.35, 49.95),
         (4.35, 50.15), (4.15, 50.2), (4.15, 50.4), (4.5, 50.42), (4.7, 50.3), (5.0, 50.4), (5.1, 50.65), (5.05, 50.8)]  # the prince-bishopric, with the abbey of Stavelot
EUPEN = [(5.95, 50.78), (6.15, 50.78), (6.4, 50.6), (6.45, 50.3), (6.17, 50.12), (6.0, 50.2), (5.95, 50.5)]
UPPER_SILESIA = [(18.1, 50.9), (18.45, 50.95), (18.9, 50.75), (19.0, 50.5), (19.08, 50.3), (19.17, 50.15), (18.95, 49.85), (18.6, 49.85), (18.3, 49.95)]
BREMEN_VERDEN = [(8.4, 53.95), (8.4, 53.5), (8.55, 53.2), (8.95, 53.2), (9.0, 52.95), (9.0, 52.8), (9.6, 52.9), (9.75, 53.2), (9.8, 53.5), (9.55, 53.62), (9.3, 53.85), (8.9, 53.95)]
WISMAR = [(11.2, 53.85), (11.2, 54.1), (11.75, 54.05), (11.7, 53.85), (11.45, 53.78)]
HALLAND = [(11.7, 57.5), (12.15, 57.45), (12.6, 57.4), (13.1, 57.1), (13.45, 56.6), (13.0, 56.45), (12.7, 56.4), (12.2, 56.4)]
EPIRUS_1900 = [(20.15, 39.75), (20.15, 39.45), (20.55, 38.9), (20.75, 38.93), (20.95, 39.02), (20.94, 39.18), (21.1, 39.45), (21.28, 39.7), (21.55, 39.83), (21.95, 39.82), (22.35, 39.84), (22.65, 39.93), (23.2, 40.1), (23.2, 41.0), (20.0, 41.0)]
BRESSE = [(4.83, 45.8), (4.85, 46.3), (5.0, 46.5), (5.45, 46.5), (5.6, 46.3), (5.85, 46.15), (5.83, 45.95), (5.83, 45.72), (5.65, 45.62), (5.4, 45.85), (5.1, 45.83)]  # with Bugey; exchanged for Saluzzo in 1601
SOPRON = [(16.42, 47.5), (16.42, 47.73), (16.65, 47.82), (17.0, 47.9), (17.3, 47.6), (16.9, 47.4), (16.6, 47.42)]
KOTOR = [(18.55, 42.4), (18.66, 42.53), (18.8, 42.52), (18.83, 42.42), (18.9, 42.32), (19.02, 42.2), (18.9, 42.0), (18.6, 42.25)]  # Venetian from 1420 to 1797
ARBOREA = [(8.0, 39.7), (8.0, 40.35), (8.6, 40.4), (9.0, 40.35), (9.2, 40.1), (9.0, 39.75), (8.7, 39.6)]
RIGA = [(23.1, 56.75), (23.1, 57.4), (24.9, 57.4), (24.9, 56.6), (24.0, 56.55)]
PSKOV_LAND = [(27.6, 56.85), (28.0, 58.6), (31.0, 58.6), (32.6, 57.6), (32.6, 56.0), (31.7, 55.85), (30.9, 56.15), (30.1, 56.2), (29.0, 56.5), (28.4, 56.6), (27.9, 56.55)]
SEBEZH = [(28.0, 56.0), (27.9, 56.55), (28.4, 56.6), (29.0, 56.5), (30.1, 56.2), (30.9, 56.15), (31.7, 55.85), (31.5, 55.4), (30.0, 55.4)]  # and Nevel, Velizh: Polish by the truces of 1618 and 1678
TOROPETS = [(30.9, 56.15), (30.9, 57.2), (32.6, 57.2), (32.6, 56.0), (31.7, 55.85)]
STADE = [(8.9, 53.95), (8.9, 53.5), (9.75, 53.4), (9.78, 53.53), (9.5, 53.68), (9.25, 53.88)]
ASSIGN += [
    ((1453, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1756, 1783), LIEGE, "Holy Roman Empire", AllBut("Burgundian State", "Habsburg Netherlands", "Austrian Netherlands")),
    ((1815,), EUPEN, "Prussia", AllBut("United Kingdom of Netherlands")), ((1861,), EUPEN, "Prussia", AllBut("Belgium")), ((1871, 1878, 1880, 1900), EUPEN, "Germany", AllBut("Belgium")), ((1914,), EUPEN, "German Empire", AllBut("Belgium")),
    ((1347, 1400, 1453, 1492, 1500, 1530, 1600, 1650, 1700), UPPER_SILESIA, "Holy Roman Empire", AllBut("Poland", "Poland-Lithuania", "Polish–Lithuanian Commonwealth")),
    ((1715,), UPPER_SILESIA, "Austrian Empire", AllBut("Polish–Lithuanian Commonwealth")),
    ((1756, 1783, 1800, 1812, 1815, 1861), UPPER_SILESIA, "Prussia", AllBut("Poland", "Austrian Empire", "Duchy of Warsaw", "Russian Empire", "Republic of Kraków")),
    ((1871, 1878, 1880, 1900), UPPER_SILESIA, "Germany", AllBut("Russian Empire", "Austria Hungary")), ((1914,), UPPER_SILESIA, "German Empire", AllBut("Russian Empire", "Austro-Hungarian Empire")),
    ((1650, 1700), BREMEN_VERDEN, "Sweden", AllBut("Holy Roman Empire")), ((1715,), [(8.4, 52.8), (8.4, 53.95), (9.9, 53.95), (9.9, 52.8)], "Holy Roman Empire", AllBut("Sweden")),
    ((1715,), BREMEN_VERDEN, "Hanover", AllBut("Holy Roman Empire")), ((1756, 1783, 1800, 1815, 1861), STADE, "Hanover", AllBut("Holstein")), ((1812,), STADE, "France", AllBut("Denmark-Norway")),
    ((1650, 1700, 1715, 1756, 1783, 1800), WISMAR, "Sweden", AllBut("Holy Roman Empire", "Mecklenburg-Schwerin")), ((1650,), HALLAND, "Sweden", AllBut("Denmark-Norway")),
    ((1900,), EPIRUS_1900, "Ottoman Empire", AllBut("Greece")),
    ((1347, 1400, 1453, 1492, 1500, 1530, 1600), BRESSE, "Savoy", AllBut("France", "Holy Roman Empire")), ((1650, 1700), BRESSE, "France", AllBut("Sardinia-Piedmont", "Savoy")),
    ((1400,), SOPRON, "Kingdom of Hungary", AllBut("Holy Roman Empire")), ((1300, 1347), SOPRON, "Hungary", AllBut("Holy Roman Empire")), ((1453, 1492, 1500), SOPRON, "Imperial Hungary", AllBut("Holy Roman Empire")),
    ((1530, 1600, 1650), SOPRON, "Royal Hungary", AllBut("Holy Roman Empire")), ((1700,), SOPRON, "Austrian Empire", AllBut("Holy Roman Empire")),
    ((1492, 1500, 1530, 1600, 1650, 1700, 1715, 1756, 1783), KOTOR, "Venice", AllBut("Ottoman Empire", "Montenegro")), ((1800,), KOTOR, "Austrian Empire", AllBut("Ottoman Empire", "Montenegro")),
    ((1914,), KOTOR, "Austro-Hungarian Empire", AllBut("Montenegro")),
    ((1347,), rect(7.9, 38.7, 10.0, 41.35), "Aragón", AllBut("Sardinia")), ((1347,), ARBOREA, "Sardinia", AllBut("Aragón")),
    ((1400,), [(8.9, 38.8), (8.9, 39.45), (9.3, 39.5), (9.9, 39.2), (9.6, 38.8)], "Aragón", AllBut("Sardinia")), ((1400,), rect(8.0, 40.45, 8.42, 40.72), "Aragón", AllBut("Sardinia")),  # Cagliari and Alghero
    ((1715,), RIGA, "Tsardom of Muscovy", AllBut("Sweden")), ((1650, 1715), PSKOV_LAND, "Tsardom of Muscovy", AllBut("Polish–Lithuanian Commonwealth")),
    ((1700,), SEBEZH, "Polish–Lithuanian Commonwealth", AllBut("Tsardom of Muscovy")), ((1600,), TOROPETS, "Tsardom of Muscovy", AllBut("Poland-Lithuania")),
    ((1715,), YEDISAN, "Ottoman Empire", AllBut("Polish–Lithuanian Commonwealth", "Tsardom of Muscovy")),
]
rename(1715, {"Egypt": "Ottoman Empire"})  # a province; the dynasty that broke away came with Mehmed Ali

# --- After a second reader had gone through the three new maps town by town. Where an older layer had the same fault it is corrected there as well
UPPER_MARCH = [(-2.0, 41.9), (-1.95, 42.2), (-1.5, 42.25), (-1.0, 42.27), (-0.4, 42.28), (0.2, 42.2), (0.7, 42.1), (0.9, 41.5), (-2.0, 41.5)]  # Tudela, Huesca, Barbastro
HAINAUT = [(3.12, 50.0), (3.15, 50.24), (3.38, 50.33), (3.45, 50.47), (4.3, 50.5), (4.3, 49.97)]  # Cambrai and Valenciennes, east of the Scheldt
AZERBAIJAN = [(44.45, 38.95), (44.5, 38.2), (44.65, 37.6), (44.75, 36.9), (45.3, 36.5), (46.5, 36.4), (47.6, 36.9), (48.3, 37.4), (48.55, 37.9), (48.95, 38.4), (48.95, 39.0), (48.2, 39.4), (47.3, 39.2), (46.5, 38.9), (45.7, 38.95),
              (45.0, 39.3)]
BAR = [(4.95, 48.55), (4.95, 48.95), (5.2, 49.02), (5.45, 48.95), (5.6, 49.05), (6.3, 48.95), (6.3, 48.4), (6.0, 48.0), (5.6, 48.15), (5.3, 48.5)]
RAVENSBERG = [(8.3, 51.95), (8.5, 51.88), (8.75, 52.0), (8.75, 52.1), (8.95, 52.17), (9.1, 52.27), (9.1, 52.45), (8.75, 52.5), (8.5, 52.45), (8.45, 52.3), (8.3, 52.15)]  # with Minden
GEX = [(5.8, 46.12), (5.98, 46.4), (6.08, 46.46), (6.15, 46.36), (6.1, 46.27), (6.0, 46.2)]
SAALKREIS = [(11.75, 51.4), (12.1, 51.38), (12.15, 51.6), (11.95, 51.75), (11.65, 51.7), (11.6, 51.5)]
ASSIGN += [
    ((-100, -50), rect(56.0, 23.0, 64.0, 39.5), "Parthia", AllBut("Kushan Empire")),  # the Kushans came a century later
    ((-100, -50), rect(-2.5, 28.0, 4.7, 37.8), "Mauretania", AllBut("Numidia")),  # given to Bocchus in 105 BC
    ((-50,), [(40.6, 38.0), (41.5, 37.85), (43.0, 37.85), (44.2, 38.0), (44.2, 39.2), (40.6, 39.2)], "Armenia", AllBut("Parthia")),
    ((-146, -100), [(42.2, 37.95), (43.0, 37.85), (44.2, 38.0), (44.2, 39.2), (42.2, 39.2)], "Armenia", AllBut("Parthia")),  # round Lake Van
    ((-100, -50), [(35.6, 31.0), (35.7, 31.6), (36.1, 31.75), (36.15, 32.45), (36.35, 32.65), (36.9, 32.6), (37.6, 32.1), (37.6, 31.0), (36.6, 30.7)], "Nabatean Kingdom", AllBut("Roman Republic", "Seleucid Kingdom", None)),  # Bostra
    ((-50,), [(37.4, 33.2), (37.6, 34.3), (37.9, 35.1), (38.7, 35.3), (39.4, 35.4), (39.3, 34.9), (38.4, 33.8), (37.6, 33.1)], None, AllBut("Roman Republic")),  # Palmyra, between the two empires
    ((962,), [(-9.2, 40.12), (-8.4, 40.15), (-7.6, 40.3), (-6.9, 40.6), (-6.9, 41.4), (-9.2, 41.4)], "León", AllBut("Caliphate of Córdoba")),  # Coimbra and Viseu, until al-Mansur
    ((962, 1000), UPPER_MARCH, "Caliphate of Córdoba", AllBut("Navarre", "Aragón", "Castilla")), ((1095,), UPPER_MARCH, "Taifa of Zaragoza", AllBut("Navarre", "Aragón")),
    ((1100,), rect(-2.0, 41.6, -1.2, 42.2), "Taifa of Zaragoza", AllBut("Navarre", "Aragón")),  # Tudela fell in 1119
    ((962, 1000), rect(-3.05, 42.25, -2.5, 42.6), "Navarre", AllBut("Castilla")),  # Nájera
    ((962, 1000, 1095, 1100), EAST_BRITTANY, "Britany", AllBut("Kingdom of France")), ((1279, 1300, 1347, 1400, 1453, 1492), EAST_BRITTANY, "Britany", AllBut("France")),  # with Rennes and Nantes, its capitals
    ((962,), rect(19.0, 40.95, 19.9, 41.7), "Byzantine Empire", AllBut("Bulgar Khanate")),  # Dyrrhachium
    ((962,), [(24.3, 42.32), (24.4, 41.95), (25.1, 41.95), (25.25, 42.32)], "Bulgar Khanate", AllBut("Byzantine Empire")),  # Philippopolis
    ((962,), rect(35.4, 44.3, 38.6, 45.8), "Khazars", AllBut("Kyivan Rus")),  # Tmutarakan came after 965
    ((962,), AZERBAIJAN, "Sallarids", AllBut("Armenia", "Buwayhid Emirates")), ((1000,), AZERBAIJAN, "Rawadids", AllBut("Armenia", "Buwayhid Emirates")),
    ((962, 1000), rect(47.3, 41.75, 49.5, 42.6), "Derbent", AllBut("Buwayhid Emirates")), ((962, 1000), rect(47.75, 40.9, 49.6, 41.75), "Shirvan", AllBut("Buwayhid Emirates")),
    ((962, 1000), rect(46.0, 40.3, 47.75, 41.75), "Arran", AllBut("Buwayhid Emirates")),
    ((962,), rect(46.5, 38.9, 49.6, 40.3), "Sallarids", AllBut("Buwayhid Emirates")), ((1000,), rect(46.5, 38.9, 49.6, 40.3), "Rawadids", AllBut("Buwayhid Emirates")),  # Mughan
    ((962,), [(37.3, 37.75), (37.9, 37.48), (38.8, 37.48), (38.9, 38.2), (37.3, 38.2)], "Byzantine Empire", AllBut("Hamdanids")),  # Samosata, taken in 958
    ((962, 1000, 1095, 1100, 1187, 1200, 1212), HAINAUT, "Holy Roman Empire", AllBut("Kingdom of France")),
    ((962, 1000, 1095, 1100), rect(13.3, 44.7, 14.3, 45.6), "Holy Roman Empire", AllBut("Venice")),  # the march of Istria
    ((1756, 1783), rect(13.3, 44.7, 14.2, 45.6), "Venice", AllBut("Austrian Empire")),  # the coast of Istria, Venetian until 1797
    ((1756, 1783, 1800, 1815), rect(13.6, 45.6, 14.1, 45.85), "Austrian Empire", AllBut("Venice", "Venetia")),  # Trieste
    ((1756,), [(31.8, 46.3), (31.9, 47.15), (33.4, 47.15), (33.35, 46.85), (32.6, 46.5)], "Ottoman Empire", AllBut("Russian Empire")),  # Russian from 1774
    ((1756, 1783, 1800), rect(9.5, 50.0, 12.8, 52.4), "Holy Roman Empire", AllBut("Thuringia")),  # three pieces in the Harz and the Eichsfeld, not the Thuringian duchies
    ((1756, 1783, 1800), SAALKREIS, "Prussia", AllBut("Saxony")), ((1756, 1783, 1800, 1815, 1861), RAVENSBERG, "Prussia", AllBut("Hanover", "Lippe-Detmold")),
    ((1756,), BAR, "Lorraine", AllBut("France")),
    ((1756, 1783, 1800), [(27.9, 61.45), (28.1, 61.95), (28.6, 62.1), (29.5, 62.0), (30.0, 61.6)], "Russian Empire", AllBut("Sweden")),  # Savonlinna, from 1743
    ((1756,), rect(44.0, 45.0, 75.0, 60.0), "Quazaq Khanate", AllBut("central Asian khanates")), ((1756,), rect(44.0, 30.0, 75.0, 45.0), "Khiva Khanate", AllBut("central Asian khanates")),  # apart, as in 1715
    ((1500,), rect(29.9, 56.0, 31.2, 56.65), "Grand Duchy of Moscow", AllBut("Pskov")),
    ((1650, 1700), GEX, "France", AllBut("Swiss Confederation", "Switzerland")), ((1812, 1815, 1861, 1871, 1878, 1880, 1900, 1914, 1920, 1930, 1938, 1945, 1960, 1991, 1994, 2000), GEX, "France", AllBut("Switzerland")),
    ((1812,), [*GEX[:3], (6.25, 46.32), (6.35, 46.2), (6.2, 46.05), (5.9, 46.1)], "France", AllBut("Switzerland")),  # Geneva, annexed from 1798 to 1813
]
subject(962, "Kingdom of France", ["County of Barcelona"])
