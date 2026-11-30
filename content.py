# Day file for the 29 November 2026 world-news broadsheet.
# Every fact below is taken from STORYLIST.md / SOURCES.md, themselves
# verified against dated 29 Nov 2026 wire or official sources.
# Certainty: CONFIRMED = a wire reports the fact directly;
# OFFICIAL = an official statement or statistic; REPORTED = a wire
# reports it citing a source; CLAIM = one party's claim, with the
# attribution kept inside the headline or deck.
# DATING: substance from 28 Nov (Taiwan's elections themselves, the
# ITLOS Falklands ruling, the start of Myanmar's weekend strikes) is
# excluded from the featured tier and named in DATECHECK instead.

PAPER_NAME = "THE DAY'S WORLD"
DAY_LINE = "SUNDAY 29 NOVEMBER 2026"
DEK_LINE = ("Spain votes out S\u00e1nchez  \u00b7  Zelenskyy offers a ceasefire "
            "on today\u2019s lines  \u00b7  A third tanker hits a mine, Iran says")

REGION_TALLY = [("EUROPE", 14), ("ASIA-PACIFIC", 7), ("MIDDLE EAST", 7),
                ("NORTH AMERICA", 2), ("AFRICA", 3)]
STORY_TOTAL = 33

# Each featured item: number, region, certainty, headline, deck (two
# short lines), chip text for the picture, picture kind, map position
# as (longitude, latitude).
FEATURED = [
    {"no": 1, "region": "EUROPE", "level": "CONFIRMED",
     "head": "Spain\u2019s right wins power as S\u00e1nchez concedes defeat",
     "deck": ("PP 132 seats, PSOE 116, Vox 52: the right\u2019s 184 top the "
              "176 needed."),
     "chip": "184 SEATS", "art": "bars", "geo": (-3.7, 40.4)},
    {"no": 2, "region": "EUROPE", "level": "OFFICIAL",
     "head": "Zelenskyy: Ukraine ready to cease fire on today\u2019s lines",
     "deck": ("Offer made as US-brokered talks continue; Kyiv says Putin "
              "will not withdraw."),
     "chip": "FRONT-LINE FREEZE", "art": "frontline", "geo": (31.6, 50.4)},
    {"no": 3, "region": "MIDDLE EAST", "level": "CLAIM",
     "head": "Iran says a third tanker hit a mine in the Strait of Hormuz",
     "deck": ("IRGC claim, not independently confirmed; Tehran offers a "
              "two-day reopening if the US meets its terms."),
     "chip": "3RD TANKER \u2014 CLAIM", "art": "ship", "geo": (56.3, 26.6)},
    {"no": 4, "region": "MIDDLE EAST", "level": "OFFICIAL",
     "head": "Israel approves Gaza international force",
     "deck": ("Pilot deployment of about 4,000 troops under the US-backed "
              "stabilisation plan."),
     "chip": "4,000 TROOPS", "art": "pact", "geo": (34.3, 31.4)},
    {"no": 5, "region": "EUROPE", "level": "REPORTED",
     "head": "Record drone barrages traded over Ukraine",
     "deck": ("At least 3 killed in Russian strikes. Moscow claims 1,017 "
              "Ukrainian drones downed, a second night over 1,000."),
     "chip": "1,017 CLAIMED", "art": "drone", "geo": (35.0, 48.5)},
    {"no": 6, "region": "MIDDLE EAST", "level": "CLAIM",
     "head": "Houthis say they struck Jeddah port",
     "deck": ("The group also threatens all Saudi Red Sea ports; Riyadh "
              "has not confirmed damage."),
     "chip": "CLAIM", "art": "port", "geo": (39.2, 21.5)},
    {"no": 7, "region": "ASIA-PACIFIC", "level": "OFFICIAL",
     "head": "Pakistan to send troops to Saudi Arabia",
     "deck": ("Deployment under the Mecca defence pact, after Houthi "
              "attacks on the kingdom."),
     "chip": "PACT DEPLOYMENT", "art": "convoy", "geo": (70.0, 29.5)},
    {"no": 8, "region": "EUROPE", "level": "CONFIRMED",
     "head": "Albania\u2019s protests turn violent for a second day",
     "deck": ("Thousands in Tirana demand PM Rama resign; police answer "
              "with tear gas."),
     "chip": "DAY 2", "art": "crowd", "geo": (19.8, 41.3)},
    {"no": 9, "region": "ASIA-PACIFIC", "level": "REPORTED",
     "head": "Myanmar strike toll rises to 50, witnesses say",
     "deck": ("Weekend strikes hit a wedding venue and a school; "
              "opposition groups say 60+."),
     "chip": "50 DEAD", "art": "village", "geo": (96.2, 21.9)},
    {"no": 10, "region": "ASIA-PACIFIC", "level": "OFFICIAL",
     "head": "Beijing: Taiwan\u2019s vote \u2018cannot stop reunification\u2019",
     "deck": ("KMT holds Taipei in Saturday\u2019s elections; China\u2019s "
              "Taiwan office answers Sunday."),
     "chip": "TAIPEI HELD", "art": "strait", "geo": (121.0, 23.7)},
    {"no": 11, "region": "MIDDLE EAST", "level": "OFFICIAL",
     "head": "OPEC+ holds 2027 output targets; capacity call deferred",
     "deck": ("Q1 2027 targets stay; the capacity decision moves to "
              "June 2027."),
     "chip": "TARGETS HELD", "art": "barrels", "geo": (46.7, 24.6)},
    {"no": 12, "region": "EUROPE", "level": "CONFIRMED",
     "head": "France beat South Africa 40\u201334 in Nations final",
     "deck": "A try at the last play settles a Twickenham classic.",
     "chip": "40\u201334", "art": "pitch", "geo": (-0.34, 51.46)},
]

# Briefs: number and one headline line each.
BRIEFS = [
    (13, "SWISS VOTERS EASE ARMS-EXPORT RULES IN REFERENDUM"),
    (14, "DWP SERVICES STILL OFFLINE SUNDAY AFTER CYBERATTACK"),
    (15, "ALAV\u00c9S BEAT REAL MADRID 2\u20131; BELLINGHAM SENT OFF"),
    (16, "POLAND: TROOPS TO BALTICS IF RUSSIA ATTACKS"),
    (17, "GOOGLE PAUSES BELGIAN AI DATA CENTRE IN PERMIT ROW"),
    (18, "WHITE HOUSE DOWNPLAYS NVIDIA CHIP-SECURITY RISK"),
    (19, "ARGENTINA BEAT SCOTLAND 34\u201326 AT TWICKENHAM"),
    (20, "TAIWAN VOTERS BACK ENDING \u2018NUCLEAR-FREE\u2019 POLICY"),
    (21, "GUNMEN KILL 11 COAL MINERS IN SW PAKISTAN"),
    (22, "IRAN\u2019S RIAL HITS ANOTHER RECORD LOW"),
    (23, "EISENKOT REJECTS NETANYAHU UNITY OFFER"),
    (24, "AFTERSHOCKS CONTINUE AFTER SATURDAY\u2019S M5.0 LA QUAKE"),
    (25, "DR CONGO EBOLA DEATHS PASS 6,000"),
    (26, "GHANA SEIZES 2.75 TONNES OF COCAINE AT TEMA PORT"),
    (27, "ITALY BEAT SPAIN 2\u20131 TO WIN FOURTH STRAIGHT DAVIS CUP"),
    (28, "SHENZHOU-23 HEADS HOME WITH PAKISTANI ASTRONAUT"),
    (29, "IRAN\u2019S LEADER ORDERS INTELLIGENCE MINISTRY OVERHAUL"),
    (30, "CRETE MIGRANT INFLUX \u2018MOST DIFFICULT\u2019 OF YEAR; 2 DEAD"),
    (31, "DRONE STRIKES KILL 14 IN SUDAN\u2019S WEST KORDOFAN"),
    (32, "TENS OF THOUSANDS RALLY IN GEORGIA FOR EU PATH"),
    (33, "BANGLADESH CLASHES KILL 2 AHEAD OF HASINA RETURN"),
]

# Emblematic figures for the numbers strip: big value, small caption.
FIGURES = [
    ("184", "PP + VOX SEATS; 176 NEEDED"),
    ("79.5%", "SPAIN TURNOUT, 40-YEAR HIGH"),
    ("3", "TANKERS IRAN SAYS HIT MINES"),
    ("4,000", "GAZA FORCE TROOPS APPROVED"),
    ("1,017", "DRONES MOSCOW CLAIMS DOWNED"),
    ("40\u201334", "FRANCE WIN NATIONS FINAL"),
]

# The day in time order. Times are UTC; day-part labels are used
# where an exact time was not wire-verified.
TIMELINE = [
    ("OVERNIGHT", "Russia claims 1,017 drones downed"),
    ("MORNING", "First Hormuz mine claim from Tehran"),
    ("MIDDAY", "Albania clashes, day two"),
    ("MIDDAY", "Pakistan announces Saudi deployment"),
    ("AFTERNOON", "OPEC+ holds 2027 targets"),
    ("AFTERNOON", "France win Nations final 40\u201334"),
    ("AFTERNOON", "Crete migrant influx \u2018most difficult\u2019"),
    ("EVENING", "Israel approves Gaza force pilot"),
    ("EVENING", "Italy win Davis Cup 2\u20131"),
    ("19:00", "Spain\u2019s polls close; count begins"),
    ("NIGHT", "PP + Vox pass 176 seats"),
    ("NIGHT", "S\u00e1nchez concedes defeat"),
]

# Dated exclusions: day label, then what happened and why it is not
# presented as 29 Nov news.
DATECHECK = [
    ("SAT 28 NOV",
     "Taiwan\u2019s local elections themselves (Sunday\u2019s story is "
     "Beijing\u2019s reaction, #10); ITLOS rejects Argentina\u2019s Falklands "
     "drilling bid; Macy\u2019s 100th parade is held."),
    ("SAT 28 NOV",
     "Honduras bus crash; Myanmar\u2019s weekend strikes begin (the toll "
     "reported Sunday is #9)."),
    ("SAT 28 NOV",
     "LA\u2019s M5.0 quake and the Delta go-around; Afghan school blast "
     "kills 10, wounds 110; Mike Love dies at 85."),
    ("SAT 28 NOV",
     "DWP confirms its outage was a deliberate cyberattack; Japan\u2019s "
     "births rise for the first time in 11 years; Borgu attack kills "
     "14 in Nigeria."),
    ("FRI\u2013SAT",
     "Rivers overflow in Peru and Ecuador as a powerful El Ni\u00f1o "
     "drenches the region."),
    ("FRI 27 NOV",
     "GTA VI first-week sales estimates published; Germany\u2019s "
     "parliament passes the 2027 budget."),
    ("FRI 27 NOV",
     "United Fidelity Bank seized \u2014 biggest US failure since 2024. "
     "WHO measles report \u2014 Friday\u2019s, not Sunday\u2019s news. Air Force "
     "Cloud One breach first reported Friday."),
    ("NOT YET",
     "Duterte\u2019s ICC trial opens Monday 30 Nov; Kim Jong Un\u2019s China "
     "visit, announced for Monday 30 Nov; Seoul says it is monitoring."),
    ("MON 30 NOV",
     "Reuters first reports India\u2019s Bisleri unsafe-water court "
     "filing (filed Nov 26)."),
    ("UNVERIFIED",
     "Viral claims of a total Hormuz closure go beyond the wires\u2019 "
     "mine-strike reports \u2014 not used."),
]

LEGEND = ("CONFIRMED = 2+ outlets  \u00b7  OFFICIAL = on the record  \u00b7  "
          "REPORTED = one outlet  \u00b7  CLAIM = one side\u2019s account")
FOOTNOTE = "Scenes are drawn illustrations, not photographs."
